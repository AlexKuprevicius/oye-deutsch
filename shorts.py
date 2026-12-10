"""7 Instagram-Testreels (~20 s). Aufruf: V=<sk|bg|na|ch|cl|pl|gk> python3 shorts.py info|stills|audio|part"""
import sys, os, json, math
sys.path.insert(0, "/home/claude/ha"); os.chdir("/home/claude/ha")
from halv import *
from ig7_lines import R
V = os.environ.get("V", "sk"); VD = HA + "ig7/"
NAMES = json.load(open("names.json"))
L = R[V]
PRE = {L[0][0]: 1.5}; [PRE.setdefault(n, 0.95) for n, *_ in L]
POST = {L[-1][0]: 2.1}
KEYS = {"HUNDRED", "FIFTY-FIVE", "REAL", "ST", "NEVER", "LEGEND", "NINETY-ONE.", "THIRTY-ONE", "SAVES.", "BAGEL.", "THREE", "BREAKFAST", "FIFTY-SEVEN",
        "SIXTY-EIGHT", "MORE", "PROBLEM.", "DEFENDERS.", "NINETY-THREE", "EIGHTY-EIGHT", "HERO", "CLIMBING.", "ORANGE.", "CLEMENTINO.", "ROOM,", "SUNGLASSES,",
        "CONTRACT", "EIGHT", "PLAYERS.", "PERSON", "DEFEND.", "TWENTY-SEVEN", "CONCEDED.", "EIGHTY-EIGHTH", "LOSING.", "GOALKEEPER", "CORNER.", "WRONG?", "BACK,"}
tl = Timeline(L, PRE, POST, KEYS, voice_dir=VD, start=0.1, tail=0.4)
S = tl.ST; ids = [n for n, *_ in L]
def wt(i, w): return tl.wt(ids[i], w)

def card(im, cx, cy, s, name, ovr, pos, line2, T, base=(214, 168, 52), tagcol=INK):
    w, h = int(300 * s), int(420 * s); cv = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(cv)
    d.rounded_rectangle([0, 0, w - 1, h - 1], int(28 * s), fill=base, outline=INK, width=max(3, int(7 * s)))
    d.rounded_rectangle([int(14 * s), int(14 * s), w - int(14 * s), h - int(14 * s)], int(20 * s), outline=(255, 246, 200), width=max(2, int(4 * s)))
    d.text((int(36 * s), int(30 * s)), str(ovr), font=F(int(96 * s)), fill=tagcol, anchor="lt"); d.text((int(40 * s), int(136 * s)), pos, font=F(int(40 * s)), fill=tagcol, anchor="lt")
    d.ellipse([w / 2 - 70 * s, 110 * s, w / 2 + 70 * s, 250 * s], fill=(122, 28, 46), outline=INK, width=max(2, int(5 * s)))
    d.text((w / 2, 180 * s), "HA", font=F(int(64 * s)), fill=(242, 214, 140), anchor="mm")
    f = F(int(50 * s)); nm = name.upper()
    while d.textlength(nm, font=f) > w - 40 * s and f.size > 10: f = F(f.size - 2)
    d.text((w / 2, 300 * s), nm, font=f, fill=tagcol, anchor="mm"); d.text((w / 2, 360 * s), line2, font=F(int(30 * s)), fill=(90, 20, 30), anchor="mm")
    sh = Image.new("RGBA", (w, h), (0, 0, 0, 0)); sd = ImageDraw.Draw(sh); x0 = int((T * 200) % (w * 2.2)) - w
    sd.polygon([(x0, 0), (x0 + 60 * s, 0), (x0 + 60 * s - h * .4, h), (x0 - h * .4, h)], fill=(255, 255, 255, 80)); cv.alpha_composite(sh)
    a = cv.split()[3]; cv.putalpha(a); im.alpha_composite(cv, (int(cx - w / 2), int(cy - h / 2)))
def counter_box(d, y, label, val, col=GOLDC, k=1.0):
    if k <= 0: return
    w = 420 * min(1, k); d.rounded_rectangle([540 - w, y - 150, 540 + w, y + 150], 34, fill=(18, 14, 16), outline=col, width=10)
    if k > .6: shadow_text(d, (540, y - 35), str(val), F(170), WHITE, sw=9); d.text((540, y + 105), label, font=F(52), fill=col, anchor="mm")
def count(T, t0, n, dur=1.6): return int(n * ease(clamp((T - t0) / dur))) if T > t0 else 0
def night(ctx, T):
    stadium(ctx, T, 0.9); g = cairo.LinearGradient(0, 0, 0, 520); g.add_color_stop_rgba(0, .05, .05, .12, 1); g.add_color_stop_rgba(1, .05, .05, .12, 0)
    ctx.rectangle(0, 0, W, 520); ctx.set_source(g); ctx.fill()
    for x in (120, 960):
        ctx.move_to(x, 60); ctx.line_to(x - 260, 900); ctx.line_to(x + 260, 900); ctx.close_path(); ctx.set_source_rgba(1, 1, .85, .06); ctx.fill()
        rrect(ctx, x - 60, 40, 120, 50, 8); ctx.set_source_rgb(1, 1, .9); ctx.fill()
def goal_front(ctx, cx=540, y=1000, w=760, h=300):
    ctx.set_source_rgba(1, 1, 1, .25); ctx.set_line_width(2)
    for k in range(0, w, 30): ctx.move_to(cx - w / 2 + k, y - h); ctx.line_to(cx - w / 2 + k + 20, y); ctx.stroke()
    for k in range(0, h, 30): ctx.move_to(cx - w / 2, y - h + k); ctx.line_to(cx + w / 2, y - h + k); ctx.stroke()
    ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(14); ctx.move_to(cx - w / 2, y); ctx.line_to(cx - w / 2, y - h); ctx.line_to(cx + w / 2, y - h); ctx.line_to(cx + w / 2, y); ctx.stroke()
def ball(ctx, x, y, r): circle(ctx, x, y, r, rgb(250, 250, 250), 3); circle(ctx, x, y, r * .35, INK_C)
def skibidi(ctx, x, y, s, T, run=0.0):
    mini(ctx, x, y, s, shirt=MAR, skin=SKS[1], num=7, T=T, i=1, hair=rgb(20, 16, 14), run=run)
    by = -abs(math.sin(T * 9 + 1)) * 3 * run
    for cx_, cy_ in ((-16, -88), (-6, -94), (6, -94), (16, -88), (-20, -78), (20, -78)): circle(ctx, x + cx_ * s, y + (cy_ + by) * s, 7 * s, rgb(20, 16, 14))
    ctx.new_path(); ctx.arc(x, y + (-52 + by) * s, 12 * s, 0.15 * math.pi, 0.85 * math.pi); ctx.set_source_rgb(*rgb(242, 193, 78)); ctx.set_line_width(3 * s); ctx.stroke()
def keeper(ctx, x, y, s, T, i=0, run=0.0, shirt=None, glove=True):
    mini(ctx, x, y, s, shirt=shirt or rgb(230, 170, 40), num=1, T=T, i=i, run=run)
    if glove:
        for gx in (-26, 26): circle(ctx, x + gx * s, y - 40 * s, 9 * s, rgb(250, 250, 250), 2.5)
def bagel_ring(ctx, x, y, r):
    circle(ctx, x, y, r, rgb(196, 134, 64), 4); circle(ctx, x, y, r * .38, rgb(250, 240, 220), 3)
    for k in range(9): a = k * 0.7; circle(ctx, x + math.cos(a) * r * .7, y + math.sin(a) * r * .7, r * .06, rgb(250, 245, 230))
def clementino(ctx, x, y, s, T, wave=True):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(10, -118); ctx.curve_to(40, -170, 90, -160, 110, -140); ctx.curve_to(80, -120, 40, -116, 10, -118); fill_stroke(ctx, rgb(80, 150, 60), 4)
    circle(ctx, 0, 0, 120, rgb(240, 140, 30), 6)
    for ex in (-42, 42): rrect(ctx, ex - 36, -46, 72, 40, 14); fill_stroke(ctx, rgb(20, 20, 24), 4)
    ctx.move_to(-6, -30); ctx.line_to(6, -30); ctx.set_source_rgb(*INK_C); ctx.set_line_width(6); ctx.stroke()
    ctx.new_path(); ctx.arc(0, 30, 44, 0.15 * math.pi, 0.85 * math.pi); ctx.set_line_width(8); ctx.stroke()
    a = math.sin(T * 9) * 0.5 if wave else 0
    ctx.save(); ctx.translate(108, -10); ctx.rotate(-0.9 + a); limb(ctx, 0, 0, 0, -90, 22, rgb(240, 140, 30), 4); ctx.restore()
    ctx.save(); ctx.translate(-108, 10); limb(ctx, 0, 0, -40, 70, 22, rgb(240, 140, 30), 4); ctx.restore(); ctx.restore()
def bubble(d, x, y, name, msg, k, hi=False):
    if k <= 0: return
    f1, f2 = F(int(44 * min(1, k))), F(int(70 * min(1, k))); w = max(d.textlength(name, font=f1), d.textlength(msg, font=f2)) + 60
    d.rounded_rectangle([x - w / 2, y - 70, x + w / 2, y + 70], 30, fill=(122, 28, 46) if hi else (34, 28, 40), outline=GOLDC if hi else (90, 80, 100), width=6)
    d.text((x, y - 30), name, font=f1, fill=GOLDC if hi else (150, 200, 255), anchor="mm"); d.text((x, y + 24), msg, font=f2, fill=WHITE, anchor="mm")

# ===================== Szenen je Reel
SC = {}; ORDER = []; FRS = {}; SH = []; FX = []; FOC = {"D": (240, 1450), "R": (860, 1450)}
def reg(name, t0, fn): SC[name] = t0; ORDER.append(name); FRS[name] = fn

if V == "sk":
    def a(fi, T, loop):
        s, ctx = new_surface(); night(ctx, T); goal_front(ctx)
        n = 155 if loop else count(T, 0.15, 155, 2.0)
        for b in range(5):
            u = ((T * 1.4 + b * .23) % 1.0); ball(ctx, lerp(200 + b * 170, 400 + b * 70, u), lerp(1500, 640, u), lerp(34, 16, u))
        skibidi(ctx, 540 + math.sin(T * 3) * 120, 1500, 4.4, T, 1.0)
        im = to_image(s); d = ImageDraw.Draw(im); counter_box(d, 400, "GOALS", n)
        if loop or T > S["sk2"] - 0.2: d.rounded_rectangle([200, 1640, 880, 1740], 22, fill=(122, 28, 46), outline=GOLDC, width=6); d.text((540, 1690), "SKIBIDISIGMA123", font=F(66), fill=WHITE, anchor="mm")
        return im
    def b(fi, T, loop):
        s, ctx = new_surface(); ctx.set_source_rgb(*rgb(24, 20, 30)); ctx.paint()
        for k in range(14): rrect(ctx, 40, 60 + k * 130 - (T * 60) % 130, 1000, 100, 24); ctx.set_source_rgba(1, 1, 1, .03); ctx.fill()
        run = clamp((T - wt(1, "never") + 0.2) / 1.2)
        skibidi(ctx, lerp(540, 860, ease(run)), lerp(1480, 1100, ease(run)), lerp(4.2, 3.0, ease(run)), T, 1.0)
        dale(ctx, 200, 2010, 0.95, "point", tl.talking("D", T), T)
        im = to_image(s); d = ImageDraw.Draw(im)
        for j in range(4): bubble(d, 540, 260 + j * 170, NAMES[(j * 53 + 11) % len(NAMES)][:14], ["CB", "LW", "GK", "CM"][j], pop(T, SC["b"] + j * 0.12), False)
        bubble(d, 540, 940, "SkibidiSigma123", "ST", pop(T, wt(1, "typed") - 0.1), True)
        if T > wt(1, "never") - 0.1: stamp(im, 540, 1240, "NEVER STOPPED", T - wt(1, "never") + 0.1, col=GOLDC, rot=-7, size=104)
        return im
    def c(fi, T, loop):
        s, ctx = new_surface(); ctx.set_source_rgb(*rgb(20, 16, 22)); ctx.paint(); confetti(ctx, T, 40, 4)
        ron(ctx, 880, 2010, 1.0, tl.talking("R", T), T); dale(ctx, 200, 2010, 0.95, "cheer", tl.talking("D", T), T)
        im = to_image(s); rays(im, 540, 760, T); d = ImageDraw.Draw(im)
        k = ease(clamp((T - SC["c"] - 0.1) / 0.7)); card(im, 540, int(lerp(1700, 760, k)), 1.6, "SkibidiSigma123", 91, "ST", "LEGEND", T, base=(235, 225, 245), tagcol=(60, 20, 90))
        if T > wt(2, "first") - 0.1: stamp(im, 540, 1260, "FIRST LEGEND", T - wt(2, "first") + 0.1, col=GOLDC, rot=-6, size=110)
        if T > S["sk4"] - 0.1: big_text(d, "STILL TYPING ST", 230, 90, WHITE, pop(T, S["sk4"] - 0.1))
        return im
    reg("a", 0.0, a); reg("b", S["sk2"] - 0.3, b); reg("c", S["sk3"] - 0.35, c); LOOPSC = "a"
    SH = [wt(1, "never") - 0.1, wt(2, "first") - 0.1]; FX = [("roll", 0.2, 0.4), ("cheer", 1.8, 0.3), ("ding", wt(1, "typed"), 0.4), ("fanfare", S["sk3"], 0.35), ("sparkle", S["sk3"], 0.4)]
elif V == "bg":
    def a(fi, T, loop):
        s, ctx = new_surface(); night(ctx, T); goal_front(ctx, 540, 1250, 900, 420)
        dive = math.sin(T * 5); keeper(ctx, 540 + dive * 260, 1250, 4.2, T, 2, 0.6)
        u = (T * 1.25) % 1.0; ball(ctx, 540 + dive * 260 + 40, lerp(1800, 1100, u), lerp(40, 22, u))
        im = to_image(s); d = ImageDraw.Draw(im); counter_box(d, 450, "SAVES", 431 if loop else count(T, 0.15, 431, 1.8))
        return im
    def b(fi, T, loop):
        s, ctx = new_surface(); chalk_bg(ctx); bagel_ring(ctx, 540, 640, 220 + math.sin(T * 4) * 8)
        keeper(ctx, 760, 1450, 3.4, T, 2, 0.3); dale(ctx, 220, 2010, 0.95, "shrug" if T > wt(1, "yes") else "talk", tl.talking("D", T), T)
        im = to_image(s); d = ImageDraw.Draw(im)
        if T > wt(1, "bagel") - 0.1: big_text(d, "BAGEL", 1000, 170, GOLDC, pop(T, wt(1, "bagel") - 0.1))
        if T > wt(1, "nobody") - 0.1: stamp(im, 560, 1200, "NOBODY GETS PAST", T - wt(1, "nobody") + 0.1, col=RED, rot=-6, size=86)
        return im
    def c(fi, T, loop):
        s, ctx = new_surface(); stadium(ctx, T, 1.0); confetti(ctx, T, 40, 9); ron(ctx, 880, 2010, 1.0, tl.talking("R", T), T)
        for j in range(3):
            k = clamp((T - wt(2, "three") - j * 0.2) / 0.3); x = 250 + j * 250; y = 1250 - 200 * ease(k)
            if k > 0:
                rrect(ctx, x - 50, y + 90, 100, 40, 6); fill_stroke(ctx, rgb(90, 60, 40), 4)
                ctx.move_to(x - 70, y - 60); ctx.line_to(x + 70, y - 60); ctx.line_to(x + 40, y + 40); ctx.line_to(x - 40, y + 40); ctx.close_path(); fill_stroke(ctx, rgb(242, 193, 78), 5)
                rrect(ctx, x - 12, y + 40, 24, 50, 4); fill_stroke(ctx, rgb(242, 193, 78), 4)
        im = to_image(s); d = ImageDraw.Draw(im)
        big_text(d, "KEEPER OF THE SEASON", 360, 84, WHITE, pop(T, SC["c"] + 0.1))
        if T > wt(2, "most") - 0.1: stamp(im, 540, 640, "MOST SAVES EVER", T - wt(2, "most") + 0.1, col=GOLDC, rot=-6, size=96)
        if T > S["bg4"] - 0.1: shadow_text(d, (540, 820), "BREAKFAST ITEM", F(int(100 * min(1, pop(T, S["bg4"] - 0.1))) + 1), (220, 160, 90), sw=8)
        return im
    reg("a", 0.0, a); reg("b", S["bg2"] - 0.3, b); reg("c", S["bg3"] - 0.35, c); LOOPSC = "a"
    SH = [wt(1, "nobody") - 0.1, wt(2, "most") - 0.1]; FX = [("roll", 0.2, 0.4), ("thump", 0.9, 0.4), ("thump", 1.7, 0.4), ("groan", wt(1, "yes"), 0.2), ("fanfare", wt(2, "three"), 0.35), ("cheer", S["bg4"], 0.3)]
elif V == "na":
    def turtle(ctx, x, y, s):
        ctx.save(); ctx.translate(x, y); ctx.scale(s, 0.7 * s); ctx.arc(0, 0, 40, math.pi, 2 * math.pi); ctx.restore(); fill_stroke(ctx, rgb(70, 150, 80), 3)
    def a(fi, T, loop):
        s, ctx = new_surface(); chalk_bg(ctx)
        g = 57 if loop else count(T, 0.2, 57, 1.2); gl = 68 if loop else count(T, wt(0, "sixty") - 0.1, 68, 1.2)
        for j, (v, lab, col) in enumerate(((g, "GAMES", rgb(200, 200, 210)), (gl, "GOALS", rgb(242, 193, 78)))):
            x = 300 + j * 480; h = v * 13; rrect(ctx, x - 110, 1500 - h, 220, h + 2, 14); fill_stroke(ctx, col, 5)
        im = to_image(s); d = ImageDraw.Draw(im)
        for j, (v, lab) in enumerate(((g, "GAMES"), (gl, "GOALS"))):
            x = 300 + j * 480; shadow_text(d, (x, 1500 - v * 13 - 90), str(v), F(130), WHITE, sw=8); d.text((x, 1580), lab, font=F(70), fill=GOLDC if j else WHITE, anchor="mm")
        d.rounded_rectangle([300, 260, 780, 380], 24, fill=(122, 28, 46), outline=GOLDC, width=8); d.text((540, 320), "NATHAN", font=F(90), fill=WHITE, anchor="mm")
        return im
    def b(fi, T, loop):
        s, ctx = new_surface(); stadium(ctx, T, 0.8); ron(ctx, 880, 2010, 1.0, tl.talking("R", T), T); dale(ctx, 200, 2010, 0.95, "shrug", False, T)
        im = to_image(s); d = ImageDraw.Draw(im)
        shadow_text(d, (540, 560), "68 > 57", F(int(220 * min(1, pop(T, SC["b"] + 0.1)))) , GOLDC, sw=10)
        if T > wt(1, "more") - 0.1: stamp(im, 540, 860, "MORE GOALS THAN GAMES", T - wt(1, "more") + 0.1, col=RED, rot=-6, size=76)
        return im
    def c(fi, T, loop):
        s, ctx = new_surface(); pitch_bg(ctx, T); v = T - SC["c"]
        nx = 540 + math.sin(v * 1.3) * 260; ny = 1500 - (v * 90) % 900
        for j in range(4):
            mini(ctx, nx + math.cos(j * 1.6) * 260 * (1.2 - 0.3 * math.sin(v * 2 + j)), ny + 220 + j * 50, 2.6, shirt=rgb(110, 110, 120), T=T, i=j, run=1.0)
        mini(ctx, nx, ny, 3.4, shirt=MAR, num=11, T=T, i=3, run=1.0); turtle(ctx, nx, ny - 3.4 * 98, 1.4); ball(ctx, nx + 40, ny + 10, 16)
        dale(ctx, 200, 2010, 0.95, "point", tl.talking("D", T), T)
        if T > S["na4"]: ron(ctx, 880, 2010, 1.0, tl.talking("R", T), T)
        im = to_image(s); d = ImageDraw.Draw(im)
        if T > wt(2, "typed") - 0.1: big_text(d, "A REAL VIEWER", 300, 100, WHITE, pop(T, wt(2, "typed") - 0.1))
        if T > wt(2, "problem") - 0.1: stamp(im, 540, 560, "EVERY DEFENDER'S PROBLEM", T - wt(2, "problem") + 0.1, col=GOLDC, rot=-6, size=72)
        return im
    reg("a", 0.0, a); reg("b", S["na2"] - 0.3, b); reg("c", S["na3"] - 0.35, c); LOOPSC = "a"
    SH = [wt(1, "more") - 0.1, wt(2, "problem") - 0.1]; FX = [("roll", 0.2, 0.4), ("ding", wt(0, "sixty"), 0.4), ("groan", S["na2"] + 0.4, 0.25), ("cheer", SC["c"] + 0.4, 0.25)]
elif V == "ch":
    def a(fi, T, loop):
        s, ctx = new_surface(); night(ctx, T); goal_front(ctx, 540, 1000, 700, 260)
        for b_ in range(4): u = ((T * 1.6 + b_ * .25) % 1.0); ball(ctx, lerp(540, 300 + b_ * 160, u), lerp(1600, 720, u), lerp(36, 16, u))
        mini(ctx, 540, 1640, 4.6, shirt=MAR, num=9, T=T, i=0, hair=HAIRS[2], run=0.8)
        im = to_image(s); d = ImageDraw.Draw(im)
        g = 93 if loop else count(T, 0.15, 93, 1.0); gl = 88 if loop else count(T, wt(0, "eighty") - 0.1, 88, 1.0)
        d.rounded_rectangle([90, 300, 990, 550], 30, fill=(18, 14, 16), outline=GOLDC, width=10)
        shadow_text(d, (310, 400), str(g), F(150), WHITE, sw=8); d.text((310, 500), "GAMES", font=F(50), fill=WHITE, anchor="mm")
        shadow_text(d, (770, 400), str(gl), F(150), GOLDC, sw=8); d.text((770, 500), "GOALS", font=F(50), fill=GOLDC, anchor="mm")
        d.rounded_rectangle([370, 1080, 710, 1180], 22, fill=(122, 28, 46), outline=GOLDC, width=6); d.text((540, 1130), "CHASE", font=F(70), fill=WHITE, anchor="mm")
        return im
    def b(fi, T, loop):
        s, ctx = new_surface(); ctx.set_source_rgb(*rgb(22, 20, 30)); ctx.paint(); dale(ctx, 200, 2010, 0.95, "talk", tl.talking("D", T), T)
        im = to_image(s); rays(im, 640, 760, T, (255, 214, 90, 30)); d = ImageDraw.Draw(im)
        hero = T > wt(1, "hero") - 0.1
        if not hero: card(im, 640, 760, 1.4, "Chase", 57, "ST", "SILVER", T, base=(180, 182, 190))
        else:
            k = ease(clamp((T - wt(1, "hero") + 0.1) / 0.4)); card(im, 640, 760, 1.4 + 0.15 * (1 - k), "Chase", 85, "ST", "HERO", T, base=(70, 130, 220), tagcol=WHITE)
            stamp(im, 640, 1220, "FIRST HERO CARD", T - wt(1, "hero") + 0.1, col=GOLDC, rot=-6, size=90)
        return im
    def c(fi, T, loop):
        s, ctx = new_surface(); stadium(ctx, T, 1.0); confetti(ctx, T, 40, 13); ron(ctx, 880, 2010, 1.0, tl.talking("R", T), T); dale(ctx, 200, 2010, 0.95, "cheer", tl.talking("D", T), T)
        im = to_image(s); rays(im, 540, 700, T); d = ImageDraw.Draw(im)
        k = ease(clamp((T - SC["c"]) / 0.6)); card(im, 540, int(lerp(1600, 720, k)), 1.5, "Chase", 88, "ST", "GOLD", T)
        if T > wt(2, "climbing") - 0.1: stamp(im, 540, 1220, "STILL CLIMBING", T - wt(2, "climbing") + 0.1, col=GRN, rot=-6, size=96)
        if T > S["ch4"] - 0.1: big_text(d, "FROM 57 TO 88", 260, 100, GOLDC, pop(T, S["ch4"] - 0.1))
        return im
    reg("a", 0.0, a); reg("b", S["ch2"] - 0.3, b); reg("c", S["ch3"] - 0.35, c); LOOPSC = "a"
    SH = [wt(1, "hero") - 0.1, wt(2, "climbing") - 0.1]; FX = [("roll", 0.2, 0.4), ("ding", wt(0, "eighty"), 0.4), ("sparkle", wt(1, "hero"), 0.5), ("fanfare", wt(1, "hero"), 0.3), ("cheer", SC["c"] + 0.2, 0.3)]
elif V == "cl":
    def a(fi, T, loop):
        s, ctx = new_surface(); ctx.set_source_rgb(*rgb(20, 14, 18)); ctx.paint()
        lit = 1.0 if loop else ease(clamp((T - 0.1) / 0.6))
        ctx.move_to(420, 0); ctx.line_to(660, 0); ctx.line_to(900, 1500); ctx.line_to(180, 1500); ctx.close_path(); ctx.set_source_rgba(1, .95, .7, .22 * lit); ctx.fill()
        ctx.save(); ctx.translate(540, 1500); ctx.scale(1, .2); ctx.arc(0, 0, 380, 0, 2 * math.pi); ctx.restore(); ctx.set_source_rgba(1, .95, .7, .3 * lit); ctx.fill()
        clementino(ctx, 540, 1180 + math.sin(T * 3) * 10, 2.0 * (0.6 + 0.4 * lit), T)
        dale(ctx, 170, 2010, 0.85, "shrug", tl.talking("D", T), T)
        im = to_image(s); d = ImageDraw.Draw(im); big_text(d, "OUR MASCOT", 400, 130, GOLDC, 1.0 if loop else pop(T, 0.2))
        if loop or T > wt(0, "orange") - 0.1: stamp(im, 540, 640, "IS AN ORANGE", 5 if loop else T - wt(0, "orange") + 0.1, col=(240, 140, 30), rot=-6, size=110)
        return im
    def b(fi, T, loop):
        s, ctx = new_surface(); ctx.set_source_rgb(*rgb(24, 20, 30)); ctx.paint(); ron(ctx, 880, 2010, 1.0, tl.talking("R", T), T)
        clementino(ctx, 300, 1500, 1.1, T)
        im = to_image(s); d = ImageDraw.Draw(im); v = T - SC["b"]
        opts = [("SIR JUICE", .22), ("VITAMIN STEVE", .31), ("CLEMENTINO", .47)]
        for j, (nm, p) in enumerate(opts):
            y = 330 + j * 170; k = ease(clamp((v - 0.2 - j * 0.1) / 0.8)); win = j == 2 and T > wt(1, "clementino") - 0.1
            d.rounded_rectangle([80, y - 60, 1000, y + 60], 22, fill=(122, 28, 46) if win else (40, 34, 46), outline=GOLDC if win else (90, 80, 100), width=6)
            d.rounded_rectangle([86, y - 54, 86 + (908 * p * 1.9) * k, y + 54], 18, fill=(240, 140, 30) if win else (80, 70, 96))
            d.text((120, y), nm, font=F(64), fill=WHITE, anchor="lm"); d.text((970, y), f"{int(p * 100 * k)}%", font=F(60), fill=WHITE, anchor="rm")
        big_text(d, "THE LIVE CHAT VOTED", 160, 80, WHITE, pop(T, SC["b"] + 0.1))
        if T > wt(1, "clementino") - 0.1: stamp(im, 600, 1000, "CLEMENTINO", T - wt(1, "clementino") + 0.1, col=(240, 140, 30), rot=-6, size=120)
        return im
    def c(fi, T, loop):
        s, ctx = new_surface(); ctx.set_source_rgb(*rgb(250, 226, 170)); ctx.paint()
        rrect(ctx, 600, 1150, 440, 220, 20); fill_stroke(ctx, rgb(200, 60, 80), 5); clementino(ctx, 820, 1020, 1.0, T)
        dale(ctx, 220, 2010, 0.95, "angry" if T > S["cl4"] else "talk", tl.talking("D", T), T)
        if T > S["cl4"] - 0.3: ron(ctx, 880, 2050, 0.9, tl.talking("R", T), T)
        im = to_image(s); d = ImageDraw.Draw(im)
        for j, (w_, lab) in enumerate((("room", "OWN ROOM"), ("sunglasses", "OWN SUNGLASSES"), ("fans", "BETTER FANS"))):
            if T > wt(2, w_) - 0.1: k = pop(T, wt(2, w_) - 0.1); d.rounded_rectangle([60, 260 + j * 130, 60 + 560 * min(1, k), 370 + j * 130], 20, fill=(18, 14, 16), outline=GOLDC, width=6); d.text((90, 315 + j * 130), lab, font=F(64), fill=WHITE, anchor="lm") if k > .6 else None
        if T > wt(3, "contract") - 0.1: stamp(im, 600, 780, "BETTER CONTRACT", T - wt(3, "contract") + 0.1, col=RED, rot=-6, size=96)
        return im
    reg("a", 0.0, a); reg("b", S["cl2"] - 0.3, b); reg("c", S["cl3"] - 0.35, c); LOOPSC = "a"
    SH = [wt(1, "clementino") - 0.1, wt(3, "contract") - 0.1]; FX = [("sparkle", 0.2, 0.45), ("roll", SC["b"] + 0.2, 0.35), ("fanfare", wt(1, "clementino"), 0.35), ("cheer", wt(1, "clementino"), 0.25), ("groan", S["cl4"] + 0.4, 0.25)]
elif V == "pl":
    def a(fi, T, loop):
        s, ctx = new_surface(); ctx.set_source_rgb(*rgb(20, 16, 22)); ctx.paint()
        im = to_image(s); d = ImageDraw.Draw(im)
        for row in range(26):
            y = (row * 74 + T * 110) % (26 * 74) - 60; off = (row * 37) % 5
            line = "   ".join(NAMES[(row * 9 + c_ + off) % len(NAMES)][:13] for c_ in range(5))
            d.text((540 + math.sin(row) * 40, y), line, font=F(44), fill=(120, 90, 110), anchor="mm")
        n = 800 if loop else count(T, 0.15, 800, 2.0); counter_box(d, 900, "PLAYERS · ONE SEASON", n)
        return im
    def b(fi, T, loop):
        s, ctx = new_surface(); ctx.set_source_rgb(*rgb(24, 20, 30)); ctx.paint(); dale(ctx, 200, 2010, 0.95, "talk", tl.talking("D", T), T)
        v = T - SC["b"]
        for j in range(24):
            x = 300 + (j % 6) * 130; y = 700 + (j // 6) * 170; k = clamp((v - j * 0.06) / 0.3)
            if k > 0: mini(ctx, x, y + (1 - ease(k)) * 80, 2.2, shirt=[MAR, rgb(40, 90, 170), rgb(30, 30, 34), rgb(200, 120, 40)][j % 4], T=T, i=j)
        im = to_image(s); d = ImageDraw.Draw(im)
        for j in range(24):
            x = 300 + (j % 6) * 130; y = 700 + (j // 6) * 170
            if v - j * 0.06 > 0.3: d.text((x, y - 240), NAMES[(j * 61 + 7) % len(NAMES)][:9], font=F(30), fill=WHITE, anchor="mm", stroke_width=3, stroke_fill=INK)
        if T > wt(1, "real") - 0.1: big_text(d, "EVERY ONE A REAL PERSON", 300, 86, GOLDC, pop(T, wt(1, "real") - 0.1))
        return im
    def c(fi, T, loop):
        s, ctx = new_surface(); pitch_bg(ctx, T); v = T - SC["c"]
        for j in range(5): mini(ctx, 300 + j * 120, 900 + (j % 2) * 60, 2.6, shirt=MAR, T=T, i=j, run=0.2 + 0.8 * (v > 0.6))
        u = (v * 1.1) % 1.0; ball(ctx, lerp(540, 520, u), lerp(1500, 300, u), lerp(30, 16, u))
        ron(ctx, 880, 2010, 1.0, tl.talking("R", T), T); dale(ctx, 200, 2010, 0.95, "angry", tl.talking("D", T), T)
        im = to_image(s); d = ImageDraw.Draw(im)
        if T > wt(2, "defend") - 0.1: stamp(im, 540, 620, "CAN'T DEFEND", T - wt(2, "defend") + 0.1, col=RED, rot=-7, size=120)
        if T > S["pl4"] - 0.1: counter_box(d, 1140, "GOALS CONCEDED", count(T, S["pl4"], 227, 1.2), RED, pop(T, S["pl4"] - 0.1, 0.35))
        return im
    reg("a", 0.0, a); reg("b", S["pl2"] - 0.3, b); reg("c", S["pl3"] - 0.35, c); LOOPSC = "a"
    SH = [wt(2, "defend") - 0.1]; FX = [("roll", 0.2, 0.4), ("ding", 2.2, 0.35), ("pop", SC["b"] + 0.3, 0.4), ("groan", wt(2, "defend"), 0.3), ("roll", S["pl4"], 0.3)]
else:  # gk
    def topview(ctx, T, kx, ky, attack=1.0):
        ctx.set_source_rgb(*rgb(44, 120, 50)); ctx.paint()
        for k in range(10): ctx.rectangle(0, k * 200, W, 100); ctx.set_source_rgb(*rgb(50, 130, 56)); ctx.fill()
        ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(6); ctx.rectangle(60, 60, 960, 1800); ctx.stroke(); ctx.rectangle(260, 60, 560, 300); ctx.stroke(); ctx.rectangle(260, 1560, 560, 300); ctx.stroke()
        ctx.move_to(60, 960); ctx.line_to(1020, 960); ctx.stroke(); rrect(ctx, 440, 30, 200, 30, 4); ctx.stroke(); rrect(ctx, 440, 1860, 200, 30, 4); ctx.stroke()
        for j in range(6): mini(ctx, 340 + (j % 3) * 170 + math.sin(T * 2 + j) * 10, 260 + (j // 3) * 120, 1.8, shirt=rgb(110, 110, 120), T=T, i=j)
        for j in range(5): mini(ctx, 380 + j * 90 + math.sin(T * 3 + j) * 12, 330 + (j % 2) * 70, 1.8, shirt=MAR, T=T, i=j + 3, run=0.5)
        keeper(ctx, kx, ky, 2.1, T, 1, 1.0 if attack else 0, shirt=rgb(60, 200, 90))
        ctx.move_to(1000, 80); ctx.line_to(1000, 20); ctx.line_to(1040, 35); ctx.line_to(1000, 50); ctx.set_source_rgb(1, .8, .2); ctx.fill()
    def a(fi, T, loop):
        s, ctx = new_surface(); topview(ctx, T, 540, 1830, 0)
        im = to_image(s); d = ImageDraw.Draw(im)
        d.rounded_rectangle([210, 700, 870, 900], 30, fill=(18, 14, 16), outline=RED, width=10)
        shadow_text(d, (540, 760), "88'", F(80), RED); shadow_text(d, (540, 850), "HAL 2 - 3", F(90), WHITE)
        if loop or T > wt(0, "corner") - 0.1: stamp(im, 540, 1080, "CORNER", 5 if loop else T - wt(0, "corner") + 0.1, col=GOLDC, rot=-6, size=120)
        return im
    def b(fi, T, loop):
        u = ease(clamp((T - wt(1, "goalkeeper") + 0.3) / 2.6)); s, ctx = new_surface(); topview(ctx, T, lerp(540, 560, u), lerp(1830, 330, u))
        im = to_image(s); d = ImageDraw.Draw(im)
        big_text(d, "NEW RULE", 560, 140, GOLDC, pop(T, SC["b"] + 0.1))
        if T > wt(1, "goalkeeper") - 0.1: stamp(im, 540, 1150, "KEEPER UP!", T - wt(1, "goalkeeper") + 0.1, col=RED, rot=-6, size=140)
        return im
    def c(fi, T, loop):
        s, ctx = new_surface(); stadium(ctx, T, 0.6); goal_front(ctx, 540, 1250, 760, 330)
        ron(ctx, 880, 2010, 1.0, tl.talking("R", T), T); dale(ctx, 200, 2010, 0.95, "angry" if T > S["gk4"] else "shrug", tl.talking("D", T), T)
        v = T - SC["c"]
        if T > S["gk4"] - 0.2:
            for j in range(3): mini(ctx, lerp(200 + j * 300, 540, clamp(v / 3)), lerp(1700, 1260, clamp(v / 3)), 2.4, shirt=rgb(110, 110, 120), T=T, i=j, run=1.0)
        im = to_image(s); d = ImageDraw.Draw(im)
        shadow_text(d, (540, 1050), "EMPTY GOAL", F(int(110 * min(1, pop(T, SC["c"] + 0.2)))) , WHITE, sw=8)
        if T > S["gk4"] - 0.1: stamp(im, 540, 560, "NOT COMING BACK", T - S["gk4"] + 0.1, col=RED, rot=-6, size=100)
        return im
    reg("a", 0.0, a); reg("b", S["gk2"] - 0.3, b); reg("c", S["gk3"] - 0.35, c); LOOPSC = "a"
    SH = [wt(1, "goalkeeper") - 0.1, S["gk4"] - 0.1]; FX = [("thump", 0.3, 0.4), ("ding", wt(0, "corner"), 0.35), ("roll", wt(1, "goalkeeper"), 0.4), ("cheer", wt(1, "goalkeeper") + 0.3, 0.3), ("groan", S["gk4"], 0.3)]

for k in ORDER[1:]: FX.append(("whoosh", SC[k] - 0.12, 0.3))
for t_ in SH: FX.append(("thump", t_, 0.45))
FOC.update({"P": (540, 960)}); CAPY = 1790
def scene_at(T):
    s_ = ORDER[0]
    for k in ORDER:
        if T >= SC[k]: s_ = k
    return s_
def frame(fi):
    T = fi / FPS; loop = fi == 0 or T > tl.END - 0.4
    sc = LOOPSC if loop else scene_at(T); im = FRS[sc](fi, T, loop)
    im = camera(im, T, tl, SC, ORDER, SH, FOC, fi) if not loop else apply_cam(im, 1.04, 540, 960)
    if not loop: tl.captions(ImageDraw.Draw(im), T, CAPY)
    return finish(im, fi)
if __name__ == "__main__":
    a_ = sys.argv[1]
    if a_ == "info": print(V, round(tl.END, 2), {k: round(v, 2) for k, v in SC.items()})
    elif a_ == "stills":
        for t in map(float, sys.argv[2:]): frame(int(t * FPS)).save(f"/home/claude/work/r_{V}_{t:.2f}.jpg", quality=85)
    elif a_ == "audio": print("LUFS", build_audio(tl, FX, f"mix_r_{V}.wav", seed=len(V) * 17 + ord(V[0])))
    elif a_ == "part":
        i, n = int(sys.argv[2]), int(sys.argv[3]); print(render(frame, f"r_{V}_part{i}.mp4", tl.N * i // n, tl.N * (i + 1) // n, "16M", "32M"))
