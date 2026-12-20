"""Regenerate README visuals from original artwork and captured public pages.

Requires Pillow. The portfolio capture PNGs are committed so GIF regeneration
does not need browser access or a live website. To refresh them, use Chrome with
a 1100 px wide viewport and capture the public homepage (690 px high), Projects,
and AlertGraph case study (2500 px high). No portfolio files are modified.
"""
from pathlib import Path
from PIL import Image

from project_art import generate as generate_project_art
from cyber_game import generate as generate_cyber_game

ROOT = Path(__file__).resolve().parents[1]
PREVIEW = ROOT / "assets/portfolio-preview"


def generate_portfolio_preview():
    home = Image.open(PREVIEW / "home.png").convert("RGB")
    projects = Image.open(PREVIEW / "projects-full.png").convert("RGB")
    case = Image.open(PREVIEW / "alertgraph-full.png").convert("RGB")
    size = (800, 500)
    def frame(img, y=0):
        return img.crop((0, y, 1100, y + 688)).resize(size, Image.Resampling.LANCZOS)
    frames = []
    frames += [frame(home)] * 12
    frames += [frame(projects, round(1050 * (i / 28) ** 1.25)) for i in range(29)]
    frames += [frame(case, round(1050 * (i / 27) ** 1.15)) for i in range(28)]
    frames += [frame(home)] * 11
    result = []
    for im in frames:
        if result and im is not result[-1] and len(result) in (12, 41, 69):
            old = result[-1]
            result.extend([Image.blend(old, im, t / 4) for t in (1, 2, 3)])
        result.append(im)
    result[0].save(PREVIEW / "portfolio-preview.gif", save_all=True,
                   append_images=result[1:], duration=85, loop=0, optimize=True)


def main():
    generate_project_art()
    generate_cyber_game()
    # The portfolio GIF already uses the real captures; keep its current bytes.
    # Call generate_portfolio_preview() when the public site captures change.
    for path in sorted((ROOT / "assets/project-cards").glob("*-compact.svg")):
        print(path.relative_to(ROOT), path.stat().st_size, "bytes")
    game = ROOT / "assets/animations/cyber-lab-signature.gif"
    print(game.relative_to(ROOT), game.stat().st_size, "bytes")


if __name__ == "__main__":
    main()
