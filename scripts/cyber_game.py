"""Frame-by-frame artwork for the original Cyber Lab Mission README animation."""
from math import sin, pi
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parents[1] / "assets" / "animations"
W, H = 800, 280
STEP_MS = 102
NAVY = "#080f1c"
BLUE = "#102638"
GRID = "#17384c"
EDGE = "#28536b"
CYAN = "#22d3ee"
LIGHT = "#67e8f9"
GREEN = "#34d399"
WHITE = "#f1f5f9"
MUTED = "#a9c2d4"
ALERT = "#f5ab63"
RED = "#e76f72"


def font(size, bold=False):
    names = (["C:/Windows/Fonts/arialbd.ttf", "DejaVuSans-Bold.ttf"] if bold
             else ["C:/Windows/Fonts/arial.ttf", "DejaVuSans.ttf"])
    for name in names:
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            pass
    return ImageFont.load_default()


TITLE = font(28, True)
HEAD = font(17, True)
LABEL = font(13, True)
SMALL = font(11)


def cable(d, points, color=LIGHT, width=3):
    d.line(points, fill=color, width=width, joint="curve")


def module(d, x, y, kind="cpu", size=27):
    color = GREEN if kind == "log" else CYAN
    d.rounded_rectangle((x, y, x+size, y+size), radius=4, fill=BLUE, outline=color, width=3)
    if kind == "cpu":
        d.rectangle((x+7, y+7, x+size-7, y+size-7), fill=color)
        for dy in (7, 14, 21):
            d.line((x-4, y+dy, x, y+dy), fill=color, width=2)
            d.line((x+size, y+dy, x+size+4, y+dy), fill=color, width=2)
    else:
        d.line((x+6,y+size-8,x+6,y+size-14,x+12,y+size-14,x+12,y+size-20,x+18,y+size-20), fill=color, width=3)


def lock(d, x, y, open_shackle=False, size=28):
    color = ALERT if open_shackle else GREEN
    if open_shackle:
        d.arc((x+5,y-10,x+size-5,y+13), 180, 345, fill=color, width=4)
    else:
        d.arc((x+5,y-10,x+size-5,y+13), 180, 360, fill=color, width=4)
    d.rounded_rectangle((x,y+8,x+size,y+size), radius=4, fill=BLUE, outline=color, width=3)
    d.ellipse((x+size//2-2,y+15,x+size//2+2,y+19), fill=color)


def robot(d, x, pose="idle", tick=0, item=None):
    """A single rig with phase-specific limbs and hand-held props."""
    walk = pose in ("walk", "carry")
    step = sin(tick*pi/3)*9 if walk else 0
    bounce = abs(sin(tick*pi/3))*4 if walk else (7 if pose == "celebrate" and tick % 8 < 4 else 0)
    bend = pose in ("pick", "repair")
    base = 210 - bounce
    head_shift = 12 if bend else 0
    body_y = base - (73 if bend else 83)
    # Feet and articulated legs: opposing strides visibly change silhouette.
    cable(d, [(x-10,base-31),(x-18-step,base-12),(x-26-step,base)], LIGHT, 6)
    cable(d, [(x+10,base-31),(x+18+step,base-12),(x+27+step,base)], LIGHT, 6)
    d.line((x-36-step,base,x-19-step,base), fill=GREEN, width=6)
    d.line((x+19+step,base,x+37+step,base), fill=GREEN, width=6)
    d.rounded_rectangle((x-24,body_y,x+24,base-30), radius=8, fill=BLUE, outline=CYAN, width=3)
    d.rounded_rectangle((x-13,body_y+15,x+13,body_y+27), radius=3, fill=NAVY, outline=EDGE, width=2)
    d.rectangle((x-8,body_y+20,x+8,body_y+23), fill=GREEN)
    # One hand works toward the persistent server; the other balances or reacts.
    if pose == "celebrate":
        left = [(x-21,body_y+10),(x-37,body_y-10),(x-46,body_y-31)]
        right = [(x+21,body_y+10),(x+38,body_y-10),(x+47,body_y-33)]
    elif pose in ("install", "repair", "scan"):
        left = [(x-21,body_y+12),(x-34,body_y+25),(x-40,body_y+13)]
        right = [(x+21,body_y+12),(x+39,body_y+1),(x+59,body_y-4)]
    elif pose == "pick":
        left = [(x-21,body_y+12),(x-32,body_y+31),(x-35,body_y+47)]
        right = [(x+21,body_y+12),(x+40,body_y+30),(x+48,body_y+48)]
    elif pose == "surprised":
        left = [(x-21,body_y+12),(x-38,body_y-3),(x-44,body_y-22)]
        right = [(x+21,body_y+12),(x+37,body_y-3),(x+43,body_y-22)]
    else:
        swing = sin(tick*pi/3)*9 if walk else 0
        left = [(x-21,body_y+12),(x-37,body_y+24+swing),(x-43,body_y+17+swing)]
        right = [(x+21,body_y+12),(x+37,body_y+24-swing),(x+43,body_y+17-swing)]
    cable(d,left,CYAN,6)
    cable(d,right,CYAN,6)
    for hand in (left[-1],right[-1]):
        d.ellipse((hand[0]-5,hand[1]-5,hand[0]+5,hand[1]+5), fill=WHITE)
    hx = x + head_shift
    hy = body_y-40
    d.rounded_rectangle((hx-25,hy,hx+25,hy+39), radius=9, fill=BLUE, outline=CYAN, width=3)
    d.rounded_rectangle((hx-17,hy+11,hx+17,hy+29), radius=5, fill=NAVY, outline=EDGE, width=2)
    eye_h = 2 if pose == "celebrate" and tick % 14 > 10 else 7
    d.rectangle((hx-11,hy+16,hx-5,hy+16+eye_h), fill=GREEN)
    d.rectangle((hx+5,hy+16,hx+11,hy+16+eye_h), fill=GREEN)
    d.line((hx,hy-10,hx,hy), fill=CYAN, width=3)
    d.ellipse((hx-4,hy-16,hx+4,hy-8), fill=GREEN)
    if item == "cpu":
        module(d,right[-1][0]-2,right[-1][1]-23,"cpu",25)
    elif item == "log":
        module(d,right[-1][0]-2,right[-1][1]-23,"log",25)
    elif item == "lock":
        lock(d,right[-1][0]-5,right[-1][1]-20,False,25)
    elif item == "scanner":
        d.polygon([(right[-1][0],right[-1][1]-8),(right[-1][0]+27,right[-1][1]-4),(right[-1][0]+27,right[-1][1]+5),(right[-1][0],right[-1][1]+8)], fill=EDGE, outline=LIGHT)
        d.rectangle((right[-1][0]+15,right[-1][1]-2,right[-1][0]+23,right[-1][1]+2), fill=GREEN)


def scene(d, phase, tick):
    d.rectangle((0,0,W,H), fill=NAVY)
    for xx in range(0,W,32):
        d.line((xx,37,xx,225), fill="#102033", width=1)
    for yy in range(37,225,32):
        d.line((0,yy,W,yy), fill="#102033", width=1)
    d.rectangle((0,216,W,H), fill=BLUE)
    d.line((0,216,W,216), fill=CYAN, width=3)
    d.text((20,10),"AG / CYBER LAB MISSION",font=LABEL,fill=LIGHT)
    names=("BUILD","BREAK","DEFEND","IMPROVE","MISSION COMPLETE")
    d.text((W-200,8),names[phase],font=HEAD,fill=GREEN if phase==4 else WHITE)
    for i in range(4):
        d.rounded_rectangle((20+i*48,251,60+i*48,256),radius=2,fill=GREEN if i<phase else (CYAN if i==phase else EDGE))
    # A fixed parts tray makes pickups and installations spatially legible.
    d.rounded_rectangle((177,190,319,216),radius=5,fill="#17384c",outline=EDGE,width=2)
    d.text((194,229),"PARTS / TOOLS",font=SMALL,fill=MUTED)
    # The same server chassis stays at exactly the same location for every scene.
    d.rounded_rectangle((520,75,709,214),radius=10,fill="#102638",outline=LIGHT,width=3)
    d.rectangle((534,91,694,197),fill=NAVY,outline=EDGE,width=2)
    d.rounded_rectangle((567,101,683,140),radius=5,fill="#17384c",outline=CYAN,width=2)
    d.text((575,111),"AG / SERVER",font=LABEL,fill=WHITE)
    d.ellipse((691,79,700,88),fill=GREEN if phase>0 or tick>=29 else EDGE)
    d.rectangle((540,151,578,185),fill=BLUE,outline=EDGE,width=2)
    # CPU module and cable appear only after the robot physically installs them.
    built = phase>0 or tick>=29
    if built:
        module(d,545,154,"cpu",27)
        cable(d,[(578,168),(600,168),(600,144)],GREEN,3)
        d.text((584,151),"ONLINE",font=LABEL,fill=GREEN)
    else:
        d.rectangle((545,154,572,181),outline=EDGE,width=2)
        d.text((584,151),"OFFLINE",font=LABEL,fill=MUTED)
    # The access port is discovered in Break, closed in Defend and retained in Improve.
    exposed = (phase==1 and tick>=19) or (phase==2 and tick<24)
    locked = phase>=2 and (phase>2 or tick>=24)
    d.rounded_rectangle((514,140,540,184),radius=4,fill=NAVY,outline=RED if exposed else EDGE,width=2)
    if exposed:
        d.polygon([(514,142),(498,129),(498,171),(514,182)],fill="#642d3d",outline=RED)
        lock(d,542,146,True,24)
    if locked:
        lock(d,513,145,False,27)
        d.text((583,171),"AUTH ON",font=SMALL,fill=GREEN)
    if phase>=3 and (phase>3 or tick>=25):
        module(d,631,60,"log",28)
        d.text((583,185),"LOGGING",font=SMALL,fill=GREEN)
    d.text((579,201),"SYSTEM 01",font=SMALL,fill=MUTED)


def story(d, phase, t):
    if phase==0:
        d.text((25,48),"01  ASSEMBLE THE SYSTEM",font=TITLE,fill=WHITE)
        if t<10:
            robot(d,65+t*14,"walk",t)
            module(d,238,161)
        elif t<16:
            robot(d,202,"pick",t,"cpu" if t>=13 else None)
            if t<13: module(d,238,161)
        elif t<25:
            robot(d,202+(t-16)*28,"carry",t,"cpu")
        elif t<29:
            robot(d,454,"install",t)
            module(d,496+(t-25)*12,128+(t-25)*8)
        else:
            robot(d,454,"idle",t)
            d.text((39,102),"POWER ON",font=HEAD,fill=GREEN)
            d.line((440,163,514,163),fill=GREEN,width=3)
    elif phase==1:
        d.text((25,48),"02  TEST THE SAME SYSTEM",font=TITLE,fill=WHITE)
        if t<7:
            robot(d,454-t*7,"pick",t,"scanner" if t>=4 else None)
            if t<4: d.rounded_rectangle((407,183,435,194),radius=3,fill=EDGE,outline=LIGHT)
        elif t<20:
            robot(d,412,"scan",t,"scanner")
            px=474+min((t-7)*4,54)
            d.rounded_rectangle((px,150,px+18,161),radius=3,fill=BLUE,outline=CYAN,width=2)
            d.text((450,104),"AUTHORIZED TEST",font=LABEL,fill=LIGHT)
        else:
            robot(d,412-(min(t-20,8)*3),"surprised",t)
            d.text((43,103),"ACCESS POINT EXPOSED",font=HEAD,fill=ALERT)
            d.line((394,130,500,157),fill=ALERT,width=3)
            d.text((585,151),"ACCESS OPEN",font=SMALL,fill=ALERT)
    elif phase==2:
        d.text((25,48),"03  CLOSE THE WEAK POINT",font=TITLE,fill=WHITE)
        if t<8:
            robot(d,388,"pick",t,"lock" if t>=4 else None)
            if t<4: lock(d,417,165)
        elif t<19:
            robot(d,388+min(t-8,7)*10,"carry",t,"lock")
        elif t<24:
            robot(d,458,"repair",t)
            lock(d,490+(t-19)*6,144)
        else:
            robot(d,458,"idle",t)
            # A new hostile request visibly hits the new defensive boundary.
            px=min(420+(t-24)*16,492)
            if t<29:
                d.polygon([(px,150),(px+13,157),(px,164)],fill=RED)
            else:
                d.polygon([(492,150),(502,157),(492,164)],fill=RED)
                d.ellipse((492,142,522,174),outline=GREEN,width=4)
                d.line((500,139,510,178),fill=GREEN,width=3)
                d.text((42,103),"REQUEST BLOCKED",font=HEAD,fill=GREEN)
    elif phase==3:
        d.text((25,48),"04  ADD MONITORING + RETEST",font=TITLE,fill=WHITE)
        if t<9:
            robot(d,458-t*24,"walk",t)
            module(d,254,158,"log")
        elif t<14:
            robot(d,244,"pick",t,"log" if t>=12 else None)
            if t<12: module(d,254,158,"log")
        elif t<24:
            robot(d,244+(t-14)*21,"carry",t,"log")
        elif t<28:
            robot(d,454,"install",t)
            module(d,509+(t-24)*31,65-(t-24)*2,"log")
        else:
            robot(d,454,"scan",t,"scanner")
            d.rounded_rectangle((479+min((t-28)*8,37),151,495+min((t-28)*8,37),163),radius=3,fill=BLUE,outline=GREEN,width=2)
            if t>=32:
                d.text((49,104),"VALIDATION PASSED",font=HEAD,fill=GREEN)
                d.text((584,151),"SECURE",font=LABEL,fill=GREEN)
    else:
        robot(d,428,"celebrate",t)
        d.text((45,55),"MISSION COMPLETE",font=TITLE,fill=GREEN)
        d.text((45,96),"BUILD. BREAK. DEFEND. IMPROVE.",font=HEAD,fill=WHITE)
        d.text((47,133),"SYSTEM ONLINE  /  AUTH ON  /  LOGGING",font=LABEL,fill=LIGHT)
        d.text((584,151),"SECURE",font=LABEL,fill=GREEN)
        # Final frames dim toward the opening scene for a deliberate loop.


def frame(n):
    phase=min(n//36,4)
    tick=n-36*phase
    im=Image.new("RGB",(W,H),NAVY)
    d=ImageDraw.Draw(im)
    scene(d,phase,tick)
    story(d,phase,tick)
    if n>=160:
        im=Image.blend(im,Image.new("RGB",(W,H),NAVY),(n-159)/16)
    elif n<8:
        im=Image.blend(Image.new("RGB",(W,H),NAVY),im,0.5+n/16)
    return im


def generate():
    OUT.mkdir(parents=True,exist_ok=True)
    frames=[frame(n) for n in range(168)]
    frames[158].save(OUT / "cyber-lab-signature.png")
    frames[0].save(OUT / "cyber-lab-signature.gif",save_all=True,append_images=frames[1:],duration=STEP_MS,loop=0,optimize=True)
    # A compact contact sheet records the nine key story beats for review.
    picks=[5,31,48,62,82,103,121,139,155]
    sheet=Image.new("RGB",(800,280*3),NAVY)
    for i,n in enumerate(picks):
        sheet.paste(frames[n].resize((400,140)),((i%2)*400,(i//2)*140))
    sheet.crop((0,0,800,700)).save(OUT / "cyber-lab-storyboard.png")


if __name__=="__main__":
    generate()
