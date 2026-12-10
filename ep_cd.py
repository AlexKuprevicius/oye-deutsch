"""The Complaints Department (10.12.2026) – 9 echte Zuschauer beschweren sich bei Dale, dann Ultras-Teaser."""
import sys, os, json, math
sys.path.insert(0, "/home/claude/ha"); os.chdir("/home/claude/ha")
from halv import *
import soundfile as _sf
from cd_lines import L_CD
VD = HA + "cd/"
NAMES = json.load(open("names.json"))
d15 = len(_sf.read(VD + "cd15.wav")[0]) / 44100
PRE = {"cd1": 0.25, "cd2": 0.6, "cd3": 0.15, "cd4": 0.5, "cd5": 0.7, "cd6": 0.2, "cd7": 0.7, "cd8": 0.2, "cd9": 0.7, "cd10": 0.2, "cd11": 0.3,
       "cd12": 0.7, "cd13": 0.15, "cd14": 0.15, "cd15": 0.7, "cd15b": -d15 + 0.06, "cd16": 0.2, "cd17": 0.3, "cd18": 0.15, "cd19": 0.7, "cd20": 0.2,
       "cd21": 1.5, "cd22": 0.75, "cd23": 4.8}
POST = {"cd11": 0.9, "cd14": 1.1, "cd18": 0.3, "cd22": 0.5, "cd23": 2.3}
KEYS = {"NINE", "COMPLAIN.", "REAL", "QUEUE.", "FRONT?", "FORTY", "ALWAYS", "NEVER", "O.G.!", "NOW.", "HAPPY?", "TWENTY-SEVEN", "EIGHTY", "NEXT.", "CB.",
        "POSITION,", "N.", "JUST", "SUBBED!", "ONE", "SECOND!", "ONCE,", "SCORED.", "YESTERDAY.", "FOURTEEN", "BEST", "ELEVEN.", "RINSED", "TWO.", "WORTH",
        "CAR", "PARK.", "WHO", "IN?"}
tl = Timeline(L_CD, PRE, POST, KEYS, voice_dir=VD, tail=0.5)
S = tl.ST
SC = {"office": 0.0, "ivanov": S["cd2"] - 0.3, "ivanov2": S["cd4"] - 0.35, "omar": S["cd5"] - 0.35, "james": S["cd7"] - 0.35, "lvb": S["cd9"] - 0.35,
      "n": S["cd12"] - 0.35, "subs": S["cd15"] - 0.35, "ryan": S["cd19"] - 0.35, "room": S["cd21"] - 1.35, "queue": S["cd22"] - 0.4, "ultras": S["cd23"] - 4.7}
ORDER = ["office", "ivanov", "ivanov2", "omar", "james", "lvb", "n", "subs", "ryan", "room", "queue", "ultras"]

# Besetzung: Name-Schild, Hemd, Haare, Haut, Nummer
CAST = {
    "ivanov": ("T.IVANOV", rgb(40, 90, 170), HAIRS[1], SKS[0], 4),
    "omar": ("OMAR", rgb(30, 30, 34), HAIRS[1], SKS[1], 10),
    "james": ("JAMES", rgb(200, 120, 40), HAIRS[2], SKS[0], 2),
    "lvb": ("LVB09876", rgb(90, 90, 100), HAIRS[0], SKS[0], 5),
    "n": ("N", rgb(130, 60, 170), HAIRS[1], SKS[2], None),
    "fox": ("FOX", rgb(200, 200, 205), HAIRS[3], SKS[0], 17),
    "caiden": ("CAIDEN", rgb(60, 150, 80), HAIRS[0], SKS[0], 23),
    "kiaan": ("KIAAN", rgb(20, 20, 24), HAIRS[1], SKS[1], 9),
    "ryan": ("RYANHURST19L", MAR, HAIRS[1], SKS[0], 19),
}
LINE_ORDER = ["ivanov", "omar", "james", "lvb", "n", "fox", "caiden", "kiaan", "ryan"]

def crown(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.new_path(); ctx.move_to(-20, 0); ctx.line_to(-22, -22); ctx.line_to(-10, -10); ctx.line_to(0, -26)
    ctx.line_to(10, -10); ctx.line_to(22, -22); ctx.line_to(20, 0); ctx.close_path(); fill_stroke(ctx, rgb(242, 193, 78), 2.5); ctx.restore()

def person(ctx, key, x, y, s, T, i=0, run=0.0):
    nm, sh, hr, sk, num = CAST[key]; mini(ctx, x, y, s, shirt=sh, skin=sk, num=num, T=T, i=i, hair=hr, run=run)
    if key == "ryan": crown(ctx, x, y - s * 96 + math.sin(T * 3) * 3, s * 0.55)

def tag(d, key, x, y, k=1.0, sub=None):
    if k <= 0: return
    nm = CAST[key][0]; f = F(int(62 * min(1, k))); w = d.textlength(nm, font=f) + 50
    gold = key == "ryan"
    d.rounded_rectangle([x - w / 2, y - 44, x + w / 2, y + 44], 22, fill=(122, 28, 46) if gold else (18, 14, 16), outline=GOLDC, width=6)
    d.text((x, y), nm, font=f, fill=GOLDC if gold else WHITE, anchor="mm")
    if sub: d.text((x, y + 74), sub, font=F(40), fill=GOLDC, anchor="mm", stroke_width=5, stroke_fill=INK)

def office_bg(ctx, T):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, .24, .1, .14); g.add_color_stop_rgb(1, .13, .06, .08); ctx.set_source(g); ctx.paint()
    for k in range(9): ctx.rectangle(k * 130 + 20, 0, 18, 1420); ctx.set_source_rgba(1, 1, 1, .035); ctx.fill()
    rrect(ctx, 820, 700, 230, 720, 12); fill_stroke(ctx, rgb(60, 36, 30), 5)          # Tür
    rrect(ctx, 840, 720, 190, 700, 8); ctx.set_source_rgb(*rgb(250, 236, 200)); ctx.fill()  # offen, Licht
    rrect(ctx, 60, 560, 250, 300, 10); fill_stroke(ctx, rgb(240, 232, 214), 5)          # Plakat
    circle(ctx, 185, 690, 80, MAR, 5)
    ctx.set_source_rgb(*rgb(242, 214, 140)); ctx.select_font_face("Sans", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(64)
    e = ctx.text_extents("HA"); ctx.move_to(185 - e.width / 2 - e.x_bearing, 690 + e.height / 2); ctx.show_text("HA")

def floor(ctx):
    ctx.rectangle(0, 1420, W, H); ctx.set_source_rgb(*rgb(70, 48, 36)); ctx.fill()
    for k in range(8): ctx.rectangle(0, 1450 + k * 62, W, 4); ctx.set_source_rgba(0, 0, 0, .2); ctx.fill()
def counter(ctx):
    rrect(ctx, -20, 1420, 640, 560, 0); fill_stroke(ctx, rgb(120, 78, 46), 6)
    rrect(ctx, -20, 1400, 660, 44, 8); fill_stroke(ctx, rgb(150, 102, 62), 6)
    for k in range(3): ctx.rectangle(k * 190 + 40, 1490, 120, 6); ctx.set_source_rgba(0, 0, 0, .18); ctx.fill()
    # Ablage + Stempel
    rrect(ctx, 380, 1352, 150, 50, 6); fill_stroke(ctx, rgb(230, 226, 214), 4)
    rrect(ctx, 560, 1330, 40, 72, 6); fill_stroke(ctx, rgb(122, 28, 46), 4)

def sign(d, T):
    sw = math.sin(T * 1.6) * 1.5
    d.rounded_rectangle([170, 230, 910, 380], 20, fill=(18, 14, 16), outline=GOLDC, width=8)
    shadow_text(d, (540, 305 + sw), "COMPLAINTS", F(118), RED, sw=7)

def clip(im, lines, k, x=540, y=640):
    if k <= 0: return
    d = ImageDraw.Draw(im); w = 700 * min(1, k); h = 120 + 96 * len(lines)
    if w < 80: return
    d.rounded_rectangle([x - w / 2, y - h / 2, x + w / 2, y + h / 2], 22, fill=(70, 46, 30), outline=INK, width=7)
    d.rounded_rectangle([x - w / 2 + 26, y - h / 2 + 40, x + w / 2 - 26, y + h / 2 - 22], 10, fill=(246, 240, 226), outline=INK, width=4)
    d.rounded_rectangle([x - 90, y - h / 2 - 18, x + 90, y - h / 2 + 46], 12, fill=(170, 170, 176), outline=INK, width=5)
    if k < .6: return
    for j, (txt, col, kk) in enumerate(lines):
        if kk > 0:
            f = F(int(76 * min(1.1, kk)))
            while d.textlength(txt, font=f) > w - 90 and f.size > 20: f = F(f.size - 3)
            d.text((x, y - h / 2 + 110 + j * 96), txt, font=f, fill=col, anchor="mm")

def desk(T, key, mode="talk", queue_from=None, cust_x=760, cust_run=0.0, extra=None, dale_x=290):
    s, ctx = new_surface(); office_bg(ctx, T); floor(ctx)
    q = LINE_ORDER[LINE_ORDER.index(queue_from) + 1:] if queue_from else []
    for j, qk in enumerate(q[:6]):                     # Schlange zur Tür
        u = j / 5; person(ctx, qk, lerp(960, 945, u) + math.sin(T * 2 + j) * 3, lerp(1600, 1420, u), lerp(3.0, 2.0, u), T, j)
    if key: person(ctx, key, cust_x, 1800, 4.8, T, 1, cust_run)
    if extra: extra(ctx)
    dale(ctx, dale_x, 1710, 1.2, mode, tl.talking("D", T), T)
    counter(ctx)
    im = to_image(s); d = ImageDraw.Draw(im); sign(d, T); return im, d

def kword(n, w): return tl.wt(n, w)
# ---------------- Szenen
def sc_office(fi, T, loop):
    def line(ctx):
        for j, qk in enumerate(LINE_ORDER[::-1]):
            u = (8 - j) / 8; person(ctx, qk, lerp(760, 950, u), lerp(1800, 1420, u), lerp(4.6, 1.9, u), T, j)
    im, d = desk(T, None, "angry", queue_from=None, extra=line)
    k = 1.0 if loop else pop(T, 0.15, 0.35)
    d.rounded_rectangle([540 - 430 * k, 360, 540 + 430 * k, 560], 30, fill=(122, 28, 46), outline=GOLDC, width=10)
    if k > .6: shadow_text(d, (540, 460), "9 REAL VIEWERS", F(110), WHITE, sw=8)
    if loop or T > kword("cd1", "complain") - 0.1:
        stamp(im, 540, 700, "9 COMPLAINTS", 5 if loop else T - kword("cd1", "complain") + 0.1, col=RED, rot=-7, size=110)
    return im
def sc_ivanov(fi, T, loop):
    walk = clamp((T - S["cd3"] - 0.3) / 0.9) if T > S["cd3"] else 0.0
    if walk <= 0:
        im, d = desk(T, "ivanov", "talk", queue_from="ivanov"); tag(d, "ivanov", 760, 1240, pop(T, SC["ivanov"] + 0.1))
    else:
        im, d = desk(T, None, "point", queue_from="ivanov")
        s2, c2 = new_surface(); person(c2, "ivanov", lerp(760, 950, ease(walk)), lerp(1800, 1400, ease(walk)), lerp(4.8, 1.9, ease(walk)), T, 1, 1.0)
        im.alpha_composite(to_image(s2)); d = ImageDraw.Draw(im)
    if T > kword("cd2", "everyone") - 0.1: big_text(d, "EVERYONE'S IN THE VIDEO?", 490, 70, WHITE, pop(T, kword("cd2", "everyone") - 0.1))
    if T > kword("cd3", "queue") - 0.1: stamp(im, 540, 640, "GET IN THE QUEUE", T - kword("cd3", "queue") + 0.1, col=RED, rot=-6, size=96)
    return im
def sc_ivanov2(fi, T, loop):
    im, d = desk(T, "ivanov", "shrug", queue_from="ivanov"); tag(d, "ivanov", 760, 1240, 1.0)
    big_text(d, "…HE'S AT THE FRONT AGAIN", 490, 66, WHITE, pop(T, SC["ivanov2"] + 0.1))
    k = pop(T, kword("cd4", "forty") - 0.15, 0.35)
    clip(im, [("T.IVANOV", INK, 1.0), ("40 GAMES", (122, 28, 46), pop(T, kword("cd4", "forty") - 0.05))], k, y=700)
    if T > kword("cd4", "always") - 0.1: stamp(im, 560, 920, "ALWAYS HERE", T - kword("cd4", "always") + 0.1, col=GOLDC, rot=-7, size=100)
    return im
def sc_omar(fi, T, loop):
    im, d = desk(T, "omar", "angry" if T < S["cd6"] else "point", queue_from="omar"); tag(d, "omar", 760, 1240, pop(T, SC["omar"] + 0.1))
    if T > kword("cd5", "never") - 0.1: big_text(d, "NEVER IN THE VIDS", 490, 90, WHITE, pop(T, kword("cd5", "never") - 0.1))
    if T > kword("cd5", "o.g") - 0.1: shadow_text(d, (540, 560), "\"I'M OG!\"", F(int(110 * min(1, pop(T, kword("cd5", "o.g") - 0.1))) + 1), GOLDC, sw=8)
    if T > kword("cd6", "vid") - 0.15: stamp(im, 540, 800, "YOU'RE IN THE VID NOW", T - kword("cd6", "vid") + 0.15, col=GRN, rot=-6, size=82)
    return im
def sc_james(fi, T, loop):
    im, d = desk(T, "james", "talk", queue_from="james"); tag(d, "james", 760, 1240, pop(T, SC["james"] + 0.1))
    if T < S["cd8"]: big_text(d, "\"NEVER GET GAME TIME\"", 490, 84, WHITE, pop(T, kword("cd7", "never") - 0.1))
    if T > S["cd8"] - 0.1:
        clip(im, [("JAMES", INK, 1.0), ("27 GAMES", (122, 28, 46), pop(T, kword("cd8", "twenty") - 0.05)), ("884 MINUTES", (122, 28, 46), pop(T, kword("cd8", "eight") - 0.05))], pop(T, S["cd8"] - 0.1, 0.35), y=640)
    if T > kword("cd8", "next") - 0.1: stamp(im, 560, 960, "NEXT.", T - kword("cd8", "next") + 0.1, col=RED, rot=-8, size=150)
    return im
def sc_lvb(fi, T, loop):
    t_red = S["cd10"] + 0.3; back = ease(clamp((T - t_red) / 0.4)) if T > t_red else 0
    im, d = desk(T, "lvb", "shrug" if T > t_red else "talk", queue_from="lvb", dale_x=int(290 - 70 * back)); tag(d, "lvb", 760, 1240, pop(T, SC["lvb"] + 0.1))
    if T > S["cd9"] - 0.05 and T < S["cd10"]: shadow_text(d, (760, 1080), "\"CB.\"", F(int(150 * min(1, pop(T, S["cd9"] - 0.05)) + 1)), WHITE, sw=9)
    if T > S["cd11"] - 0.05: shadow_text(d, (760, 1080), "\"CB.\"", F(int(170 * min(1, pop(T, S["cd11"] - 0.05)) + 1)), GOLDC, sw=9)
    if T > t_red - 0.1 and T < S["cd11"] + 0.4:
        clip(im, [("LVB09876", INK, 1.0), ("RED CARDS: 1", RED, pop(T, t_red))], pop(T, t_red - 0.1, 0.3), y=560)
    if T > S["cd11"] + D_["cd11"] + 0.15: stamp(im, 540, 640, "CB. APPROVED.", T - S["cd11"] - D_["cd11"] - 0.15, col=GRN, rot=-7, size=110)
    return im
def sc_n(fi, T, loop):
    im, d = desk(T, "n", "talk", queue_from="n"); tag(d, "n", 760, 1240, pop(T, SC["n"] + 0.1))
    if T > kword("cd12", "name") - 0.1 and T < S["cd13"]: shadow_text(d, (540, 520), "NAME: N", F(int(120 * min(1, pop(T, kword("cd12", "name") - 0.1))) + 1), WHITE, sw=8)
    if T > S["cd13"] - 0.05 and T < S["cd14"]: big_text(d, "N WHAT?", 480, 110, WHITE, pop(T, S["cd13"] - 0.05))
    t_c = S["cd14"] + D_["cd14"] + 0.1
    if T > S["cd14"] - 0.05:
        clip(im, [("CONTRACT", INK, 1.0), ("N", (122, 28, 46), pop(T, S["cd14"]))], 1.0, y=560)
    if T > t_c: stamp(im, 540, 900, "SHORTEST CONTRACT", T - t_c, col=GOLDC, rot=-6, size=86);
    if T > t_c + 0.35: shadow_text(d, (540, 1010), "IN CLUB HISTORY", F(70), WHITE, sw=7)
    return im
def sc_subs(fi, T, loop):
    def three(ctx):
        for j, k_ in enumerate(("fox", "caiden", "kiaan")):
            person(ctx, k_, [700, 850, 1000][j], 1790 - (j % 2) * 30, 3.9, T, j)
    im, d = desk(T, None, "talk" if T > S["cd17"] else "shrug", queue_from="kiaan", extra=three, dale_x=250)
    d = ImageDraw.Draw(im)
    for j, k_ in enumerate(("fox", "caiden", "kiaan")):
        nm = CAST[k_][0]; f = F(48); x = [700, 850, 1000][j]; w = d.textlength(nm, font=f) + 30
        d.rounded_rectangle([x - w / 2, 1330, x + w / 2, 1394], 16, fill=(18, 14, 16), outline=GOLDC, width=5); d.text((x, 1362), nm, font=f, fill=WHITE, anchor="mm")
    if T < S["cd17"]:
        if T > S["cd15"]: big_text(d, "\"NEVER GET SUBBED!\"", 490, 88, WHITE, pop(T, S["cd15"]))
        if T > kword("cd16", "one") - 0.1: stamp(im, 540, 620, "1 SECOND?!", T - kword("cd16", "one") + 0.1, col=RED, rot=-6, size=110)
    else:
        rows = [("FOX: CAME ON ONCE. SCORED.", (122, 28, 46), pop(T, kword("cd17", "fox") - 0.05)),
                ("CAIDEN: JOINED YESTERDAY", (122, 28, 46), pop(T, kword("cd17", "caiden") - 0.05)),
                ("KIAAN: 14 GAMES", (122, 28, 46), pop(T, kword("cd17", "kiaan") - 0.05))]
        clip(im, rows, pop(T, S["cd17"] - 0.1, 0.35), y=600)
        if T > kword("cd17", "best") - 0.1: stamp(im, 760, 920, "BEST XI", T - kword("cd17", "best") + 0.1, col=GOLDC, rot=-7, size=130)
        if T > S["cd18"] - 0.05: shadow_text(d, (1000, 1250), "\"…OH.\"", F(70), WHITE, sw=6)
    return im
def sc_ryan(fi, T, loop):
    def key_(ctx):
        if T > S["cd20"]:
            u = ease(clamp((T - S["cd20"]) / 0.4)); x = lerp(380, 600, u); y = 1380
            circle(ctx, x, y, 26, rgb(242, 193, 78), 4); rrect(ctx, x + 20, y - 8, 70, 16, 4); fill_stroke(ctx, rgb(242, 193, 78), 4)
    im, d = desk(T, "ryan", "talk", queue_from="ryan", extra=key_); tag(d, "ryan", 760, 1210, pop(T, SC["ryan"] + 0.1), sub="FOUNDER MEMBER")
    if T > kword("cd19", "not") - 0.1: big_text(d, "\"NOT COMPLAINING\"", 490, 90, WHITE, pop(T, kword("cd19", "not") - 0.1))
    if T > kword("cd19", "rinsed") - 0.1: stamp(im, 540, 620, "RINSE ME AGAIN", T - kword("cd19", "rinsed") + 0.1, col=GOLDC, rot=-6, size=96)
    if T > S["cd20"] - 0.05: shadow_text(d, (540, 800), "ROOM 2", F(int(130 * min(1, pop(T, S["cd20"] - 0.05))) + 1), GOLDC, sw=8)
    return im
def clementino(ctx, x, y, s, T, wave=True):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(10, -118); ctx.curve_to(40, -170, 90, -160, 110, -140); ctx.curve_to(80, -120, 40, -116, 10, -118); fill_stroke(ctx, rgb(80, 150, 60), 4)
    circle(ctx, 0, 0, 120, rgb(240, 140, 30), 6)
    for ex in (-42, 42): rrect(ctx, ex - 36, -46, 72, 40, 14); fill_stroke(ctx, rgb(20, 20, 24), 4)
    ctx.move_to(-6, -30); ctx.line_to(6, -30); ctx.set_source_rgb(*INK_C); ctx.set_line_width(6); ctx.stroke()
    ctx.new_path(); ctx.arc(0, 30, 44, 0.15 * math.pi, 0.85 * math.pi); ctx.set_line_width(8); ctx.stroke()
    a = math.sin(T * 9) * 0.5 if wave else 0
    ctx.save(); ctx.translate(108, -10); ctx.rotate(-0.9 + a); limb(ctx, 0, 0, 0, -90, 22, rgb(240, 140, 30), 4); ctx.restore()
    ctx.save(); ctx.translate(-108, 10); limb(ctx, 0, 0, -40, 70, 22, rgb(240, 140, 30), 4); ctx.restore()
    ctx.restore()
def sc_room(fi, T, loop):
    s, ctx = new_surface(); ctx.set_source_rgb(*rgb(52, 40, 44)); ctx.paint()
    for k in range(7): ctx.rectangle(k * 160, 0, 80, H); ctx.set_source_rgba(1, 1, 1, .03); ctx.fill()
    op = ease(clamp((T - SC["room"] - 0.2) / 0.6))
    rrect(ctx, 190, 380, 700, 1150, 10); ctx.set_source_rgb(*rgb(250, 226, 170)); ctx.fill()                  # Zimmer innen
    rrect(ctx, 250, 1060, 580, 200, 20); fill_stroke(ctx, rgb(200, 60, 80), 5)                                   # Bett
    rrect(ctx, 270, 1000, 200, 90, 30); fill_stroke(ctx, rgb(250, 250, 250), 5)
    clementino(ctx, 640, 960 + math.sin(T * 3) * 6, 1.25, T)
    ctx.save(); ctx.translate(190, 380); ctx.scale(1 - 0.85 * op, 1); rrect(ctx, 0, 0, 700, 1150, 8); fill_stroke(ctx, rgb(120, 70, 44), 6); ctx.restore()  # Tür
    rrect(ctx, 160, 350, 760, 40, 6); fill_stroke(ctx, rgb(90, 56, 36), 5)
    person(ctx, "ryan", 540, 1800, 5.0, T, 0)
    im = to_image(s); d = ImageDraw.Draw(im)
    d.rounded_rectangle([400, 200, 680, 320], 16, fill=(242, 193, 78), outline=INK, width=6); d.text((540, 260), "ROOM 2", font=F(80), fill=INK, anchor="mm")
    if op > .8: shadow_text(d, (760, 780), "CLEMENTINO", F(64), (240, 140, 30), sw=6)
    if T > S["cd21"] - 0.05: stamp(im, 540, 1420, "WORTH IT", T - S["cd21"] + 0.05, col=GOLDC, rot=-7, size=130)
    return im
def sc_queue(fi, T, loop):
    s, ctx = new_surface()
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, .98, .62, .38); g.add_color_stop_rgb(.45, .55, .35, .5); g.add_color_stop_rgb(1, .2, .18, .22); ctx.set_source(g); ctx.paint()
    rrect(ctx, 80, 330, 920, 330, 30); fill_stroke(ctx, rgb(60, 30, 40), 6)                   # Stadion
    for k in range(8): rrect(ctx, 120 + k * 112, 380, 70, 90, 6); ctx.set_source_rgba(1, .9, .6, .8); ctx.fill()
    rrect(ctx, 470, 520, 140, 140, 10); fill_stroke(ctx, rgb(30, 20, 24), 5)
    ctx.rectangle(0, 660, W, H); ctx.set_source_rgb(*rgb(70, 72, 80)); ctx.fill()
    for k in range(12): ctx.rectangle(k * 100 + 20, 1100, 50, 8); ctx.set_source_rgb(.95, .95, .9); ctx.fill()
    pts = []
    for j in range(70):
        u = j / 69; x = 540 + math.sin(u * 7.5) * 360 * (0.3 + 0.7 * u); y = lerp(660, 1880, u); pts.append((x, y, lerp(0.8, 3.0, u), j))
    for x, y, sc, j in pts: mini(ctx, x + math.sin(T * 2 + j) * 2, y, sc, shirt=[MAR, rgb(40, 90, 170), rgb(30, 30, 34), rgb(200, 120, 40)][j % 4], T=T, i=j)
    rrect(ctx, 60, 760, 110, 110, 14); fill_stroke(ctx, rgb(30, 90, 200), 5)
    ron(ctx, 880, 2010, 1.0, tl.talking("R", T), T)
    im = to_image(s); d = ImageDraw.Draw(im); d.text((115, 815), "P", font=F(90), fill=WHITE, anchor="mm")
    for x, y, sc, j in pts[20::7]:
        nm = NAMES[(j * 41 + 3) % len(NAMES)][:12]; d.text((x, y - sc * 100), nm, font=F(int(14 + sc * 9)), fill=WHITE, anchor="mm", stroke_width=3, stroke_fill=INK)
    big_text(d, "THE QUEUE", 330, 110, WHITE, pop(T, SC["queue"] + 0.15))
    if T > kword("cd22", "car") - 0.1: stamp(im, 380, 1000, "CAR PARK", T - kword("cd22", "car") + 0.1, col=RED, rot=-7, size=120)
    return im
def ultra(ctx, x, y, s, T, i, kind=0, run=0.0):
    mini(ctx, x, y, s, shirt=[rgb(26, 22, 26), MAR][i % 2], skin=SKS[i % 3], T=T, i=i, hair=rgb(30, 24, 22), run=run)
    by = -abs(math.sin(T * 9 + i)) * 3 * run
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.new_path(); ctx.arc(0, -76 + by, 20.5, math.pi, 2 * math.pi); ctx.close_path(); fill_stroke(ctx, MAR, 2.6)          # Mütze
    ctx.rectangle(-20.5, -82 + by, 41, 5); ctx.set_source_rgb(*rgb(242, 193, 78)); ctx.fill()
    circle(ctx, 0, -98 + by, 6, rgb(242, 193, 78), 2.2)
    for sx in (-1, 1):                                                                                                   # böse Augen
        ctx.move_to(sx * 13, -78 + by); ctx.line_to(sx * 2, -73 + by); ctx.set_source_rgb(*INK_C); ctx.set_line_width(4.2); ctx.stroke()
        ctx.rectangle(sx * 7 - 6, -76 + by, 12, 4.5); ctx.set_source_rgb(*SKS[i % 3]); ctx.fill()
    rrect(ctx, -20, -63 + by, 40, 12, 5); fill_stroke(ctx, MAR, 2.2)                                                     # Schal
    for k in range(4): ctx.rectangle(-18 + k * 10, -62 + by, 4, 10); ctx.set_source_rgb(*rgb(242, 193, 78)); ctx.fill()
    if kind == 0: rrect(ctx, -22, -46 + by, 44, 11, 5); fill_stroke(ctx, SKS[i % 3], 2.2)                                # Arme verschränkt
    elif kind == 1:                                                                                                       # Trommel
        hit = abs(math.sin(T * 2 * math.pi)) ; ctx.save(); ctx.translate(0, -32 + by); ctx.scale(1, .55); ctx.arc(0, 0, 20, 0, 2 * math.pi); ctx.restore(); fill_stroke(ctx, rgb(240, 236, 226), 2.2)
        ctx.move_to(-14, -46 - 8 * hit); ctx.line_to(-4, -34); ctx.move_to(14, -46 - 8 * (1 - hit)); ctx.line_to(4, -34); ctx.set_source_rgb(*INK_C); ctx.set_line_width(3); ctx.stroke()
    elif kind == 2:                                                                                                       # Fahne
        ctx.move_to(22, -20); ctx.line_to(22, -130); ctx.set_source_rgb(.85, .85, .85); ctx.set_line_width(3); ctx.stroke()
        w_ = math.sin(T * 6 + i) * 6; ctx.move_to(22, -130); ctx.curve_to(40, -126 + w_, 56, -134 - w_, 74, -128); ctx.line_to(74, -100); ctx.curve_to(56, -106 - w_, 40, -98 + w_, 22, -102); ctx.close_path(); fill_stroke(ctx, MAR, 2)
        ctx.rectangle(22, -120, 52, 5); ctx.set_source_rgb(*rgb(242, 193, 78)); ctx.fill()
    elif kind == 3:                                                                                                       # Megafon
        ctx.move_to(14, -64 + by); ctx.line_to(40, -76 + by); ctx.line_to(40, -50 + by); ctx.line_to(14, -58 + by); ctx.close_path(); fill_stroke(ctx, rgb(240, 200, 40), 2.2)
    ctx.restore()

def sc_ultras(fi, T, loop):
    v = T - SC["ultras"]; beat = (v % 0.5) < 0.08
    s, ctx = new_surface(); stadium(ctx, T, 0.15)
    ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0.02, 0.02, 0.06, 0.72 - (0.15 if beat else 0)); ctx.paint()
    for k in range(9):                                  # Fahnen
        x = 70 + k * 120; y = 470 + (k % 2) * 40; w_ = math.sin(T * 6 + k) * 18
        ctx.move_to(x, y + 160); ctx.line_to(x, y); ctx.set_source_rgb(.8, .8, .8); ctx.set_line_width(5); ctx.stroke()
        ctx.move_to(x, y); ctx.line_to(x + 90, y + 20 + w_); ctx.line_to(x, y + 60); ctx.close_path(); fill_stroke(ctx, MAR if k % 2 else rgb(242, 193, 78), 3)
    wk = clamp((v - 1.6) / 3.0)
    if wk > 0:
        line = [(-3, 2), (-2, 0), (-1, 1), (0, 3), (1, 0), (2, 1), (3, 2)]
        for j, (off, kind) in enumerate(sorted(line, key=lambda q: abs(q[0]), reverse=True)):
            sc_ = lerp(2.0, 3.5, ease(wk)) * (1.0 if off else 1.1); x = 600 + off * lerp(90, 138, ease(wk)); y = lerp(1380, 1700, ease(wk)) + abs(off) * -22
            ultra(ctx, x, y, sc_, T, j, kind, run=0.35)
        tiny = lerp(1.0, 1.8, ease(wk)); ultra(ctx, 600, lerp(1440, 1840, ease(wk)) - abs(math.sin(T * 7)) * 40, tiny, T, 9, 0, run=1.0)
    dale(ctx, 160, 1960, 0.8, "shrug", tl.talking("D", T), T)
    im = to_image(s); d = ImageDraw.Draw(im)
    if wk > 0.15: shadow_text(d, (540, 1000), "HALVERTON ULTRAS", F(int(96 * min(1, pop(T, SC["ultras"] + 1.9)))) , RED, sw=8)
    u = ease(clamp((v - 0.5) / 1.0))
    if u > 0:
        w = 980 * u; d.rectangle([540 - w / 2, 660, 540 + w / 2, 900], fill=(122, 28, 46), outline=GOLDC, width=8)
        if u > .8: shadow_text(d, (540, 730), "THE ULTRAS", F(110), GOLDC, sw=7); shadow_text(d, (540, 840), "ARE COMING", F(90), WHITE, sw=6)
    if beat: d.rectangle([0, 0, W, H], outline=(242, 193, 78), width=14)
    if T > S["cd23"] + 0.3:
        k = pop(T, S["cd23"] + 0.3, 0.35); shadow_text(d, (540, 470), "COMING TO MATCHDAY LIVE", F(int(64 * min(1, k)) + 1), WHITE, sw=6)
        d.text((540, 560), "IDEA: SKIBIDISIGMA123 & TAY LISSA", font=F(44), fill=GOLDC, anchor="mm", stroke_width=5, stroke_fill=INK)
    return im

D_ = tl.D
FRS = {k: globals()["sc_" + k] for k in ORDER}; LOOPSC = "office"
SH = [kword("cd1", "complain") - 0.1, kword("cd3", "queue") - 0.1, kword("cd4", "always") - 0.1, kword("cd6", "vid") - 0.15, kword("cd8", "next") - 0.1,
      S["cd11"] + D_["cd11"] + 0.15, S["cd14"] + D_["cd14"] + 0.1, kword("cd16", "one") - 0.1, kword("cd17", "best") - 0.1, kword("cd19", "rinsed") - 0.1,
      S["cd21"] - 0.05, kword("cd22", "car") - 0.1]
CUST = (760, 1450)
FOC = {"D": (300, 1300), "R": (860, 1500), "I": CUST, "O": CUST, "J": CUST, "L": CUST, "N": CUST, "Y": CUST, "F": (700, 1450), "K": (850, 1450), "A": (1000, 1450)}
CAPY = 1790
FX = [("whoosh", 0.1, 0.4), ("thump", 0.2, 0.5), ("groan", S["cd3"] + 0.3, 0.2), ("ding", kword("cd4", "forty"), 0.35), ("roll", S["cd8"], 0.3),
      ("pop", S["cd9"], 0.5), ("pop", S["cd11"], 0.6), ("groan", S["cd10"] + 0.3, 0.25), ("ding", S["cd14"] + D_["cd14"] + 0.1, 0.4),
      ("fanfare", kword("cd17", "best"), 0.3), ("sparkle", S["cd20"], 0.45), ("sparkle", SC["room"] + 0.3, 0.4), ("cheer", S["cd21"], 0.25), ("cheer", SC["queue"] + 0.2, 0.2)]
for b in range(int((tl.END - SC["ultras"]) / 0.5) + 1): FX.append(("thump", SC["ultras"] + b * 0.5, 0.75 if b % 2 == 0 else 0.5))
for k in ORDER[1:]: FX.append(("whoosh", SC[k] - 0.12, 0.3))
for t_ in SH: FX.append(("thump", t_, 0.45))
MAXR = ("10500k", "21M")

def camera2(im, T, fi):
    """Mehr Action: stärkere Punch-Zooms, leichtes Wackeln auf Schlagwörtern, Wisch-Übergänge, Beat-Wackler bei den Ultras."""
    z = 1.05 + 0.04 * math.sin(T * 1.3); cx, cy, sh = 540 + math.sin(T * 1.7) * 22, 960 + math.cos(T * 1.3) * 18, 0.0
    for t_ in KT:
        v = T - t_
        if 0 < v < 0.45:
            k = math.sin(clamp(v / 0.1) * math.pi / 2) * (1 - clamp((v - 0.1) / 0.35)); z += 0.16 * k; sh += 7 * math.sin(T * 70) * k
    for t_ in SH:
        if 0 < T - t_ < 0.4: sh += 26 * math.sin(T * 90) * (1 - (T - t_) / 0.4); z += 0.15 * (1 - (T - t_) / 0.4)
    for j, k in enumerate(ORDER[1:]):
        v = T - SC[k]
        if 0 <= v < 0.4: e = 1 - ease(v / 0.4); z += 0.5 * e; cx += (1 if j % 2 else -1) * 260 * e
    if T > SC["ultras"]:
        v = (T - SC["ultras"]) % 0.5
        if v < 0.15: sh += 14 * math.sin(T * 80) * (1 - v / 0.15); z += 0.05 * (1 - v / 0.15)
    for c_, (fx, fy) in FOC.items():
        if tl.talking(c_, T): z += 0.08; cx = lerp(cx, fx, 0.25); cy = lerp(cy, fy, 0.2)
    im = apply_cam(im, z, cx, cy, sh)
    for t_ in SH:
        if 0 < T - t_ < 0.12: im = Image.blend(im.convert("RGB"), Image.new("RGB", (W, H), (255, 255, 255)), 0.35 * (1 - (T - t_) / 0.12)).convert("RGBA")
    return im
KT = tl.key_times()

def scene_at(T):
    s_ = ORDER[0]
    for k in ORDER:
        if T >= SC[k]: s_ = k
    return s_
def frame(fi):
    T = fi / FPS; loop = fi == 0 or T > tl.END - 0.4
    sc = LOOPSC if loop else scene_at(T); im = FRS[sc](fi, T, loop)
    im = camera2(im, T, fi) if not loop else apply_cam(im, 1.04, 540, 960)
    if not loop: tl.captions(ImageDraw.Draw(im), T, CAPY)
    return finish(im, fi)
if __name__ == "__main__":
    a = sys.argv[1]
    if a == "info": print(round(tl.END, 2), {k: round(v, 2) for k, v in SC.items()})
    elif a == "stills":
        for t in map(float, sys.argv[2:]): frame(int(t * FPS)).save(f"/home/claude/work/cd_{t:.2f}.jpg", quality=85)
    elif a == "audio":
        print("LUFS", build_audio(tl, FX, "mix_cd.wav", seed=41))
        import pyloudnorm as pln
        from pedalboard import Pedalboard, Limiter
        y, sr = _sf.read("mix_cd.wav", dtype="float32"); y = y.mean(1) if y.ndim > 1 else y
        c, _ = _sf.read("song_chant.wav", dtype="float32"); c = c.mean(1) if c.ndim > 1 else c
        i0 = int((SC["ultras"] + 0.3) * sr); seg = c[:len(y) - i0].copy()
        seg *= 10 ** ((-17 - pln.Meter(sr).integrated_loudness(c)) / 20)
        g = np.ones(len(seg), np.float32); g[:int(sr * .6)] = np.linspace(0, 1, int(sr * .6))
        a0, a1 = int((S["cd23"] - SC["ultras"] - 0.45) * sr), int((S["cd23"] + D_["cd23"] - SC["ultras"]) * sr)
        g[max(0, a0):a1] = 0.3; g = np.convolve(g, np.ones(int(sr * .2)) / int(sr * .2), mode="same")
        g[-int(sr * .6):] *= np.linspace(1, 0, int(sr * .6))
        y[i0:i0 + len(seg)] = y[i0:i0 + len(seg)] * 0.55 + seg * g
        l = pln.Meter(sr).integrated_loudness(y); y = pln.normalize.loudness(y, l, -14.0)
        y = Pedalboard([Limiter(threshold_db=-1.5, release_ms=80)])(y[None, :].astype(np.float32), sr)[0]
        y *= 10 ** ((-14 - pln.Meter(sr).integrated_loudness(y)) / 20); _sf.write("mix_cd.wav", y, sr)
        print("mit Song", round(pln.Meter(sr).integrated_loudness(y), 1))
    elif a == "part":
        i, n = int(sys.argv[2]), int(sys.argv[3]); print(render(frame, f"cd_part{i}.mp4", tl.N * i // n, tl.N * (i + 1) // n, *MAXR))
