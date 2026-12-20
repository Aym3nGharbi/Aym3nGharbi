"""Original, project-specific SVG artwork for the four featured repositories."""
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "assets" / "project-cards"

BASE = '''<svg xmlns="http://www.w3.org/2000/svg" width="560" height="126" viewBox="0 0 560 126" role="img" aria-labelledby="title desc">
<title id="title">{title}</title><desc id="desc">{desc}</desc>
<defs><marker id="arrow" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M1 1L7 4L1 7" fill="none" stroke="#67e8f9" stroke-width="1.5"/></marker></defs>
<rect x="1" y="1" width="558" height="124" rx="10" fill="#080f1c" stroke="#28536b" stroke-width="2"/>
<path d="M13 18H547M13 108H547" stroke="#17384c" stroke-width="1"/>
{art}</svg>'''

ART = {
"alertgraph": (
"AlertGraph alert correlation and attack reconstruction",
"Three raw security alerts converge through correlation into a connected investigation graph.",
'''<!-- three distinct local observations -->
<g fill="#102638" stroke="#28536b" stroke-width="2"><rect x="22" y="29" width="106" height="20" rx="4"/><rect x="22" y="53" width="106" height="20" rx="4"/><rect x="22" y="77" width="106" height="20" rx="4"/></g>
<g fill="#f1f5f9" font-family="Arial,sans-serif" font-size="12" font-weight="bold"><text x="45" y="44">AUTH</text><text x="45" y="68">PROCESS</text><text x="45" y="92">NETWORK</text></g>
<g fill="#e9a75b"><circle cx="34" cy="39" r="4"/><circle cx="34" cy="63" r="4"/><circle cx="34" cy="87" r="4"/></g>
<g fill="none" stroke="#67e8f9" stroke-width="2" marker-end="url(#arrow)"><path d="M129 39Q158 39 177 56"/><path d="M129 63H174"/><path d="M129 87Q158 87 177 70"/><path d="M263 63H308"/></g>
<path d="M187 31H239L262 63L239 95H187L164 63Z" fill="#102638" stroke="#22d3ee" stroke-width="2"/>
<circle cx="213" cy="63" r="14" fill="none" stroke="#34d399" stroke-width="3"/><path d="M205 63l6 6 12-14" fill="none" stroke="#34d399" stroke-width="3"/>
<text x="174" y="112" fill="#a9c2d4" font-family="Arial,sans-serif" font-size="11">CORRELATE</text>
<!-- selected, explainable graph with a clear sequence -->
<g fill="none" stroke="#34d399" stroke-width="3" marker-end="url(#arrow)"><path d="M350 63H393"/><path d="M416 63L451 39"/><path d="M416 63L451 87"/></g>
<g fill="#102638" stroke="#67e8f9" stroke-width="3"><circle cx="338" cy="63" r="12"/><circle cx="405" cy="63" r="12"/><circle cx="462" cy="39" r="12"/><circle cx="462" cy="87" r="12"/></g>
<g fill="#34d399"><circle cx="338" cy="63" r="4"/><circle cx="405" cy="63" r="4"/><circle cx="462" cy="39" r="4"/><circle cx="462" cy="87" r="4"/></g>
<path d="M484 39h44m-44 48h44" stroke="#28536b" stroke-width="3"/><text x="360" y="112" fill="#a9c2d4" font-family="Arial,sans-serif" font-size="11">INVESTIGATION GRAPH</text>'''),
"azure": (
"Azure Zero Trust defense in depth",
"An application user passes a WAF and firewall into a segmented Azure network; administrator access follows a separate identity-controlled VPN path.",
'''<!-- public application path -->
<circle cx="48" cy="66" r="22" fill="#102638" stroke="#67e8f9" stroke-width="2"/><path d="M27 66h42M48 44q-12 22 0 44M48 44q12 22 0 44" fill="none" stroke="#67e8f9" stroke-width="2"/>
<path d="M72 66H108M164 66H203M261 66H303" fill="none" stroke="#67e8f9" stroke-width="2" marker-end="url(#arrow)"/>
<path d="M112 41h50v49h-50z" fill="#102638" stroke="#22d3ee" stroke-width="2"/><path d="M127 53l10-5 10 5v10q0 9-10 14-10-5-10-14Z" fill="none" stroke="#34d399" stroke-width="2"/><text x="121" y="105" fill="#f1f5f9" font-family="Arial,sans-serif" font-size="12" font-weight="bold">WAF</text>
<rect x="207" y="41" width="53" height="49" rx="5" fill="#102638" stroke="#22d3ee" stroke-width="2"/><path d="M219 54h29M219 66h29M219 78h29" stroke="#34d399" stroke-width="3"/><text x="214" y="105" fill="#f1f5f9" font-family="Arial,sans-serif" font-size="12" font-weight="bold">FW/NSG</text>
<!-- segmented private network -->
<rect x="307" y="27" width="155" height="76" rx="8" fill="#102638" stroke="#28536b" stroke-width="2" stroke-dasharray="5 3"/><path d="M385 29v72" stroke="#28536b" stroke-width="2" stroke-dasharray="5 3"/>
<rect x="318" y="44" width="55" height="40" rx="4" fill="#17384c" stroke="#67e8f9" stroke-width="2"/><path d="M329 56h33M329 64h33M329 72h23" stroke="#34d399" stroke-width="2"/>
<rect x="397" y="44" width="52" height="40" rx="4" fill="#17384c" stroke="#34d399" stroke-width="2"/><path d="M409 53h27v21h-27zM413 62h19" fill="none" stroke="#67e8f9" stroke-width="2"/>
<text x="342" y="117" fill="#a9c2d4" font-family="Arial,sans-serif" font-size="11">AZURE SEGMENTS</text>
<!-- separate admin identity path -->
<circle cx="498" cy="35" r="9" fill="none" stroke="#67e8f9" stroke-width="2"/><path d="M481 54q17-15 34 0M498 54v18" fill="none" stroke="#67e8f9" stroke-width="2"/><path d="M481 72h-16" stroke="#34d399" stroke-width="2" stroke-dasharray="4 3" marker-end="url(#arrow)"/><text x="479" y="98" fill="#a9c2d4" font-family="Arial,sans-serif" font-size="11">VPN + ID</text>'''),
"ai-lab": (
"AI-assisted bug hunting with human verification",
"A browser request enters an HTTP inspection proxy; an AI assistant helps analyze the observation, while a human researcher verifies the result.",
'''<!-- browser and HTTP traffic -->
<rect x="22" y="30" width="123" height="70" rx="6" fill="#102638" stroke="#67e8f9" stroke-width="2"/><path d="M23 45h121" stroke="#28536b" stroke-width="2"/><g fill="#34d399"><circle cx="34" cy="38" r="3"/><circle cx="45" cy="38" r="3"/></g><path d="M40 60h87M40 72h65M40 84h77" stroke="#67e8f9" stroke-width="3"/><text x="50" y="116" fill="#a9c2d4" font-family="Arial,sans-serif" font-size="11">WEB APP</text>
<path d="M147 65h27M241 65h22M328 65h27M417 65h22" fill="none" stroke="#67e8f9" stroke-width="2" marker-end="url(#arrow)"/>
<!-- interception/inspection rather than a blank box -->
<rect x="178" y="30" width="61" height="70" rx="5" fill="#102638" stroke="#22d3ee" stroke-width="2"/><path d="M189 43h38M189 52h27M189 61h34" stroke="#67e8f9" stroke-width="2"/><circle cx="213" cy="78" r="10" fill="none" stroke="#34d399" stroke-width="2"/><path d="M221 85l10 8" stroke="#34d399" stroke-width="3"/><text x="183" y="116" fill="#a9c2d4" font-family="Arial,sans-serif" font-size="11">HTTP</text>
<!-- AI analysis has no verdict; human has the final check -->
<rect x="266" y="37" width="60" height="56" rx="8" fill="#17384c" stroke="#67e8f9" stroke-width="2"/><path d="M278 52h36v25h-36zM283 46v6m9-6v6m9-6v6m9-6v6" fill="none" stroke="#34d399" stroke-width="2"/><circle cx="286" cy="63" r="2" fill="#67e8f9"/><circle cx="306" cy="63" r="2" fill="#67e8f9"/><text x="278" y="116" fill="#a9c2d4" font-family="Arial,sans-serif" font-size="11">AI AID</text>
<path d="M355 31h62v69h-62z" fill="#102638" stroke="#28536b" stroke-width="2"/><path d="M367 47h38M367 59h38M367 71h27" stroke="#67e8f9" stroke-width="2"/><text x="363" y="116" fill="#a9c2d4" font-family="Arial,sans-serif" font-size="11">REVIEW</text>
<circle cx="483" cy="48" r="13" fill="#17384c" stroke="#67e8f9" stroke-width="2"/><path d="M458 91q4-28 25-28t25 28" fill="#17384c" stroke="#67e8f9" stroke-width="2"/><path d="M471 83l9 8 17-22" fill="none" stroke="#34d399" stroke-width="4"/><text x="449" y="116" fill="#f1f5f9" font-family="Arial,sans-serif" font-size="11">HUMAN CHECK</text>'''),
"wazuh": (
"Wazuh SOC incident response from SSH alert to recovery",
"A controlled SSH password-guessing attempt targets a Linux server, triggers a Wazuh alert, is investigated by an analyst, and ends with containment and recovery verification.",
'''<!-- controlled SSH attempts into a Linux server -->
<rect x="22" y="35" width="87" height="63" rx="5" fill="#102638" stroke="#28536b" stroke-width="2"/><path d="M32 51l10 7-10 7M48 65h19" fill="none" stroke="#e9a75b" stroke-width="3"/><path d="M32 78h58" stroke="#e9a75b" stroke-width="2"/><text x="33" y="116" fill="#a9c2d4" font-family="Arial,sans-serif" font-size="11">SSH TEST</text>
<path d="M112 65h38M214 65h36M317 65h34M424 65h31" fill="none" stroke="#67e8f9" stroke-width="2" marker-end="url(#arrow)"/>
<rect x="154" y="29" width="58" height="72" rx="5" fill="#17384c" stroke="#67e8f9" stroke-width="2"/><path d="M164 44h38M164 55h38M164 66h38M164 77h38" stroke="#34d399" stroke-width="2"/><circle cx="194" cy="89" r="3" fill="#34d399"/><text x="161" y="116" fill="#a9c2d4" font-family="Arial,sans-serif" font-size="11">LINUX</text>
<rect x="254" y="29" width="62" height="72" rx="5" fill="#102638" stroke="#e9a75b" stroke-width="2"/><path d="M270 72l15-29 15 29z" fill="none" stroke="#e9a75b" stroke-width="3"/><circle cx="285" cy="62" r="2" fill="#e9a75b"/><text x="261" y="116" fill="#a9c2d4" font-family="Arial,sans-serif" font-size="11">WAZUH</text>
<rect x="354" y="35" width="68" height="54" rx="5" fill="#102638" stroke="#67e8f9" stroke-width="2"/><path d="M365 50h45M365 60h32M365 70h36" stroke="#34d399" stroke-width="2"/><circle cx="388" cy="96" r="5" fill="#17384c" stroke="#67e8f9" stroke-width="2"/><text x="354" y="116" fill="#a9c2d4" font-family="Arial,sans-serif" font-size="11">ANALYST</text>
<path d="M478 33l31 12v22q-3 22-31 34-28-12-31-34V45Z" fill="#102638" stroke="#34d399" stroke-width="3"/><path d="M463 66l11 10 20-24" fill="none" stroke="#34d399" stroke-width="4"/><text x="448" y="116" fill="#f1f5f9" font-family="Arial,sans-serif" font-size="11">RECOVER</text>'''),
}


def generate():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, (title, desc, art) in ART.items():
        (OUT / f"{name}-compact.svg").write_text(BASE.format(title=title, desc=desc, art=art), encoding="utf-8")


if __name__ == "__main__":
    generate()
