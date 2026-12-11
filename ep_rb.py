"""Relegation Battle (11.12.2026) – Halverton Platz 15 von 16, Krisensitzung in der Kabine, Linienrichter P_Moore420, Burgerwagen."""
import sys, os, json, math
sys.path.insert(0, "/home/claude/ha"); os.chdir("/home/claude/ha")
from halv import *
import soundfile as _sf
from rb_lines import L_RB
VD = HA + "rb/"
PRE = {"rb1": 0.3, "rb2": 0.45, "rb3": 0.2, "rb4": 0.35, "rb5": 0.2, "rb6": 0.8, "rb7": 0.3, "rb8": 0.25, "rb9": 0.3, "rb10": 0.9,
       "rb11": 0.3, "rb12": 0.25, "rb13": 0.3, "rb13b": 0.35, "rb14": 0.9, "rb15": 0.45, "rb16": 0.25, "rb17": 3.6, "rb18": 0.3}
POST = {"rb1": 0.5, "rb3": 0.3, "rb5": 0.5, "rb9": 0.9, "rb13b": 0.6, "rb14": 0.7, "rb16": 0.3, "rb18": 2.2}
KEYS = {"FIFTEENTH.", "SIXTEEN.", "RELEGATION", "BATTLE.", "SEVENTY-TWO", "MOST", "HUNDRED", "TEN,", "SIXTEEN-NIL", "CUP.", "DOESN'T", "EMERGENCY",
        "NINETY-TWO.", "BEST", "ELEVEN-EIGHT", "DEFENDERS?", "SIXTY-ONE", "ST,", "TWENTY.", "TWENTY?", "TWENTY-FIVE,", "LINESMAN.", "LINO.",
        "SIDE", "BURGER", "VAN.", "PITCH.", "DEFEND", "LIVES."}
tl = Timeline(L_RB, PRE, POST, KEYS, voice_dir=VD, tail=0.4)
S = tl.ST; D_ = tl.D
def kw(n, w): return tl.wt(n, w)
def end(n): return S[n] + D_[n]
SC = {"table": 0.0, "tay": S["rb6"] - 0.45, "ski": S["rb10"] - 0.5, "lino": S["rb14"] - 0.5, "van": end("rb16") + 0.35}
ORDER = ["table", "tay", "ski", "lino", "van"]
VAN_IN = (SC["van"] + 0.3, S["rb17"] - 0.3)

# ---------------- Requisiten
def keeper_mini(ctx, x, y, s, T, talk=False, expr="neutral", arms=None, i=2):
    mini(ctx, x, y, s, shirt=rgb(232, 178, 36), num=1, T=T, i=i, hair=HAIRS[2], talk=talk, expr=expr, arms=arms)
    for gx in (-26, 26): circle(ctx, x + gx * s, y - 40 * s, 8 * s, rgb(250, 250, 250), 2.2)
def skibidi_mini(ctx, x, y, s, T, talk=False, expr="neutral", arms=None):
    mini(ctx, x, y, s, shirt=MAR, skin=SKS[1], num=9, T=T, i=1, hair=rgb(20, 16, 14), talk=talk, expr=expr, arms=arms)
    for cx_, cy_ in ((-16, -88), (-6, -94), (6, -94), (16, -88), (-20, -78), (20, -78)): circle(ctx, x + cx_ * s, y + cy_ * s, 7 * s, rgb(20, 16, 14))
def lino_mini(ctx, x, y, s, T, wave=0.0):
    mini(ctx, x, y, s, shirt=rgb(250, 212, 40), num=None, T=T, i=0, hair=rgb(170, 110, 60), expr="happy")
    ctx.save(); ctx.translate(x + 26 * s, y - 46 * s); ctx.rotate(-0.35 - wave * math.sin(T * 9) * 0.35)
    ctx.move_to(0, 0); ctx.line_to(0, -60 * s); ctx.set_source_rgb(.9, .9, .9); ctx.set_line_width(3 * s); ctx.stroke()
    for r_ in range(2):
        for c_ in range(2):
            ctx.rectangle(c_ * 14 * s, -60 * s + r_ * 12 * s, 14 * s, 12 * s); ctx.set_source_rgb(*(rgb(230, 40, 40) if (r_ + c_) % 2 == 0 else rgb(250, 212, 40))); ctx.fill()
    ctx.rectangle(0, -60 * s, 28 * s, 24 * s); ctx.set_source_rgb(*INK_C); ctx.set_line_width(1.5 * s); ctx.stroke()
    ctx.restore()

def dressing_room(ctx, T):
    ctx.set_source_rgb(*rgb(30, 52, 56)); ctx.paint()
    for yy in range(0, 1300, 64):                              # Fliesen
        for xx in range(0, W, 64): ctx.rectangle(xx + 2, yy + 2, 60, 60); ctx.set_source_rgba(1, 1, 1, .025 + .015 * ((xx // 64 + yy // 64) % 2)); ctx.fill()
    ctx.rectangle(0, 1300, W, H); ctx.set_source_rgb(*rgb(58, 62, 70)); ctx.fill()
    for k in range(9): ctx.rectangle(0, 1330 + k * 70, W, 3); ctx.set_source_rgba(0, 0, 0, .25); ctx.fill()
    names = ["TAY LISSA", "SKIBIDI", "BAGEL", "ETHAN", "AKAY", "CHASE", "MASON"]
    for k, nm in enumerate(names):                              # Spinde
        x = 14 + k * 152; rrect(ctx, x, 830, 142, 470, 6); fill_stroke(ctx, MAR if k % 2 == 0 else MAR_D, 4)
        for v in range(4): ctx.rectangle(x + 40, 870 + v * 14, 62, 5); ctx.set_source_rgba(0, 0, 0, .35); ctx.fill()
        rrect(ctx, x + 14, 960, 114, 34, 4); fill_stroke(ctx, CREAM, 2.5)
        ctx.select_font_face("Sans", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(18); e = ctx.text_extents(nm)
        ctx.move_to(x + 71 - e.width / 2 - e.x_bearing, 984); ctx.set_source_rgb(*INK_C); ctx.show_text(nm)
    rrect(ctx, -10, 1250, W + 20, 46, 6); fill_stroke(ctx, rgb(150, 104, 62), 5)   # Bank
    for lx in (120, 540, 960): ctx.rectangle(lx - 8, 1296, 16, 40); ctx.set_source_rgb(*rgb(90, 60, 40)); ctx.fill()
    for k in range(3):                                          # Lampen
        x = 180 + k * 360; ctx.move_to(x, 0); ctx.line_to(x, 60); ctx.set_source_rgb(.1, .1, .1); ctx.set_line_width(4); ctx.stroke()
        ctx.move_to(x - 50, 100); ctx.line_to(x + 50, 100); ctx.line_to(x + 22, 60); ctx.line_to(x - 22, 60); ctx.close_path(); fill_stroke(ctx, rgb(40, 40, 44), 3)
        g = cairo.RadialGradient(x, 110, 10, x, 110, 380); g.add_color_stop_rgba(0, 1, .95, .75, .22); g.add_color_stop_rgba(1, 1, .95, .75, 0); ctx.set_source(g); ctx.paint()

TABLE = [("12", "WARDENCROSS TOWN", "16"), ("13", "IRONCLAD ROVERS", "15"), ("14", "GRIMHOLD PARK", "13"), ("15", "HALVERTON ATHLETIC", "12"), ("16", "STEELCROSS ATH.", "9")]
def board(im, T, k=1.0, glow=0.0):
    d = ImageDraw.Draw(im); x0, y0, x1, y1 = 110, 300, 970, 800
    d.rounded_rectangle([x0, y0, x1, y1], 18, fill=(246, 244, 236), outline=(60, 60, 66), width=14)
    d.text((540, y0 + 52), "TIER 2 · MATCHDAY 14", font=F(46), fill=(60, 60, 66), anchor="mm")
    for j, (pos, nm, pts) in enumerate(TABLE):
        y = y0 + 125 + j * 78; hal = nm.startswith("HALVERTON")
        if hal:
            a = int(70 + 80 * glow); d.rounded_rectangle([x0 + 30, y - 34, x1 - 30, y + 34], 10, fill=(229, 54, 79))
        col = WHITE if hal else (40, 40, 46)
        d.text((x0 + 70, y), pos, font=F(50), fill=col, anchor="mm"); d.text((x0 + 120, y), nm, font=F(50), fill=col, anchor="lm"); d.text((x1 - 70, y), pts, font=F(50), fill=col, anchor="rm")
    yl = y0 + 125 + 2.5 * 78                               # rote Strichlinie über der Abstiegszone
    for xx in range(x0 + 30, x1 - 30, 40): d.line([(xx, yl), (xx + 22, yl)], fill=(229, 54, 79), width=6)
    d.text((x1 - 40, yl - 22), "DROP ZONE", font=F(30), fill=(229, 54, 79), anchor="rm")

def counter_box(im, x, y, label, val, col, k):
    if k <= 0: return
    d = ImageDraw.Draw(im); w = 420 * min(1, k)
    if w < 60: return
    d.rounded_rectangle([x - w / 2, y - 95, x + w / 2, y + 95], 26, fill=(18, 14, 16), outline=col, width=8)
    if k > .6:
        d.text((x, y - 38), label, font=F(44), fill=WHITE, anchor="mm"); d.text((x, y + 32), val, font=F(96), fill=col, anchor="mm")

def scorecard(im, x, y, txt, col, k):
    if k <= 0: return
    d = ImageDraw.Draw(im); w = 720 * min(1, k)
    if w < 80: return
    d.rounded_rectangle([x - w / 2, y - 80, x + w / 2, y + 80], 20, fill=(18, 14, 16), outline=GOLDC, width=8)
    if k > .6: d.text((x, y), txt, font=F(100), fill=col, anchor="mm")

def card(im, x, y, nm, rating, line, k, pos="GK"):
    if k <= 0: return
    cw, ch = int(330 * min(1.05, k)), int(440 * min(1.05, k))
    if cw < 60: return
    cv = Image.new("RGBA", (cw, ch), (0, 0, 0, 0)); d = ImageDraw.Draw(cv)
    d.rounded_rectangle([4, 4, cw - 4, ch - 4], 26, fill=(168, 48, 74), outline=(255, 224, 138), width=8)
    d.rounded_rectangle([18, 18, cw - 18, ch - 18], 18, outline=(58, 13, 24), width=4)
    sz = cw / 330
    d.text((36 * sz, 40 * sz), str(rating), font=F(int(96 * sz)), fill=(255, 224, 138), anchor="la")
    d.text((40 * sz, 150 * sz), pos, font=F(int(40 * sz)), fill=WHITE, anchor="la")
    d.text((cw / 2, ch - 150 * sz), nm, font=F(int(44 * sz)), fill=WHITE, anchor="mm")
    d.text((cw / 2, ch - 92 * sz), line, font=F(int(36 * sz)), fill=(255, 224, 138), anchor="mm")
    d.text((cw / 2, ch - 46 * sz), "LEGEND", font=F(int(30 * sz)), fill=(255, 224, 138), anchor="mm")
    im.alpha_composite(cv.rotate(-4, expand=True, resample=Image.BICUBIC), (int(x - cw / 2), int(y - ch / 2)))

def tag(d, nm, x, y, k=1.0, sub=None, gold=False):
    if k <= 0: return
    f = F(int(60 * min(1, k))); w = d.textlength(nm, font=f) + 50
    d.rounded_rectangle([x - w / 2, y - 42, x + w / 2, y + 42], 22, fill=(122, 28, 46) if gold else (18, 14, 16), outline=GOLDC, width=6)
    d.text((x, y), nm, font=f, fill=GOLDC if gold else WHITE, anchor="mm")
    if sub: d.text((x, y + 72), sub, font=F(40), fill=GOLDC, anchor="mm", stroke_width=5, stroke_fill=INK)

def bubble(d, x, y, name, msg, k):
    if k <= 0: return
    f1, f2 = F(int(40 * min(1, k))), F(int(72 * min(1, k))); w = max(d.textlength(name, font=f1), d.textlength(msg, font=f2)) + 70
    d.rounded_rectangle([x - w / 2, y - 72, x + w / 2, y + 72], 32, fill=(34, 28, 40), outline=(120, 110, 140), width=6)
    d.polygon([(x - 30, y + 70), (x + 10, y + 70), (x - 40, y + 120)], fill=(34, 28, 40))
    d.text((x, y - 30), name, font=f1, fill=(150, 200, 255), anchor="mm"); d.text((x, y + 26), msg, font=f2, fill=WHITE, anchor="mm")

# ---------------- Szenen
def sc_table(fi, T, loop):
    s, ctx = new_surface(); dressing_room(ctx, T)
    dmode = "angry" if (loop or T < S["rb2"] or S["rb3"] - 0.1 < T < S["rb4"] or T > S["rb5"]) else "talk"
    dale(ctx, 290, 1840, 1.25, dmode, tl.talking("D", T), T)
    ron(ctx, 820, 1840, 1.25, tl.talking("R", T), T)
    im = to_image(s); board(im, T, glow=0.5 + 0.5 * math.sin(T * 5)); d = ImageDraw.Draw(im)
    if loop or T > kw("rb1", "fifteenth") - 0.05:
        stamp(im, 540, 880, "15TH OF 16", 5 if loop else T - kw("rb1", "fifteenth") + 0.05, col=RED, rot=-7, size=118)
    if loop or T > kw("rb1", "relegation") - 0.1:
        k = 1.0 if loop else pop(T, kw("rb1", "relegation") - 0.1, 0.35)
        d.rounded_rectangle([540 - 470 * k, 120, 540 + 470 * k, 260], 28, fill=(122, 28, 46), outline=GOLDC, width=9)
        if k > .6: shadow_text(d, (540, 190), "RELEGATION BATTLE", F(96), WHITE, sw=7)
    if not loop and S["rb2"] - 0.1 < T < S["rb4"] - 0.1:
        n72 = int(72 * ease(clamp((T - kw("rb2", "seventy")) / 0.6)))
        counter_box(im, 300, 960, "SCORED", str(n72), GRN, pop(T, kw("rb2", "seventy") - 0.15))
        if T > kw("rb2", "most") - 0.1: stamp(im, 300, 1120, "MOST", T - kw("rb2", "most") + 0.1, col=GRN, rot=-6, size=70)
        if T > S["rb3"]:
            n110 = int(110 * ease(clamp((T - kw("rb3", "hundred")) / 0.7)))
            counter_box(im, 780, 960, "CONCEDED", str(n110), RED, pop(T, kw("rb3", "hundred") - 0.15))
        if T > kw("rb3", "also") - 0.1: stamp(im, 780, 1120, "ALSO MOST", T - kw("rb3", "also") + 0.1, col=RED, rot=-6, size=70)
    if not loop and S["rb4"] - 0.1 < T:
        scorecard(im, 540, 990, "16 – 0", GOLDC, pop(T, kw("rb4", "sixteen") - 0.15))
        if T > S["rb5"] - 0.05: d.text((540, 1100), "THE GRAND CUP", font=F(52), fill=WHITE, anchor="mm", stroke_width=6, stroke_fill=INK)
        if T > kw("rb5", "doesn't") - 0.1: stamp(im, 540, 1230, "LEAGUE DOESN'T CARE", T - kw("rb5", "doesn't") + 0.1, col=RED, rot=-6, size=78)
    return im

def sc_tay(fi, T, loop):
    s, ctx = new_surface(); dressing_room(ctx, T)
    if T > S["rb9"] - 0.1:                                       # Verteidiger schlafen auf der Bank
        for j, x in enumerate((640, 800, 960)): mini(ctx, x, 1250, 2.2, shirt=MAR, T=T * 0.2, i=j, expr="sad")
    dale(ctx, 230, 1860, 1.15, "point" if T < S["rb7"] or S["rb8"] - 0.1 < T < S["rb9"] else "shrug", tl.talking("D", T), T)
    e = "happy" if T < S["rb8"] else "shock" if T < S["rb9"] else "neutral"
    keeper_mini(ctx, 760, 1840, 4.9, T, tl.talking("T", T), e, "point" if T > S["rb9"] - 0.05 else ("up" if S["rb7"] < T < S["rb8"] else None))
    im = to_image(s); d = ImageDraw.Draw(im)
    tag(d, "TAY LISSA", 760, 1270, pop(T, SC["tay"] + 0.15))
    big_text(d, "EMERGENCY MEETING", 200, 92, WHITE, pop(T, kw("rb6", "emergency") - 0.1))
    if S["rb6"] < T < S["rb8"] - 0.1:
        card(im, 540, 600, "TAY LISSA", 92, "326 SAVES", pop(T, kw("rb6", "three") - 0.15, 0.4))
    if T > kw("rb7", "best") - 0.1 and T < S["rb8"]: stamp(im, 540, 900, "BEST IN THE LEAGUE?", T - kw("rb7", "best") + 0.1, col=GOLDC, rot=-6, size=72)
    if T > S["rb8"] - 0.1:
        scorecard(im, 540, 560, "HAL 8 – 11 SKU", RED, pop(T, kw("rb8", "eleven") - 0.15))
    if T > S["rb9"] - 0.05:
        k = pop(T, S["rb9"] - 0.05); shadow_text(d, (800, 1050), "Z z z", F(int(80 * min(1, k)) + 1), WHITE, sw=6)
        shadow_text(d, (800, 1150), "OUR DEFENDERS", F(int(56 * min(1, k)) + 1), GOLDC, sw=6)
    return im

def sc_ski(fi, T, loop):
    s, ctx = new_surface(); dressing_room(ctx, T)
    dale(ctx, 230, 1860, 1.15, "talk" if T < S["rb12"] else "point" if T < S["rb13"] else "shrug", tl.talking("D", T), T)
    e = "neutral" if T < S["rb11"] else "happy" if T < S["rb13"] else "happy"
    skibidi_mini(ctx, 760, 1840, 4.9, T, tl.talking("S", T), e, "up" if S["rb13"] - 0.05 < T < S["rb13b"] else None)
    im = to_image(s); d = ImageDraw.Draw(im)
    tag(d, "SKIBIDISIGMA123", 760, 1270, pop(T, SC["ski"] + 0.15))
    if T < S["rb11"] - 0.1: card(im, 540, 600, "SKIBIDI", 92, "161 GOALS", pop(T, kw("rb10", "hundred") - 0.15, 0.4), pos="ST")
    if T > S["rb11"] - 0.1 and T < S["rb12"] + 0.4: bubble(d, 700, 640, "SkibidiSigma123", "ST", pop(T, S["rb11"] - 0.1))
    if T > kw("rb12", "twenty") - 0.1 and T < S["rb13b"]: stamp(im, 540, 640, "TONIGHT: 20 GOALS", T - kw("rb12", "twenty") + 0.1, col=GOLDC, rot=-6, size=82)
    if T > S["rb13"] - 0.05 and T < S["rb13b"]: shadow_text(d, (760, 960), "\"ONLY 20?\"", F(int(96 * min(1, pop(T, S["rb13"] - 0.05))) + 1), WHITE, sw=7)
    if T > S["rb13b"] - 0.05: stamp(im, 540, 680, "25.", T - S["rb13b"] + 0.05, col=RED, rot=-8, size=220)
    return im

def night_pitch(ctx, T):
    stadium(ctx, T, 0.45)
    for x in (120, 960):                                         # Flutlicht
        ctx.move_to(x, 380); ctx.line_to(x, 120); ctx.set_source_rgb(.3, .3, .32); ctx.set_line_width(10); ctx.stroke()
        rrect(ctx, x - 70, 80, 140, 60, 8); ctx.set_source_rgb(1, 1, .9); ctx.fill()
        g = cairo.RadialGradient(x, 110, 10, x, 110, 600); g.add_color_stop_rgba(0, 1, 1, .85, .25); g.add_color_stop_rgba(1, 1, 1, .85, 0); ctx.set_source(g); ctx.paint()
    ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(8); ctx.move_to(0, 1080); ctx.line_to(W, 1080); ctx.stroke()   # Seitenlinie

def sc_lino(fi, T, loop):
    s, ctx = new_surface(); night_pitch(ctx, T)
    wave = 1.0 if T > kw("rb14", "lino") - 0.1 else 0.0
    lino_mini(ctx, 700, 1820, 4.9, T, wave)
    dale(ctx, 220, 1900, 1.1, "point" if T < S["rb15"] else "talk", tl.talking("D", T), T)
    ron(ctx, 900, 1950, 0.95, tl.talking("R", T), T)
    im = to_image(s); d = ImageDraw.Draw(im)
    big_text(d, "MEASURE 2", 230, 100, WHITE, pop(T, kw("rb14", "measure") - 0.1))
    if T > kw("rb14", "linesman") - 0.1: big_text(d, "NEW LINESMAN", 350, 80, GOLDC, pop(T, kw("rb14", "linesman") - 0.1))
    tag(d, "P_MOORE420", 700, 1200, pop(T, kw("rb14", "p moore") - 0.1), sub="DEDICATED LINO" if T > kw("rb14", "lino") - 0.1 else None, gold=True)
    if T > S["rb16"] - 0.05:
        k = pop(T, kw("rb16", "promised") - 0.1)
        if k > 0:
            x, y = 330, 900; r = 130 * min(1, k)
            d.ellipse([x - r * 1.5, y - r, x + r * 1.5, y + r], fill=(250, 250, 250), outline=INK, width=6)
            for dx, dy, rr_ in ((-80, 150, 22), (-120, 200, 14)): d.ellipse([x + dx - rr_, y + dy - rr_, x + dx + rr_, y + dy + rr_], fill=(250, 250, 250), outline=INK, width=4)
            if k > .6:
                d.chord([x - 90, y - 70, x + 90, y + 40], 180, 360, fill=(214, 150, 60), outline=INK, width=5)
                d.rectangle([x - 92, y - 18, x + 92, y + 4], fill=(120, 60, 30), outline=INK, width=4)
                d.rectangle([x - 96, y - 26, x + 96, y - 16], fill=(90, 170, 60))
                d.rounded_rectangle([x - 90, y + 4, x + 90, y + 40], 14, fill=(214, 150, 60), outline=INK, width=5)
        if T > kw("rb16", "promised") + 0.2: stamp(im, 540, 620, "PROMISE IS A PROMISE", T - kw("rb16", "promised") - 0.2, col=GOLDC, rot=-6, size=70)
    return im

def burger_van(ctx, x, y, s, T, moving=0.0):
    ctx.save(); ctx.translate(x, y + math.sin(T * 22) * 2 * moving); ctx.scale(s, s)
    rrect(ctx, -300, -340, 600, 300, 30); fill_stroke(ctx, CREAM, 6)
    ctx.rectangle(-300, -150, 600, 36); ctx.set_source_rgb(*MAR); ctx.fill()
    rrect(ctx, -250, -300, 330, 130, 12); fill_stroke(ctx, rgb(60, 40, 36), 5)               # Klappe/Theke
    for k in range(5): ctx.rectangle(-250 + k * 66, -300, 33, 30); ctx.set_source_rgb(*(MAR if k % 2 == 0 else CREAM)); ctx.fill()
    rrect(ctx, 120, -300, 150, 120, 14); fill_stroke(ctx, rgb(170, 210, 235), 5)             # Fahrerfenster
    ctx.rectangle(-300, -342, 600, 4); ctx.set_source_rgb(*INK_C); ctx.fill()
    ctx.save(); ctx.translate(-40, -400); s2 = 1.0                                            # Burger auf dem Dach
    ctx.new_path(); ctx.arc(0, 0, 90, math.pi, 2 * math.pi); ctx.close_path(); fill_stroke(ctx, rgb(214, 150, 60), 5)
    rrect(ctx, -95, 0, 190, 22, 8); fill_stroke(ctx, rgb(120, 60, 30), 4); ctx.rectangle(-100, -6, 200, 9); ctx.set_source_rgb(*rgb(90, 170, 60)); ctx.fill()
    rrect(ctx, -90, 22, 180, 30, 12); fill_stroke(ctx, rgb(214, 150, 60), 5)
    for k in range(5): circle(ctx, -50 + k * 25, -40 - (k % 2) * 14, 4, rgb(250, 240, 210))
    ctx.restore()
    for wx in (-190, 190):
        ctx.save(); ctx.translate(wx, -36); ctx.rotate(T * 8 * moving); circle(ctx, 0, 0, 48, rgb(30, 30, 34), 5); circle(ctx, 0, 0, 20, rgb(180, 180, 186), 3)
        ctx.move_to(-18, 0); ctx.line_to(18, 0); ctx.set_source_rgb(*INK_C); ctx.set_line_width(4); ctx.stroke(); ctx.restore()
    ctx.restore()

def sc_van(fi, T, loop):
    s, ctx = new_surface(); night_pitch(ctx, T)
    ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(8); ctx.new_path(); ctx.arc(540, 1300, 220, 0, 2 * math.pi); ctx.stroke()   # Mittelkreis
    u = ease(clamp((T - VAN_IN[0]) / (VAN_IN[1] - VAN_IN[0])))
    vx = lerp(1500, 600, u)
    if T > VAN_IN[1] - 0.2:                                      # Fans stehen an
        for j in range(6): mini(ctx, 180 + j * 70, 1520 + (j % 2) * 20, 2.3, shirt=[MAR, rgb(40, 90, 170), rgb(30, 30, 34)][j % 3], T=T, i=j, expr="happy")
    burger_van(ctx, vx, 1420, 1.1, T, 1.0 - u if u < 1 else 0.0)
    dale(ctx, 230, 1930, 1.05, "cheer" if T > S["rb18"] else "shrug", tl.talking("D", T), T)
    ron(ctx, 900, 1960, 0.95, tl.talking("R", T), T)
    im = to_image(s); d = ImageDraw.Draw(im)
    if u > 0.25:
        k = clamp((u - .25) / .3); d.rounded_rectangle([600 - 300 * k, 820, 600 + 300 * k, 920], 18, fill=(122, 28, 46), outline=GOLDC, width=6)
        if k > .7: d.text((600, 870), "HALVERTON BURGERS", font=F(58), fill=GOLDC, anchor="mm")
    if T > kw("rb17", "pitch") - 0.1: stamp(im, 540, 470, "ON THE PITCH", T - kw("rb17", "pitch") + 0.1, col=RED, rot=-6, size=100)
    if T > kw("rb18", "defend") - 0.1:
        k = pop(T, kw("rb18", "defend") - 0.1, 0.35)
        d.rounded_rectangle([540 - 470 * k, 180, 540 + 470 * k, 330], 28, fill=(122, 28, 46), outline=GOLDC, width=9)
        if k > .6: shadow_text(d, (540, 255), "DEFEND THE VAN", F(104), WHITE, sw=7)
    if T > end("rb18") + 0.2: shadow_text(d, (540, 650), "TONIGHT · LIVE", F(int(80 * min(1, pop(T, end("rb18") + 0.2))) + 1), GOLDC, sw=7)
    return im

FRS = {k: globals()["sc_" + k] for k in ORDER}; LOOPSC = "table"
SH = [kw("rb1", "fifteenth") - 0.05, kw("rb2", "most") - 0.1, kw("rb3", "also") - 0.1, kw("rb5", "doesn't") - 0.1, kw("rb7", "best") - 0.1,
      kw("rb12", "twenty") - 0.1, S["rb13b"] - 0.05, kw("rb16", "promised") + 0.2, kw("rb17", "pitch") - 0.1]
FOC = {"D": (280, 1450), "R": (840, 1450), "T": (760, 1400), "S": (760, 1400)}
CAPY = 1790
FX = [("whoosh", 0.1, 0.4), ("thump", 0.25, 0.5), ("roll", kw("rb2", "seventy"), 0.3), ("roll", kw("rb3", "hundred"), 0.3), ("groan", kw("rb3", "also"), 0.25),
      ("cheer", kw("rb4", "sixteen"), 0.18), ("sparkle", kw("rb6", "three"), 0.4), ("groan", S["rb8"] + 0.6, 0.2), ("sparkle", kw("rb10", "hundred"), 0.4),
      ("pop", S["rb11"], 0.5), ("ding", S["rb13b"], 0.4), ("fanfare", kw("rb14", "lino"), 0.3), ("pop", kw("rb16", "promised"), 0.5),
      ("roll", VAN_IN[0], 0.4), ("roll", VAN_IN[0] + 0.9, 0.4), ("roll", VAN_IN[0] + 1.8, 0.35), ("ding", VAN_IN[1] - 0.1, 0.5), ("cheer", VAN_IN[1], 0.3),
      ("fanfare", kw("rb18", "defend"), 0.35), ("cheer", end("rb18") + 0.2, 0.25)]
for k in ORDER[1:]: FX.append(("whoosh", SC[k] - 0.12, 0.3))
for t_ in SH: FX.append(("thump", t_, 0.4))
MAXR = ("10500k", "21M")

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
    a = sys.argv[1]
    if a == "info": print(round(tl.END, 2), {k: round(v, 2) for k, v in SC.items()})
    elif a == "stills":
        for t in map(float, sys.argv[2:]): frame(int(t * FPS)).save(f"/home/claude/work/rb_{t:.2f}.jpg", quality=85)
    elif a == "audio":
        print("LUFS", build_audio(tl, FX, "mix_rb.wav", seed=43, song="song_chant.wav", swell=VAN_IN))
    elif a == "part":
        i, n = int(sys.argv[2]), int(sys.argv[3]); print(render(frame, f"rb_part{i}.mp4", tl.N * i // n, tl.N * (i + 1) // n, *MAXR))
