"""Halverton × Hometown FC – Werbefolge „DALE BOUGHT A CLUB?!“ (Ausstrahlung 18.12.2026, 18:00)."""
import sys, os, math, json
sys.path.insert(0, "/home/claude/ha"); os.chdir("/home/claude/ha")
from halv import *
from hf_lines import L_HF
VD = HA + "hf/"; HF = HA + "htfc/"
PRE = {"hf1": 0.3, "hf2": 0.3, "hf3": 0.15, "hf4": 0.2, "hf5": 1.5, "hf6": 0.25, "hf7": 0.15, "hf8": 0.6, "hf9": 1.0, "hf10": 0.3,
       "hf11": 1.0, "hf12": 0.3, "hf13": 0.6, "hf14": 0.4, "hf15": 0.15, "hf16": 0.9, "hf17": 1.0, "hf18": 0.35, "hf19": 0.3}
POST = {"hf19": 1.8}
KEYS = {"PHONE?!", "FOOTBALL", "CLUB.", "WHAT", "MONEY?!", "HOMETOWN", "PLONKER.", "REAL", "SEVENTY-ONE", "FOUR", "HALVERTON?", "BUDGET.", "OWNER.",
        "COACH", "DEALS…", "YES…", "NO.", "CHAIRMAN", "BRILLIANT", "FIFTH", "STADIUM,", "TOWN…", "COUNTRY", "DEFENCE", "GENERATIONS.", "OLDER,", "GROWS…",
        "HEIR", "TEN", "YEARS", "YOUR", "SECOND", "OWNER'S", "KIAAN,", "MASON,", "FREE", "IPHONE", "ANDROID.", "AFFORD"}
tl = Timeline(L_HF, PRE, POST, KEYS, voice_dir=VD, tail=0.5)
S = tl.ST; D_ = tl.D
def kw(n, w): return tl.wt(n, w)
SC = {"room": 0.0, "logo": kw("hf4", "hometown") - 0.15, "town": S["hf5"] - 0.35, "deals": S["hf8"] - 0.35, "door": S["hf10"] - 0.45,
      "grow": S["hf11"] - 0.45, "family": S["hf13"] - 0.4, "aged": S["hf14"] - 0.3, "field": S["hf16"] - 0.45, "end": S["hf17"] - 0.55}
ORDER = ["room", "logo", "town", "deals", "door", "grow", "family", "aged", "field", "end"]

# ---------- Material (Partner)
_cache = {}
def img(name, w=600):
    k = (name, w)
    if k not in _cache:
        im = Image.open(HF + name).convert("RGBA"); _cache[k] = im.resize((w, int(im.height * w / im.width)), Image.LANCZOS)
    return _cache[k]
def vframe(v, t):
    n = len(os.listdir(HF + f"fr/{v}")); i = int(clamp(t * 30, 0, n - 1)) + 1
    k = (v, i)
    if k not in _cache:
        if len(_cache) > 200: [_cache.pop(x) for x in list(_cache) if isinstance(x[1], int)][:0]
        _cache[k] = Image.open(HF + f"fr/{v}/{i:04d}.jpg").convert("RGBA")
    return _cache[k]
LOGO = Image.open(HF + "00-logo.png").convert("RGBA")
def logo(im, cx, cy, w, a=1.0):
    l = LOGO.resize((int(w), int(LOGO.height * w / LOGO.width)), Image.LANCZOS)
    if a < 1: l.putalpha(l.split()[3].point(lambda p: int(p * a)))
    im.alpha_composite(l, (int(cx - l.width / 2), int(cy - l.height / 2)))

# ---------- Handy mit Spielinhalt
def phone(im, content, cx, cy, s=1.0, tilt=0.0, tap=None, glare_t=0.0):
    sw, sh = int(600 * s), int(1334 * s); pad = int(26 * s)
    body = Image.new("RGBA", (sw + 2 * pad, sh + 2 * pad), (0, 0, 0, 0)); bd = ImageDraw.Draw(body)
    bd.rounded_rectangle([0, 0, body.width - 1, body.height - 1], int(70 * s), fill=(22, 22, 26), outline=(70, 70, 78), width=max(2, int(5 * s)))
    c = content.resize((sw, sh), Image.BILINEAR) if content.size != (sw, sh) else content
    m = Image.new("L", (sw, sh), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, sw - 1, sh - 1], int(48 * s), fill=255)
    body.paste(c, (pad, pad), m)
    bd.rounded_rectangle([body.width / 2 - 70 * s, pad + 10 * s, body.width / 2 + 70 * s, pad + 40 * s], int(15 * s), fill=(10, 10, 12))
    if tap:                                   # Daumen tippt (x,y in Bildschirmanteilen, k 0..1)
        tx, ty, k = tap; px, py = pad + tx * sw, pad + ty * sh
        if k < 1:
            r = 40 * s + 60 * s * k; bd.ellipse([px - r, py - r, px + r, py + r], outline=(255, 255, 255, int(200 * (1 - k))), width=max(2, int(6 * s)))
        rr = 46 * s; bd.ellipse([px - rr, py - rr * 1.2, px + rr, py + rr * 1.2], fill=(236, 188, 150, 235), outline=(60, 40, 30), width=max(2, int(4 * s)))
    gl = Image.new("RGBA", body.size, (0, 0, 0, 0)); gd = ImageDraw.Draw(gl); x0 = int((glare_t * 300) % (body.width * 2.5)) - body.width
    gd.polygon([(x0, 0), (x0 + 120 * s, 0), (x0 + 120 * s - body.height * .35, body.height), (x0 - body.height * .35, body.height)], fill=(255, 255, 255, 28))
    body.alpha_composite(gl)
    if abs(tilt) > 0.001: body = body.rotate(tilt, resample=Image.BICUBIC, expand=True)
    sh_ = Image.new("RGBA", body.size, (0, 0, 0, 0)); sh_.putalpha(body.split()[3].point(lambda p: int(p * .45)))
    im.alpha_composite(sh_, (int(cx - body.width / 2 + 18), int(cy - body.height / 2 + 26)))
    im.alpha_composite(body, (int(cx - body.width / 2), int(cy - body.height / 2)))

# ---------- Kulissen
def dressing(ctx, T, dark=0.0):
    ctx.set_source_rgb(*rgb(54, 40, 46)); ctx.paint()
    for k in range(8):                                   # Spinde
        x = 10 + k * 134; rrect(ctx, x, 260, 120, 900, 8); fill_stroke(ctx, rgb(122, 28, 46) if k % 2 else rgb(104, 24, 40), 5)
        for v in range(3): rrect(ctx, x + 40, 300 + v * 22, 40, 8, 3); ctx.set_source_rgba(0, 0, 0, .35); ctx.fill()
        circle(ctx, x + 98, 700, 7, rgb(220, 200, 150), 2)
    rrect(ctx, 300, 120, 480, 230, 14); fill_stroke(ctx, rgb(18, 16, 20), 7)        # TV-Anzeigetafel
    ctx.rectangle(0, 1160, W, H); ctx.set_source_rgb(*rgb(90, 74, 62)); ctx.fill()
    for k in range(9): ctx.rectangle(0, 1190 + k * 80, W, 5); ctx.set_source_rgba(0, 0, 0, .18); ctx.fill()
    rrect(ctx, 40, 1240, 1000, 60, 10); fill_stroke(ctx, rgb(150, 104, 62), 5)       # Bank
    for x in (90, 990): rrect(ctx, x - 14, 1300, 28, 110, 4); fill_stroke(ctx, rgb(120, 84, 50), 4)
    if dark: ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0, 0, 0, dark); ctx.fill()
def scoreboard(d, T):
    d.text((540, 190), "HALF TIME", font=F(46), fill=(242, 193, 78), anchor="mm")
    blink = (T % 1.0) < 0.75
    d.text((540, 280), "HAL 0 – 3 THR", font=F(92), fill=(255, 90, 90) if blink else (200, 60, 60), anchor="mm")
SQUAD = [("KIAAN", rgb(20, 20, 24), 9), ("MASON", rgb(230, 170, 40), 1), ("OMAR", rgb(30, 30, 34), 10), ("JAMES", rgb(200, 120, 40), 2), ("TAY", MAR, 4)]
def squad(ctx, T, mood="sad", stand=0.0):
    for j, (nm, sh, num) in enumerate(SQUAD):
        x = 520 + j * 120; y = lerp(1300, 1420, stand) + (j % 2) * 10
        mini(ctx, x, y, 2.9, shirt=sh, num=num, T=T, i=j, expr=mood if mood != "cheer" else "happy", arms="up" if mood == "cheer" else None, run=0.6 if mood == "cheer" else 0)
def held_phone(ctx, x, y, s, lit=True):
    ctx.save(); ctx.translate(x, y); ctx.rotate(-0.15); rrect(ctx, -34 * s, -60 * s, 68 * s, 120 * s, 12 * s); fill_stroke(ctx, rgb(22, 22, 26), 4)
    rrect(ctx, -28 * s, -52 * s, 56 * s, 104 * s, 8 * s); ctx.set_source_rgb(*((0.2, 0.55, 0.3) if lit else (0.1, 0.1, 0.12))); ctx.fill(); ctx.restore()
def ad_chip(d):
    d.rounded_rectangle([70, 100, 430, 160], 16, fill=(0, 0, 0, 150)); d.text((90, 130), "AD · HOMETOWN FC", font=F(40), fill=WHITE, anchor="lm")

def corner_cast(ctx, T, ron_mode=None, dale_mode="talk"):
    dale(ctx, 170, 2060, 0.82, dale_mode, tl.talking("D", T), T)
    ron(ctx, 930, 2090, 0.85, tl.talking("R", T), T)

# ---------- Szenen
def sc_room(fi, T, loop):
    s, ctx = new_surface(); dressing(ctx, T); squad(ctx, T, "sad")
    dale(ctx, 300, 1830, 1.3, "phone", tl.talking("D", T), T)
    glow = 0.5 + 0.5 * math.sin(T * 6)
    g_ = cairo.RadialGradient(300, 1830 - 1.3 * 268, 10, 300, 1830 - 1.3 * 330, 280); g_.add_color_stop_rgba(0, .55, 1, .6, .22 + .06 * glow); g_.add_color_stop_rgba(1, .55, 1, .6, 0)
    ctx.rectangle(0, 1100, 680, 800); ctx.set_source(g_); ctx.fill()
    ron(ctx, 830, 1900, 1.05, tl.talking("R", T), T)
    im = to_image(s); d = ImageDraw.Draw(im); scoreboard(d, T); ad_chip(d)
    if loop or T > kw("hf1", "phone") - 0.15: stamp(im, 560, 620, "ON HIS PHONE?!", 5 if loop else T - kw("hf1", "phone") + 0.15, col=RED, rot=-7, size=110)
    if T > kw("hf2", "bought") - 0.1: big_text(d, "\"I BOUGHT A CLUB\"", 860, 96, GOLDC, pop(T, kw("hf2", "bought") - 0.1))
    if T > kw("hf3", "money") - 0.1: stamp(im, 760, 1060, "WITH WHAT MONEY?!", T - kw("hf3", "money") + 0.1, col=RED, rot=6, size=80)
    return im
def sc_logo(fi, T, loop):
    v = T - SC["logo"]; s, ctx = new_surface(); dressing(ctx, T, 0.55 * min(1, v / 0.4))
    im = to_image(s); rays(im, 540, 820, T, (240, 200, 80, 40)); d = ImageDraw.Draw(im)
    k = ease(clamp(v / 0.6)); scr = Image.new("RGBA", (600, 1334), (24, 70, 40, 255)); sd = ImageDraw.Draw(scr)
    l = LOGO.resize((520, int(LOGO.height * 520 / LOGO.width)), Image.LANCZOS); scr.alpha_composite(l, (40, 330))
    phone(im, scr, lerp(300, 540, k), lerp(1480, 860, k), lerp(0.13, 1.05, k), tilt=lerp(-8, 0, k), glare_t=T)
    if v > 0.6: stamp(im, 540, 1560, "YOU PLONKER", T - SC["logo"] - 0.6, col=GOLDC, rot=-6, size=110) if T > kw("hf4", "plonker") - 0.1 else None
    s2, c2 = new_surface(); corner_cast(c2, T); im.alpha_composite(to_image(s2)); ad_chip(ImageDraw.Draw(im))
    return im
def sc_town(fi, T, loop):
    v = T - SC["town"]; s, ctx = new_surface(); dressing(ctx, T, 0.6); im = to_image(s); d = ImageDraw.Draw(im)
    t_b = S["hf6"] - 0.2
    if T < t_b: c = vframe("01a", v * 3.2); tap = None
    else: c = vframe("01b", 4.0 + (T - t_b) * 3.0); tap = None
    phone(im, c, 540, 860, 1.0 + 0.03 * math.sin(T * 2), tilt=math.sin(T * 1.5) * 1.5, glare_t=T)
    d = ImageDraw.Draw(im)
    if T > kw("hf5", "seventy") - 0.1 and T < t_b: big_text(d, "71 COUNTRIES · 4 CONTINENTS", 120, 70, GOLDC, pop(T, kw("hf5", "seventy") - 0.1))
    if T > S["hf6"] - 0.05 and T < S["hf7"]: stamp(im, 540, 1180, "HALVERTON?", T - S["hf6"] + 0.05, col=RED, rot=-6, size=110)
    if T > kw("hf7", "budget") - 0.15: stamp(im, 540, 1180, "WITH A BUDGET", T - kw("hf7", "budget") + 0.15, col=GRN, rot=-6, size=100)
    s2, c2 = new_surface(); corner_cast(c2, T, dale_mode="point"); im.alpha_composite(to_image(s2)); ad_chip(ImageDraw.Draw(im))
    return im
TAPS = None
def sc_deals(fi, T, loop):
    s, ctx = new_surface(); dressing(ctx, T, 0.6); im = to_image(s)
    tp = [kw("hf8", "deals") + 0.15, kw("hf8", "yes") - 0.35, kw("hf8", "no.") - 0.05]
    labs = [("NO", RED, (0.22, 0.975)), ("NO", RED, (0.22, 0.975)), ("YES!", GRN, (0.72, 0.975))]
    j = sum(1 for t_ in tp if T >= t_) - 1
    if j < 2: c = vframe("02", 0.2 + max(0, T - SC["deals"]) * 0.12)
    else: c = vframe("02", 3.0 + (T - tp[2]) * 1.0)
    tap = None
    if j >= 0:
        k = clamp((T - tp[j]) / 0.35); tap = (labs[j][2][0], labs[j][2][1], k) if T - tp[j] < 0.7 else None
    swap = j in (0, 1) and 0.35 < T - tp[j] < 0.55
    phone(im, c, 540, 860, 1.0, tilt=(-6 if swap else 0) + math.sin(T * 1.5) * 1.2, tap=tap, glare_t=T)
    d = ImageDraw.Draw(im)
    if T > kw("hf8", "owner") - 0.1 and T < tp[0]: big_text(d, "I'M THE OWNER", 110, 96, GOLDC, pop(T, kw("hf8", "owner") - 0.1))
    for i_, t_ in enumerate(tp):
        if T >= t_ and (i_ == 2 or T < tp[i_ + 1]): stamp(im, 540, 700, labs[i_][0], T - t_, col=labs[i_][1], rot=-8 + i_ * 6, size=200)
    if T > S["hf9"] - 0.05: big_text(d, "\"THAT'S OUR CHAIRMAN\"", 1500, 80, WHITE, pop(T, S["hf9"] - 0.05))
    s2, c2 = new_surface(); corner_cast(c2, T, dale_mode="cheer" if T > tp[2] else "talk"); im.alpha_composite(to_image(s2)); ad_chip(ImageDraw.Draw(im))
    return im
def chairman(ctx, x, y, s, T):
    mini(ctx, x, y, s, shirt=rgb(30, 34, 60), skin=SKS[0], T=T, i=2, hair=rgb(200, 200, 205), talk=tl.talking("H", T), expr="happy")
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-6, -52); ctx.line_to(6, -52); ctx.line_to(0, -40); ctx.close_path(); fill_stroke(ctx, rgb(242, 193, 78), 1.5)      # Krawatte
    rrect(ctx, -16, -128, 32, 34, 3); fill_stroke(ctx, rgb(20, 20, 24), 2); rrect(ctx, -26, -96, 52, 6, 2); fill_stroke(ctx, rgb(20, 20, 24), 2)  # Zylinder
    ctx.restore()
def sc_door(fi, T, loop):
    v = T - SC["door"]; s, ctx = new_surface(); dressing(ctx, T); squad(ctx, T, "shock")
    slam = S["hf10"] + D_["hf10"] + 0.1; op = ease(clamp(v / 0.3)) * (1 - ease(clamp((T - slam) / 0.15)))
    rrect(ctx, 60, 330, 380, 880, 6); ctx.set_source_rgb(*rgb(250, 226, 170)); ctx.fill()                         # Türöffnung
    chairman(ctx, 250, 1200, 5.2, T)
    ctx.save(); ctx.translate(60, 330); ctx.scale(1 - 0.8 * op, 1); rrect(ctx, 0, 0, 380, 880, 6); fill_stroke(ctx, rgb(120, 70, 44), 6); ctx.restore()
    rrect(ctx, 40, 310, 420, 30, 4); fill_stroke(ctx, rgb(90, 56, 36), 5)
    dale(ctx, 640, 2000, 0.95, "shrug", False, T); ron(ctx, 930, 2050, 0.9, False, T)
    im = to_image(s); d = ImageDraw.Draw(im); scoreboard(d, T); ad_chip(d)
    d.rounded_rectangle([90, 260, 410, 320], 12, fill=(18, 14, 16), outline=GOLDC, width=4); d.text((250, 290), "CHAIRMAN", font=F(44), fill=GOLDC, anchor="mm")
    if T > kw("hf10", "brilliant") - 0.1 and T < slam: big_text(d, "BRILLIANT", 1420, 130, GOLDC, pop(T, kw("hf10", "brilliant") - 0.1))
    if T > slam: stamp(im, 300, 760, "SLAM!", T - slam, col=RED, rot=-10, size=150)
    return im
GROW = [("04-fac-1.png", "04-fac-30.png", "STADIUM: 5K TO 100K"), ("03-project-before.png", "03-project-building.png", "BUILD THE TOWN"), ("03-town-1.png", "03-town-30.png", "11K TO 178K PEOPLE")]
def wipe(a, b, k):
    out = a.copy()
    if k > 0:
        hcut = int(a.height * ease(clamp(k))); out.paste(b.crop((0, 0, a.width, hcut)), (0, 0))
        if 0 < hcut < a.height: ImageDraw.Draw(out).rectangle([0, hcut - 6, a.width, hcut + 6], fill=(242, 193, 78))
    return out
def sc_grow(fi, T, loop):
    v = T - SC["grow"]; total = (S["hf12"] - SC["grow"]); seg = total / 3; i = min(2, int(v / seg)); u = (v - i * seg) / seg
    s, ctx = new_surface(); dressing(ctx, T, 0.6); im = to_image(s)
    a, b, lab = GROW[i]; c = wipe(img(a), img(b), (u - 0.3) / 0.45)
    phone(im, c, 540, 860, 1.0 + 0.04 * u, tilt=math.sin(T * 1.3) * 1.5, glare_t=T)
    d = ImageDraw.Draw(im)
    yr = "YEAR 1" if u < 0.5 else "YEAR 30"; d.rounded_rectangle([340, 60, 740, 150], 24, fill=(18, 14, 16), outline=GOLDC, width=6); d.text((540, 105), yr, font=F(70), fill=GOLDC, anchor="mm")
    if u > 0.55: stamp(im, 540, 1500, lab, (u - 0.55) * seg, col=GOLDC, rot=-6, size=84)
    if T > S["hf12"] - 0.05: stamp(im, 540, 700, "BUILD A DEFENCE?", T - S["hf12"] + 0.05, col=RED, rot=6, size=90)
    s2, c2 = new_surface(); corner_cast(c2, T); im.alpha_composite(to_image(s2)); ad_chip(ImageDraw.Draw(im))
    return im
FAM = [("05-p17.png", "05-p33.png", "AGE 17 TO 33"), ("06-s1.png", "06-s24.png", "LEO: 1 TO 24"), ("07-heir.png", None, "THE HEIR TAKES OVER")]
def sc_family(fi, T, loop):
    v = T - SC["family"]; total = S["hf14"] - SC["family"]; seg = total / 3; i = min(2, int(v / seg)); u = (v - i * seg) / seg
    s, ctx = new_surface(); dressing(ctx, T, 0.6); im = to_image(s)
    a, b, lab = FAM[i]; c = wipe(img(a), img(b), (u - 0.3) / 0.45) if b else img(a)
    phone(im, c, 540, 860, 1.0 + 0.04 * u, tilt=math.sin(T * 1.2) * 1.5, glare_t=T)
    if u > 0.5: stamp(im, 540, 1500, lab, (u - 0.5) * seg, col=GOLDC, rot=-6, size=86)
    s2, c2 = new_surface(); corner_cast(c2, T); im.alpha_composite(to_image(s2)); ad_chip(ImageDraw.Draw(im))
    return im
def sc_aged(fi, T, loop):
    s, ctx = new_surface(); dressing(ctx, T); squad(ctx, T, "neutral")
    dale(ctx, 300, 2000, 1.15, "angry" if T > S["hf15"] else "shrug", tl.talking("D", T), T); ron(ctx, 840, 2010, 1.05, tl.talking("R", T), T)
    im = to_image(s); d = ImageDraw.Draw(im); scoreboard(d, T); ad_chip(d)
    if T > kw("hf14", "ten") - 0.1: stamp(im, 420, 700, "+10 YEARS", T - kw("hf14", "ten") + 0.1, col=WHITE, rot=-8, size=130)
    if T > kw("hf15", "your") - 0.1: stamp(im, 620, 960, "YOUR DEFENDING", T - kw("hf15", "your") + 0.1, col=RED, rot=6, size=96)
    return im
def sc_field(fi, T, loop):
    v = T - SC["field"]; s, ctx = new_surface(); dressing(ctx, T)
    st = ease(clamp((kw("hf16", "second") - T) * -1 / 0.5)); squad(ctx, T, "cheer" if T > kw("hf16", "second") else "neutral", stand=st)
    dale(ctx, 270, 1960, 1.1, "point", tl.talking("D", T), T)
    im = to_image(s); d = ImageDraw.Draw(im); scoreboard(d, T); ad_chip(d)
    if T > kw("hf16", "second") - 0.1: big_text(d, "SECOND HALF!", 520, 130, GOLDC, pop(T, kw("hf16", "second") - 0.1))
    for nm, x, w_ in (("KIAAN · UP FRONT", 520, "kiaan"), ("MASON · IN GOAL", 640, "mason")):
        if T > kw("hf16", w_) - 0.1:
            k = pop(T, kw("hf16", w_) - 0.1); d.rounded_rectangle([x - 260 * min(1, k), 1000 if w_ == "kiaan" else 1100, x + 260 * min(1, k), 1080 if w_ == "kiaan" else 1180], 18, fill=(122, 28, 46), outline=GOLDC, width=6)
            if k > .6: d.text((x, 1040 if w_ == "kiaan" else 1140), nm, font=F(58), fill=WHITE, anchor="mm")
    return im
def sc_end(fi, T, loop):
    v = T - SC["end"]; s, ctx = new_surface()
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, .07, .26, .14); g.add_color_stop_rgb(1, .03, .12, .07); ctx.set_source(g); ctx.paint()
    confetti(ctx, T, 40, 31); dale(ctx, 200, 2060, 0.9, "cheer" if T < S["hf18"] else "angry", tl.talking("D", T), T); ron(ctx, 900, 2080, 0.9, tl.talking("R", T), T)
    im = to_image(s); rays(im, 540, 640, T, (242, 214, 120, 34)); d = ImageDraw.Draw(im)
    k = ease(clamp(v / 0.5)); logo(im, 540, 640, lerp(300, 700, k) + 10 * math.sin(T * 3))
    if v > 0.4:
        d.rounded_rectangle([90, 1100, 990, 1230], 30, fill=(242, 193, 78), outline=INK, width=8); d.text((540, 1165), "FREE ON IPHONE & ANDROID", font=F(70), fill=INK, anchor="mm")
        d.text((540, 1290), "LINK IN BIO", font=F(64), fill=WHITE, anchor="mm", stroke_width=6, stroke_fill=INK)
    if T > S["hf18"] - 0.05: big_text(d, "\"CAN I BE YOUR HEIR?\"", 150, 80, WHITE, pop(T, S["hf18"] - 0.05))
    if T > S["hf19"] - 0.05: stamp(im, 540, 1440, "NO.", T - S["hf19"] + 0.05, col=RED, rot=-8, size=170)
    if T > S["hf19"] + 0.6:
        kk = pop(T, S["hf19"] + 0.6, 0.35); d.rounded_rectangle([540 - 470 * min(1, kk), 1560, 540 + 470 * min(1, kk), 1660], 24, fill=(122, 28, 46), outline=GOLDC, width=6)
        if kk > .6: d.text((540, 1610), "LIVE TONIGHT 7PM CET · COME PLAY FOR HALVERTON", font=F(40), fill=WHITE, anchor="mm")
    ad_chip(d)
    return im

FRS = {k: globals()["sc_" + k] for k in ORDER}; LOOPSC = "room"
SH = [kw("hf1", "phone") - 0.15, kw("hf3", "money") - 0.1, kw("hf4", "plonker") - 0.1, kw("hf7", "budget") - 0.15, kw("hf8", "deals") + 0.15, kw("hf8", "yes") - 0.35,
      kw("hf8", "no.") - 0.05, S["hf10"] + D_["hf10"] + 0.1, S["hf12"] - 0.05, kw("hf14", "ten") - 0.1, kw("hf15", "your") - 0.1, S["hf19"] - 0.05]
FOC = {"D": (300, 1450), "R": (860, 1450), "H": (250, 1000)}
CAPY = 1790
FX = [("thump", 0.2, 0.4), ("groan", 0.5, 0.15), ("whoosh", SC["logo"], 0.4), ("sparkle", SC["logo"] + 0.3, 0.45), ("fanfare", SC["logo"] + 0.35, 0.3),
      ("pop", kw("hf8", "deals") + 0.15, 0.6), ("pop", kw("hf8", "yes") - 0.35, 0.6), ("pop", kw("hf8", "no.") - 0.05, 0.6), ("ding", kw("hf8", "no.") - 0.05, 0.4),
      ("thump", S["hf10"] + D_["hf10"] + 0.1, 0.9), ("roll", SC["grow"] + 0.3, 0.3), ("roll", SC["family"] + 0.3, 0.3), ("ding", kw("hf16", "second") - 0.2, 0.5),
      ("cheer", kw("hf16", "second"), 0.3), ("fanfare", SC["end"] + 0.2, 0.35), ("cheer", SC["end"] + 0.3, 0.25), ("groan", S["hf19"] + 0.2, 0.2)]
for k in ORDER[1:]: FX.append(("whoosh", SC[k] - 0.12, 0.3))
for t_ in SH: FX.append(("thump", t_, 0.4))

def camera2(im, T, fi):
    z = 1.04 + 0.025 * math.sin(T * 1.1); cx, cy, sh = 540 + math.sin(T * 1.3) * 9, 960 + math.cos(T * 1.1) * 7, 0.0
    for t_ in KT:
        v = T - t_
        if 0 < v < 0.45: k = math.sin(clamp(v / 0.1) * math.pi / 2) * (1 - clamp((v - 0.1) / 0.35)); z += 0.09 * k
    for t_ in SH:
        if 0 < T - t_ < 0.4: sh += 9 * math.sin(T * 60) * (1 - (T - t_) / 0.4); z += 0.08 * (1 - (T - t_) / 0.4)
    for j, k in enumerate(ORDER[1:]):
        v = T - SC[k]
        if 0 <= v < 0.4: e = 1 - ease(v / 0.4); z += 0.35 * e; cx += (1 if j % 2 else -1) * 110 * e
    sc = scene_at(T)
    if sc in ("room", "door", "aged", "field"):
        for c_, (fx, fy) in FOC.items():
            if tl.talking(c_, T): z += 0.06; cx = lerp(cx, fx, 0.18); cy = lerp(cy, fy, 0.14)
    im = apply_cam(im, z, cx, cy, sh)
    for t_ in SH:
        if 0 < T - t_ < 0.12: im = Image.blend(im.convert("RGB"), Image.new("RGB", (W, H), (255, 255, 255)), 0.3 * (1 - (T - t_) / 0.12)).convert("RGBA")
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
    im = camera(im, T, tl, SC, ORDER, SH, FOC, fi) if not loop else apply_cam(im, 1.04, 540, 960)
    if not loop: tl.captions(ImageDraw.Draw(im), T, CAPY)
    return finish(im, fi)
if __name__ == "__main__":
    a = sys.argv[1]
    if a == "info": print(round(tl.END, 2), {k: round(v, 2) for k, v in SC.items()})
    elif a == "stills":
        for t in map(float, sys.argv[2:]): frame(int(t * FPS)).save(f"/home/claude/work/hf_{t:.2f}.jpg", quality=85)
    elif a == "audio": print("LUFS", build_audio(tl, FX, "mix_hf.wav", seed=77))
    elif a == "part":
        i, n = int(sys.argv[2]), int(sys.argv[3]); print(render(frame, f"hf_part{i}.mp4", tl.N * i // n, tl.N * (i + 1) // n, "10500k", "21M"))
