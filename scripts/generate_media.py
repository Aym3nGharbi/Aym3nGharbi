"""Regenerate README media from captured public portfolio pages and original art.

Capture pages with a 1100px wide Chrome viewport before running this script:
chrome --headless=new --disable-gpu --hide-scrollbars --window-size=1100,2500
  --screenshot=assets/portfolio-preview/projects-full.png https://aym3ngharbi.github.io/Portfolio/projects/
Repeat for alertgraph-full.png; home.png uses a 1100x690 viewport.
"""
from pathlib import Path
from math import sin, pi
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
PREVIEW = ROOT / "assets/portfolio-preview"
ANIM = ROOT / "assets/animations"
CARDS = ROOT / "assets/project-cards"
COPPER = "#e69459"
CYAN = "#69d6d0"
WHITE = "#f3ebe3"
MUTED = "#9da9ae"
BG = "#10171d"


def card(name, shapes):
    base = '<svg xmlns="http://www.w3.org/2000/svg" width="560" height="94" viewBox="0 0 560 94"><rect x="1" y="1" width="558" height="92" rx="9" fill="#15191d" stroke="#584534"/><path d="M0 74H560M0 48H560M0 22H560" stroke="#302c28" opacity=".6"/>'
    (CARDS / f"{name}-compact.svg").write_text(base + shapes + '</svg>', encoding="utf-8")


card("alertgraph", '<g fill="none" stroke="#e69459" stroke-width="2"><path d="M55 47H158L226 25L293 47L359 25L438 47H510M158 47L226 70L293 47L359 70L438 47"/></g><g fill="#e69459"><circle cx="55" cy="47" r="5"/><circle cx="158" cy="47" r="5"/><circle cx="226" cy="25" r="5"/><circle cx="226" cy="70" r="5"/><circle cx="438" cy="47" r="5"/></g><rect x="285" y="39" width="16" height="16" fill="#15191d" stroke="#69d6d0"/>')
card("azure", '<g fill="none" stroke="#e69459" stroke-width="2"><path d="M280 12L445 47L280 82L115 47Z"/><path d="M280 24L393 47L280 70L167 47Z"/><path d="M280 34L340 47L280 60L220 47Z"/></g><path d="M280 12V82M115 47H445" stroke="#69d6d0" stroke-width="2"/><circle cx="280" cy="47" r="8" fill="#e69459"/>')
card("ai-lab", '<g fill="none" stroke="#e69459" stroke-width="2"><rect x="65" y="24" width="104" height="46" rx="5"/><rect x="230" y="18" width="104" height="58" rx="5"/><rect x="395" y="24" width="104" height="46" rx="5"/><path d="M169 47H230M334 47H395"/></g><path d="M259 47l14 12 31-29" fill="none" stroke="#69d6d0" stroke-width="4"/><circle cx="188" cy="47" r="4" fill="#e69459"/><circle cx="377" cy="47" r="4" fill="#e69459"/>')
card("wazuh", '<path d="M56 48H505" stroke="#e69459" stroke-width="2"/><g fill="#15191d" stroke="#e69459" stroke-width="2"><circle cx="82" cy="48" r="10"/><circle cx="211" cy="48" r="10"/><circle cx="340" cy="48" r="10"/><circle cx="478" cy="48" r="10"/></g><path d="M82 48l30-22 32 28 34-30 33 24M340 48l27-17 25 27 26-17 60 7" stroke="#69d6d0" stroke-width="2" fill="none"/>')


def preview():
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
    # Short dissolves soften page navigation; scrolling frames show real site content.
    result = []
    for im in frames:
        if result and im is not result[-1] and len(result) in (12, 41, 69):
            old = result[-1]
            result.extend([Image.blend(old, im, t / 4) for t in (1, 2, 3)])
        result.append(im)
    result[0].save(PREVIEW / "portfolio-preview.gif", save_all=True, append_images=result[1:], duration=85, loop=0, optimize=True)


FONT = ImageFont.truetype("C:/Windows/Fonts/consola.ttf", 15)
BOLD = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 18)
SMALL = ImageFont.truetype("C:/Windows/Fonts/consola.ttf", 11)


def line(draw, pts, fill, width=3):
    draw.line(pts, fill=fill, width=width, joint="curve")


def robot(draw, x, y, tick, phase):
    bounce = round(3 * abs(sin(tick * pi / 6))) if phase in (0, 1) else 0
    y -= bounce
    leg = round(7 * sin(tick * pi / 4)) if phase in (0, 1) else 0
    # Legs, torso, articulated arms, head and expressive face.
    line(draw, [(x-9,y+44),(x-13-leg,y+58),(x-25-leg,y+59)], COPPER, 5)
    line(draw, [(x+9,y+44),(x+13+leg,y+58),(x+25+leg,y+59)], COPPER, 5)
    draw.rounded_rectangle((x-19,y+8,x+19,y+47), radius=6, fill="#31414b", outline=COPPER, width=3)
    draw.rectangle((x-10,y+20,x+10,y+28), fill=CYAN)
    arm_y = y + (12 if phase == 3 else 25)
    line(draw, [(x+15,y+19),(x+30,arm_y),(x+41,arm_y-7 if phase in (0, 2, 3) else arm_y+3)], COPPER, 5)
    line(draw, [(x-15,y+19),(x-30,y+29),(x-35,y+20)], COPPER, 5)
    draw.ellipse((x+36,arm_y-12,x+45,arm_y-3), fill=WHITE)
    draw.rounded_rectangle((x-21,y-26,x+21,y+12), radius=8, fill="#293b44", outline=COPPER, width=3)
    draw.rectangle((x-14,y-13,x+14,y+1), fill="#10171d")
    eye = 3 if phase == 3 and tick % 18 > 13 else 5
    draw.rectangle((x-9,y-8,x-4,y-8+eye), fill=CYAN)
    draw.rectangle((x+5,y-8,x+10,y-8+eye), fill=CYAN)
    draw.rectangle((x-3,y-34,x+3,y-25), fill=COPPER)
    draw.ellipse((x-5,y-39,x+5,y-30), fill=CYAN)


def game_frame(n):
    im = Image.new("RGB", (720, 220), BG)
    d = ImageDraw.Draw(im)
    phase = min(n // 24, 3)
    t = n % 24
    labels = ["01  BUILD", "02  BREAK", "03  DEFEND", "04  IMPROVE"]
    for x in range(0, 721, 28):
        d.line((x, 34, x, 175), fill="#1d2a30", width=1)
    for y in range(34, 176, 28):
        d.line((0, y, 719, y), fill="#1d2a30", width=1)
    d.rectangle((0, 178, 719, 219), fill="#19242a")
    d.line((0, 178, 719, 178), fill=COPPER, width=2)
    d.text((22, 10), "SECURITY ENGINEERING LAB", font=FONT, fill=COPPER)
    d.text((565, 10), labels[phase], font=FONT, fill=WHITE)
    d.rounded_rectangle((475, 69, 640, 170), radius=8, fill="#273139", outline="#67503e", width=3)
    d.rectangle((493, 83, 622, 148), fill="#0d1b22", outline=COPPER, width=2)
    d.text((506, 91), "SYSTEM  /  AG", font=SMALL, fill=COPPER)
    # The machine grows, exposes a fault, gains a shield, then receives an upgrade.
    module_count = max(0, min(3, t // 7 + 1)) if phase == 0 else 3
    for j in range(module_count):
        if phase == 0 and j == module_count-1 and t % 7 < 4:
            yy = 35 + (t % 7) * 12
        else:
            yy = 115
        xx = 505 + j * 35
        d.rounded_rectangle((xx, yy, xx+24, yy+24), radius=3, fill="#66452e" if phase < 3 else "#27615d", outline=COPPER, width=2)
        d.rectangle((xx+7, yy+8, xx+17, yy+16), fill=CYAN if phase == 3 else "#e6a260")
    if phase == 0:
        d.text((501, 151), "ASSEMBLING", font=SMALL, fill=MUTED)
    if phase == 1:
        d.line((357, 125, 545, 125), fill=CYAN, width=2)
        d.ellipse((530 + t*2, 111, 548 + t*2, 129), outline=CYAN, width=2)
        d.polygon([(550, 113), (578, 95-t//3), (586, 123)], fill="#a85b39", outline="#ffbb7b")
        d.text((502, 151), "FAULT FOUND", font=SMALL, fill="#ffb078")
    if phase == 2:
        top = 157 - min(t*4, 78)
        d.polygon([(451, 171), (451, top+16), (460, top), (471, top+16), (471, 171)], fill="#16434a", outline=CYAN)
        for j in range(3):
            px = 701 - ((t*13 + j*67) % 260)
            if px > 474:
                d.polygon([(px, 98+j*16), (px+9, 104+j*16), (px, 110+j*16)], fill="#e69459")
            else:
                d.ellipse((463, 98+j*16, 470, 105+j*16), fill=CYAN)
        d.text((502, 151), "THREATS BLOCKED", font=SMALL, fill=CYAN)
    if phase == 3:
        d.rounded_rectangle((607, 99, 620, 137), radius=3, fill=CYAN, outline=WHITE)
        d.text((502, 151), "HARDENED  ✓", font=SMALL, fill=CYAN)
        if t > 13:
            d.text((185, 187), "BUILD. BREAK. DEFEND. IMPROVE.", font=BOLD, fill=WHITE)
    x = round([65 + min(t, 16)*16, 315 + min(t, 8)*5, 395, 370 + min(t, 10)*7][phase])
    robot(d, x, 111, t, phase)
    if phase == 1:
        d.ellipse((x+35, 111, x+57, 133), outline=CYAN, width=2)
    if phase == 3 and t < 13:
        yy = 49 + t*6
        d.rectangle((460, yy, 475, yy+15), fill="#27615d", outline=WHITE)
    return im


def signature():
    frames = [game_frame(i) for i in range(96)]
    frames[-3].save(ANIM / "cyber-lab-signature.png")
    frames[0].save(ANIM / "cyber-lab-signature.gif", save_all=True, append_images=frames[1:], duration=85, loop=0, optimize=True)


if __name__ == "__main__":
    preview()
    signature()
    for p in [PREVIEW / "portfolio-preview.gif", ANIM / "cyber-lab-signature.gif"]:
        print(p.relative_to(ROOT), p.stat().st_size, "bytes")
