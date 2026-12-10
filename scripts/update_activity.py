"""Generate a public-contribution radar from GitHub's GraphQL API.

Run in this repository's GitHub Actions workflow with its repository-scoped
GITHUB_TOKEN. A failed request never replaces the last valid graphic.
"""
from datetime import datetime, timezone
from pathlib import Path
import json
import os
import re
import sys
import tempfile
import urllib.error
import urllib.request

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "assets" / "activity-radar.svg"
LOGIN = "Aym3nGharbi"
QUERY = """query($login:String!, $from:DateTime!, $to:DateTime!) {
  user(login:$login) { contributionsCollection(from:$from, to:$to) {
    totalCommitContributions totalIssueContributions
    totalPullRequestContributions totalPullRequestReviewContributions
    restrictedContributionsCount
  }}
}"""
FIELDS = ("totalPullRequestReviewContributions", "totalIssueContributions",
          "totalPullRequestContributions", "totalCommitContributions")
LABELS = ("Code reviews", "Issues", "Pull requests", "Commits")
MARKER = re.compile(r"<!-- activity-counts: (\d+),(\d+),(\d+),(\d+) -->")


def percentages(counts):
    total = sum(counts)
    return [100.0 * value / total if total else 0.0 for value in counts]


def render(counts, start, end):
    reviews, issues, pulls, commits = percentages(counts)
    cx, cy, radius = 250, 190, 105
    points = [(cx, cy - radius * reviews / 100),
              (cx + radius * issues / 100, cy),
              (cx, cy + radius * pulls / 100),
              (cx - radius * commits / 100, cy)]
    point_string = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    marker = ",".join(str(c) for c in counts)
    rows = "".join(
        f'<text x="520" y="{129 + i * 42}" fill="#CBD5E1" font-family="Arial,sans-serif" font-size="17">'
        f'{label}</text><text x="1000" y="{129 + i * 42}" text-anchor="end" fill="#F1F5F9" '
        f'font-family="Arial,sans-serif" font-size="17" font-weight="700">{count} · {share:.1f}%</text>'
        for i, (label, count, share) in enumerate(zip(LABELS, counts, percentages(counts)))
    )
    start_label = start.strftime("%Y-%m-%d %H:%M UTC")
    end_label = end.strftime("%Y-%m-%d %H:%M UTC")
    note = "No public activity in these categories." if not sum(counts) else "Share of the four public contribution categories."
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="350" viewBox="0 0 1100 350" role="img" aria-labelledby="title desc">
<title id="title">GitHub Activity Radar</title><desc id="desc">{note} Counts: reviews {counts[0]}, issues {counts[1]}, pull requests {counts[2]}, commits {counts[3]}.</desc>
<!-- activity-counts: {marker} -->
<defs><linearGradient id="bg" x2="1" y2="1"><stop stop-color="#080F1C"/><stop offset="1" stop-color="#101D30"/></linearGradient></defs>
<rect width="1100" height="350" rx="14" fill="url(#bg)"/><text x="35" y="39" fill="#22D3EE" font-family="Arial,sans-serif" font-size="14" letter-spacing="2">GITHUB ACTIVITY RADAR</text>
<g fill="none" stroke="#3D566D" stroke-width="1"><path d="M250 85 355 190 250 295 145 190Z"/><path d="M250 111.25 328.75 190 250 268.75 171.25 190Z"/><path d="M250 137.5 302.5 190 250 242.5 197.5 190Z"/><path d="M250 163.75 276.25 190 250 216.25 223.75 190Z"/><path d="M250 85v210 M145 190h210"/></g>
<polygon points="{point_string}" fill="#22D3EE" fill-opacity=".28" stroke="#34D399" stroke-width="2"/>
<g fill="#CBD5E1" font-family="Arial,sans-serif" font-size="13" text-anchor="middle"><text x="250" y="73">Code reviews</text><text x="405" y="195">Issues</text><text x="250" y="320">Pull requests</text><text x="95" y="195">Commits</text></g>
<text x="520" y="78" fill="#94A3B8" font-family="Arial,sans-serif" font-size="13">{note}</text>{rows}
<text x="520" y="300" fill="#94A3B8" font-family="Arial,sans-serif" font-size="13">Period: {start_label} – {end_label}</text>
<text x="520" y="322" fill="#94A3B8" font-family="Arial,sans-serif" font-size="13">Updated: {end_label} · Public contributions only</text>
</svg>\n'''


def fetch_counts(token, start, end):
    request = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": LOGIN,
             "from": start.isoformat().replace("+00:00", "Z"),
             "to": end.isoformat().replace("+00:00", "Z")}}).encode(),
        headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json",
                 "Accept": "application/vnd.github+json", "User-Agent": "profile-activity-radar"},
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        payload = json.load(response)
    if payload.get("errors") or not (payload.get("data") or {}).get("user"):
        raise ValueError("GitHub returned an incomplete contribution response")
    collection = payload["data"]["user"]["contributionsCollection"]
    if collection.get("restrictedContributionsCount") != 0:
        raise ValueError("Restricted contribution counts cannot be excluded safely")
    counts = [collection.get(field) for field in FIELDS]
    if any(type(value) is not int or value < 0 for value in counts):
        raise ValueError("Invalid contribution counts")
    return counts


def main():
    # The workflow's GITHUB_TOKEN is scoped to this public repository and has
    # no user-level read:user scope. Do not run with a broad personal token.
    if os.getenv("GITHUB_ACTIONS") != "true" or os.getenv("GITHUB_REPOSITORY", "").lower() != "aym3ngharbi/aym3ngharbi":
        raise RuntimeError("Run only in the profile repository GitHub Actions workflow")
    token = os.getenv("GITHUB_TOKEN")
    if not token:
        raise RuntimeError("GITHUB_TOKEN unavailable")
    end = datetime.now(timezone.utc).replace(microsecond=0)
    try:
        start = end.replace(year=end.year - 1)
    except ValueError:  # February 29 in a leap year
        start = end.replace(year=end.year - 1, day=28)
    counts = fetch_counts(token, start, end)
    old = OUTPUT.read_text(encoding="utf-8") if OUTPUT.exists() else ""
    match = MARKER.search(old)
    if match and [int(value) for value in match.groups()] == counts:
        print("Public contribution counts unchanged; keeping the last valid chart.")
        return
    content = render(counts, start, end)
    temp_name = None
    try:
        with tempfile.NamedTemporaryFile("w", encoding="utf-8", dir=OUTPUT.parent, delete=False, newline="\n") as f:
            temp_name = f.name
            f.write(content)
        os.replace(temp_name, OUTPUT)
    finally:
        if temp_name and os.path.exists(temp_name):
            os.unlink(temp_name)
    print("Activity radar updated from public GitHub contributions.")


if __name__ == "__main__":
    try:
        main()
    except (RuntimeError, ValueError, KeyError, OSError, urllib.error.URLError) as error:
        print(f"Activity update failed ({type(error).__name__}); the existing chart was preserved.", file=sys.stderr)
        sys.exit(1)
