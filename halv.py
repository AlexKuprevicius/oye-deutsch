"""Halverton-Werkstatt v2 (Neuaufbau 09.12.2026): Figuren, Stadion, Kamera, Untertitel, Ton, Render.
Nachgebaut nach Standbildern aus den bisherigen Videos (Dale, Ron, Mini-Spieler, Stadion, Anton-Schrift)."""
import math, os, subprocess, json
import numpy as np, cairo, soundfile as sf
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
HA = "/home/claude/ha/"
FONT = HA + "fonts/Anton.ttf"
_FC = {}
def F(sz):
    sz = max(1, int(sz))
    if sz not in _FC: _FC[sz] = ImageFont.truetype(FONT, sz)
    return _FC[sz]
def rgb(r, g, b): return (r / 255, g / 255, b / 255)
GOLDC = (242, 193, 78); WHITE = (255, 255, 255); RED = (229, 54, 79); GRN = (70, 200, 110); INK = (17, 12, 14)
MAR = rgb(128, 26, 44); MAR_D = rgb(96, 18, 32); CREAM = rgb(232, 218, 190); SKIN = rgb(226, 182, 150); SKIN_D = rgb(205, 158, 128)
INK_C = rgb(20, 14, 16); HAIR_G = rgb(168, 168, 172)
SKS = [rgb(226, 182, 150), rgb(198, 146, 108), rgb(140, 96, 66)]
HAIRS = [rgb(60, 40, 30), rgb(25, 20, 18), rgb(150, 100, 50), rgb(200, 170, 90)]

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def lerp(a, b, t): return a + (b - a) * t
def ease(t): t = clamp(t); return t * t * (3 - 2 * t)
def out_back(t, s=1.7):
    t = clamp(t) - 1; return 1 + t * t * ((s + 1) * t + s)
def pop(T, t0, dur=0.3): return out_back((T - t0) / dur) if T > t0 else 0.0

# ---------------- Cairo-Grundformen
def rrect(ctx, x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    ctx.new_sub_path(); ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0); ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi); ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); ctx.close_path()
def fill_stroke(ctx, col, lw, ink=INK_C):
    ctx.set_source_rgb(*col); ctx.fill_preserve(); ctx.set_source_rgb(*ink); ctx.set_line_width(lw); ctx.stroke()
def circle(ctx, x, y, r, col, lw=0):
    ctx.new_path(); ctx.arc(x, y, r, 0, 2 * math.pi)
    if lw: fill_stroke(ctx, col, lw)
    else: ctx.set_source_rgb(*col); ctx.fill()
def limb(ctx, x0, y0, x1, y1, w, col, lw, stripe=None):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(x0, y0); ctx.line_to(x1, y1); ctx.set_source_rgb(*INK_C); ctx.set_line_width(w + 2 * lw); ctx.stroke()
    ctx.move_to(x0, y0); ctx.line_to(x1, y1); ctx.set_source_rgb(*col); ctx.set_line_width(w); ctx.stroke()
    if stripe:
        ctx.move_to(lerp(x0, x1, .12), lerp(y0, y1, .12)); ctx.line_to(lerp(x0, x1, .88), lerp(y0, y1, .88))
        ctx.set_source_rgb(*stripe); ctx.set_line_width(max(1.5, w * .12)); ctx.stroke()

# ---------------- Coach Dale
def dale(ctx, x, feet, s=1.0, mode="talk", talk=False, T=0.0, look=0.0):
    """x = Mitte, feet = Fußlinie. s=1 → ca. 400 px hoch. mode: talk/cheer/point/shrug/angry"""
    ctx.save(); ctx.translate(x, feet); ctx.scale(s, s)
    bob = math.sin(T * 2.2) * 2.5; lw = 4.5
    # Beine
    for lx in (-26, 26):
        rrect(ctx, lx - 19, -172, 38, 172, 6); fill_stroke(ctx, MAR, lw)
        ctx.move_to(lx + (9 if lx > 0 else -9), -146); ctx.line_to(lx + (9 if lx > 0 else -9), -4); ctx.set_source_rgb(*CREAM); ctx.set_line_width(3); ctx.stroke()
    ctx.translate(0, bob)
    # Bund + Jacke
    rrect(ctx, -76, -186, 152, 20, 3); fill_stroke(ctx, CREAM, lw)
    rrect(ctx, -76, -330, 152, 148, 16); fill_stroke(ctx, MAR, lw)
    ctx.move_to(0, -322); ctx.line_to(0, -188); ctx.set_source_rgb(*CREAM); ctx.set_line_width(3); ctx.stroke()
    # Arme je Pose
    ph = T * 3.0
    if mode == "cheer":
        w = math.sin(ph * 2) * 8; arms = [(-70, -310, -100, -420 + w), (70, -310, 100, -420 - w)]
    elif mode == "point":
        arms = [(-70, -310, -120, -235), (70, -310, 190, -360 + math.sin(ph) * 4)]
    elif mode == "shrug":
        arms = [(-70, -310, -150, -300 + math.sin(ph) * 3), (70, -310, 150, -300 - math.sin(ph) * 3)]
    elif mode == "angry":
        sh = math.sin(ph * 5) * 6; arms = [(-70, -310, -95, -390 + sh), (70, -310, 95, -390 - sh)]
    elif mode == "phone":
        arms = [(-70, -310, -40, -258), (70, -310, 40, -262)]
    else:
        g = math.sin(ph) * 10 if talk else 0; arms = [(-70, -310, -145, -290 + g), (70, -310, 145, -290 - g)]
    for (x0, y0, x1, y1) in arms:
        limb(ctx, x0, y0, x1, y1, 34, MAR, lw, CREAM)
        if mode != "phone": circle(ctx, x1, y1, 17, SKIN, 3.5)
    if mode == "phone":                                     # Handy in beiden Händen, Bildschirm zu ihm
        ctx.save(); ctx.translate(0, -268); ctx.rotate(-0.06 + math.sin(T * 1.7) * 0.03)
        rrect(ctx, -44, -76, 88, 132, 14); fill_stroke(ctx, rgb(24, 24, 28), 4)
        rrect(ctx, -36, -68, 72, 116, 9); ctx.set_source_rgb(*rgb(60, 70, 80)); ctx.fill()
        ctx.restore()
        for hx, hy in ((-40, -258), (40, -262)): circle(ctx, hx, hy, 17, SKIN, 3.5)
    # Badge + Pfeife
    circle(ctx, -40, -268, 15, CREAM, 2.5)
    ctx.set_source_rgb(*MAR); ctx.select_font_face("Sans", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(13)
    e = ctx.text_extents("HA"); ctx.move_to(-40 - e.width / 2 - e.x_bearing, -268 + e.height / 2); ctx.show_text("HA")
    ctx.move_to(-22, -330); ctx.line_to(12, -228); ctx.move_to(22, -330); ctx.line_to(12, -228); ctx.set_source_rgb(*INK_C); ctx.set_line_width(1.6); ctx.stroke()
    circle(ctx, 12, -218, 13, rgb(220, 220, 226), 2.5); ctx.move_to(12, -224); ctx.line_to(12, -214); ctx.set_source_rgb(*MAR); ctx.set_line_width(2); ctx.stroke()
    # Haare hinten
    ctx.save(); ctx.translate(look * 6, 0)
    rrect(ctx, -88, -480, 176, 95, 40); ctx.set_source_rgb(*HAIR_G); ctx.fill()
    for d_ in (-1, 1):
        ctx.new_path(); ctx.move_to(d_ * 70, -430); ctx.curve_to(d_ * 92, -390, d_ * 96, -350, d_ * 82, -330); ctx.line_to(d_ * 60, -335); ctx.close_path(); ctx.set_source_rgb(*HAIR_G); ctx.fill()
    # Kragen
    rrect(ctx, -32, -345, 64, 26, 6); fill_stroke(ctx, CREAM, 3.5)
    # Ohren
    for ex in (-76, 76): circle(ctx, ex, -420, 15, SKIN, 3.5)
    # Kopf
    rrect(ctx, -76, -505, 152, 172, 34); fill_stroke(ctx, SKIN, lw)
    ctx.save(); rrect(ctx, -76, -505, 152, 172, 34); ctx.clip()
    ctx.rectangle(-80, -415, 160, 90); ctx.set_source_rgba(0.55, 0.38, 0.3, 0.16); ctx.fill()   # Bartschatten
    ctx.restore()
    # Haar oben + Sonnenbrille
    ctx.new_path(); ctx.move_to(-80, -430); ctx.curve_to(-82, -540, 82, -540, 80, -430); ctx.curve_to(60, -470, -60, -470, -80, -430)
    fill_stroke(ctx, HAIR_G, 4)
    for gx in (-26, 26):
        ctx.save(); ctx.translate(gx * 1.15, -490); ctx.scale(1.0, 0.5); ctx.arc(0, 0, 25, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgb(rgb(70, 60, 50)[0], rgb(70, 60, 50)[1], rgb(70, 60, 50)[2]); ctx.fill_preserve(); ctx.set_source_rgb(*rgb(200, 160, 60)); ctx.set_line_width(3.5); ctx.stroke()
    ctx.move_to(-8, -490); ctx.line_to(8, -490); ctx.set_source_rgb(*rgb(200, 160, 60)); ctx.set_line_width(3); ctx.stroke()
    ctx.move_to(40, -497); ctx.line_to(66, -500); ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(2); ctx.stroke()
    # Augen
    bl = (T * 0.37) % 4.0 < 0.12
    for ex in (-28, 28):
        if bl: ctx.move_to(ex - 18, -432); ctx.line_to(ex + 18, -432); ctx.set_source_rgb(*INK_C); ctx.set_line_width(4); ctx.stroke(); continue
        circle(ctx, ex, -432, 18, rgb(250, 250, 250), 4)
        dy = 8 if mode == "phone" else 0
        circle(ctx, ex + 2 + look * 5, -433 + dy, 6.5, INK_C); circle(ctx, ex + 4 + look * 5, -436 + dy, 2, rgb(255, 255, 255))
    if mode == "angry":
        for ex, d in ((-30, 1), (30, -1)): ctx.move_to(ex - 20 * d, -466); ctx.line_to(ex + 18 * d, -456); ctx.set_source_rgb(*INK_C); ctx.set_line_width(5); ctx.stroke()
    # Nase
    ctx.new_path(); ctx.move_to(0, -428); ctx.curve_to(-10, -410, -22, -392, -12, -386); ctx.curve_to(-4, -380, 4, -380, 12, -386); ctx.curve_to(22, -392, 10, -410, 0, -428)
    fill_stroke(ctx, SKIN_D, 3.5)
    # Falten
    for d in (-1, 1):
        ctx.new_path(); ctx.arc(d * 52, -375, 12, math.pi * (0.55 if d < 0 else -0.05), math.pi * (1.05 if d < 0 else 0.45))
        ctx.set_source_rgba(0.35, 0.22, 0.18, 0.55); ctx.set_line_width(2); ctx.stroke()
    # Mund
    op = (0.5 + 0.5 * abs(math.sin(T * 13))) if talk else 0
    if mode in ("cheer", "angry") or op > 0.15:
        oh = 8 + 16 * (op if talk else 0.9)
        ctx.save(); ctx.translate(0, -362); ctx.scale(1.0, oh / 20); ctx.arc(0, 0, 20 if mode != "angry" else 22, 0, 2 * math.pi); ctx.restore()
        fill_stroke(ctx, rgb(90, 24, 30), 3.5)
    else:
        ctx.new_path(); ctx.arc(0, -390, 26, math.pi * 0.25, math.pi * 0.75); ctx.set_source_rgb(*INK_C); ctx.set_line_width(4.5); ctx.stroke()
    ctx.restore(); ctx.restore()

# ---------------- Ron (Zeugwart, Orangen-Tablett)
def ron(ctx, x, feet, s=1.0, talk=False, T=0.0):
    ctx.save(); ctx.translate(x, feet); ctx.scale(s, s); lw = 4
    for lx in (-24, 24): rrect(ctx, lx - 15, -70, 30, 70, 5); fill_stroke(ctx, rgb(28, 26, 40), lw)
    ctx.translate(0, math.sin(T * 2.6 + 1) * 2)
    rrect(ctx, -68, -230, 136, 168, 36); fill_stroke(ctx, rgb(40, 112, 72), lw)
    # Kopf
    circle(ctx, 0, -300, 64, SKIN, lw)
    bl = (T * 0.31 + .5) % 3.6 < 0.12
    for ex in (-24, 24):
        if bl: ctx.move_to(ex - 13, -310); ctx.line_to(ex + 13, -310); ctx.set_source_rgb(*INK_C); ctx.set_line_width(3.5); ctx.stroke(); continue
        circle(ctx, ex, -312, 12, rgb(236, 236, 236), 3.5); circle(ctx, ex + 1, -312, 5, INK_C)
    op = (0.4 + 0.6 * abs(math.sin(T * 12))) if talk else 0
    ctx.save(); ctx.translate(0, -258); ctx.scale(1, max(0.15, op * 0.6)); ctx.arc(0, 0, 14, 0, 2 * math.pi); ctx.restore(); fill_stroke(ctx, rgb(110, 40, 40), 2.5)
    ctx.new_path(); ctx.move_to(-56, -276); ctx.curve_to(-30, -286, 30, -286, 56, -276); ctx.curve_to(30, -260, -30, -260, -56, -276); ctx.close_path()
    fill_stroke(ctx, rgb(34, 28, 26), 2.5)
    circle(ctx, 0, -290, 12, rgb(236, 140, 130), 3)
    # Mütze
    ctx.new_path(); ctx.move_to(-72, -344); ctx.curve_to(-70, -392, 70, -392, 72, -344); ctx.close_path(); fill_stroke(ctx, rgb(122, 86, 60), lw)
    rrect(ctx, -62, -352, 176, 22, 4); fill_stroke(ctx, rgb(122, 86, 60), lw)
    # Tablett mit Orangen
    ctx.save(); ctx.translate(0, -112); ctx.scale(1, 0.24); ctx.arc(0, 0, 118, 0, 2 * math.pi); ctx.restore(); fill_stroke(ctx, rgb(212, 214, 210), lw)
    for i, ox in enumerate((-80, -42, 0, 42, 82)):
        oy = -140 - (16 if i % 2 else 0)
        ctx.move_to(ox + 4, oy - 26); ctx.line_to(ox + 10, oy - 38); ctx.set_source_rgb(*rgb(70, 140, 60)); ctx.set_line_width(5); ctx.stroke()
        circle(ctx, ox, oy, 26, rgb(232, 142, 32), 3.5)
    ctx.restore()

# ---------------- Mini-Spieler
def mini(ctx, x, y, s=1.0, shirt=MAR, skin=None, num=None, T=0.0, i=0, hair=None, run=0.0, talk=False, expr="neutral", arms=None):
    skin = skin or SKS[i % 3]; hair = hair or HAIRS[i % 4]
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); lw = 2.6
    ctx.save(); ctx.translate(0, 2); ctx.scale(1, 0.25); ctx.arc(0, 0, 22, 0, 2 * math.pi); ctx.restore(); ctx.set_source_rgba(0, 0, 0, 0.28); ctx.fill()
    st = math.sin(T * 9 + i) * 5 * run
    for lx, d in ((-8, 1), (8, -1)): rrect(ctx, lx - 6, -22 + 0, 12, 22 - abs(st) * .3, 3); fill_stroke(ctx, rgb(26, 24, 30), lw)
    by = -abs(math.sin(T * 9 + i)) * 3 * run
    rrect(ctx, -19, -54 + by, 38, 34, 8); fill_stroke(ctx, shirt, lw)
    if num is not None:
        ctx.set_source_rgb(1, 1, 1); ctx.select_font_face("Sans", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(15)
        e = ctx.text_extents(str(num)); ctx.move_to(-e.width / 2 - e.x_bearing, -37 + by + e.height / 2); ctx.show_text(str(num))
    circle(ctx, 0, -71 + by, 19, skin, lw)
    ctx.new_path(); ctx.arc(0, -73 + by, 19.5, math.pi * 1.02, math.pi * 1.98); ctx.close_path(); ctx.set_source_rgb(*hair); ctx.fill_preserve(); ctx.set_source_rgb(*INK_C); ctx.set_line_width(lw); ctx.stroke()
    blink = (T * 0.37 + i * 0.29) % 1.0 < 0.04
    for ex in (-7, 7):
        if blink: ctx.move_to(ex - 5, -70 + by); ctx.line_to(ex + 5, -70 + by); ctx.set_source_rgb(*INK_C); ctx.set_line_width(2); ctx.stroke()
        else:
            r_ = 6.5 if expr == "shock" else 5.5; circle(ctx, ex, -70 + by, r_, rgb(250, 250, 250), 1.8); circle(ctx, ex + .8, -70 + by, 2.2 if expr != "shock" else 1.6, INK_C)
    ctx.set_source_rgb(*INK_C); ctx.set_line_width(2.6)                                     # Augenbrauen = Mimik
    if expr == "angry":
        for sx in (-1, 1): ctx.move_to(sx * 12, -79 + by); ctx.line_to(sx * 3, -75.5 + by); ctx.stroke()
    elif expr in ("shock", "happy"):
        for sx in (-1, 1): ctx.move_to(sx * 11, -80 + by); ctx.line_to(sx * 3, -81 + by); ctx.stroke()
    elif expr == "sad":
        for sx in (-1, 1): ctx.move_to(sx * 12, -76 + by); ctx.line_to(sx * 3, -79 + by); ctx.stroke()
    my = -60 + by                                                                           # Mund (spricht = Lippenbewegung)
    if talk:
        op = 1.5 + 3.5 * abs(math.sin(T * 17 + i)) * (0.6 + 0.4 * abs(math.sin(T * 5.3 + i)))
        ctx.save(); ctx.translate(0, my); ctx.scale(1, op / 4.0); ctx.arc(0, 0, 4.2, 0, 2 * math.pi); ctx.restore(); ctx.set_source_rgb(*rgb(90, 20, 30)); ctx.fill_preserve()
        ctx.set_source_rgb(*INK_C); ctx.set_line_width(1.6); ctx.stroke()
    elif expr == "shock":
        ctx.new_path(); ctx.arc(0, my, 3.6, 0, 2 * math.pi); ctx.set_source_rgb(*rgb(90, 20, 30)); ctx.fill_preserve(); ctx.set_source_rgb(*INK_C); ctx.set_line_width(1.6); ctx.stroke()
    elif expr == "happy":
        ctx.new_path(); ctx.arc(0, my - 3, 6, 0.15 * math.pi, 0.85 * math.pi); ctx.set_source_rgb(*INK_C); ctx.set_line_width(2.2); ctx.stroke()
    elif expr in ("angry", "sad"):
        ctx.new_path(); ctx.arc(0, my + 4, 5, 1.2 * math.pi, 1.8 * math.pi); ctx.set_source_rgb(*INK_C); ctx.set_line_width(2.2); ctx.stroke()
    else:
        ctx.move_to(-4, my); ctx.line_to(4, my); ctx.set_source_rgb(*INK_C); ctx.set_line_width(2); ctx.stroke()
    if arms == "up":                                                                        # Gesten
        for sx in (-1, 1): limb(ctx, sx * 18, -50 + by, sx * 30, -88 + by + math.sin(T * 8 + sx) * 4, 5, skin, 1.8)
    elif arms == "point":
        limb(ctx, 18, -48 + by, 38, -58 + by, 5, skin, 1.8)
    ctx.restore()

# ---------------- Hintergründe
HZ = 800
def stadium(ctx, T, lit=0.6, hz=HZ):
    ctx.set_source_rgb(*rgb(22, 17, 20)); ctx.paint()
    for row in range(10):
        y = 520 + row * 38
        if y > hz - 30: break
        for k in range(26):
            x = 22 + k * 42 + (21 if row % 2 else 0)
            tw = 0.5 + 0.5 * math.sin(T * 3 + k * 1.7 + row * 2.3)
            c = (0.36 + 0.18 * lit * tw, 0.07, 0.12) if (k * 7 + row * 3) % 23 else (0.75, 0.7, 0.66)
            ctx.arc(x, y, 8, 0, 2 * math.pi); ctx.set_source_rgba(c[0], c[1], c[2], 0.5 + 0.3 * lit); ctx.fill()
    ctx.rectangle(0, hz - 26, W, 26); ctx.set_source_rgb(*rgb(14, 10, 12)); ctx.fill()
    pitch(ctx, hz)
def pitch(ctx, hz=HZ):
    for k in range(12):
        x0 = k * W / 12; ctx.rectangle(x0, hz, W / 12 + 1, H - hz)
        ctx.set_source_rgb(*(rgb(46, 124, 52) if k % 2 else rgb(40, 112, 46))); ctx.fill()
    g = cairo.LinearGradient(0, hz, 0, hz + 160); g.add_color_stop_rgba(0, 0, 0, 0, 0.35); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    ctx.rectangle(0, hz, W, 160); ctx.set_source(g); ctx.fill()
def pitch_bg(ctx, T):
    ctx.set_source_rgb(*rgb(40, 112, 46)); ctx.paint()
    for k in range(16):
        y0 = 250 + k * 110; ctx.rectangle(0, y0, W, 55); ctx.set_source_rgb(*rgb(46, 124, 52)); ctx.fill()
    ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(7)
    ctx.move_to(60, 1700); ctx.line_to(250, 260); ctx.line_to(830, 260); ctx.line_to(1020, 1700); ctx.stroke()
    ctx.rectangle(330, 260, 420, 140); ctx.stroke(); ctx.rectangle(440, 200, 200, 60); ctx.stroke()
def chalk_bg(ctx):
    ctx.set_source_rgb(*rgb(26, 60, 38)); ctx.paint()
    rg = cairo.RadialGradient(540, 900, 200, 540, 900, 1300); rg.add_color_stop_rgba(0, 0, 0, 0, 0); rg.add_color_stop_rgba(1, 0, 0, 0, 0.55)
    ctx.set_source(rg); ctx.paint()
def confetti(ctx, T, n=70, seed=3):
    rng = np.random.default_rng(seed)
    for i in range(n):
        x = rng.uniform(0, W); sp = rng.uniform(140, 320); ph = rng.uniform(0, 30)
        y = (ph * 60 + T * sp) % (H + 100) - 50; a = T * rng.uniform(2, 6) + ph
        col = [GOLDC, (250, 250, 250), (150, 30, 50)][i % 3]
        ctx.save(); ctx.translate(x + math.sin(T * 2 + ph) * 20, y); ctx.rotate(a); ctx.rectangle(-8, -4, 16, 8)
        ctx.set_source_rgba(col[0] / 255, col[1] / 255, col[2] / 255, 0.95); ctx.fill(); ctx.restore()

def to_image(surf):
    return Image.frombuffer("RGBA", (surf.get_width(), surf.get_height()), bytes(surf.get_data()), "raw", "BGRA", surf.get_stride(), 1).convert("RGBA")
def new_surface():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); return s, cairo.Context(s)

# ---------------- PIL-Overlays
def shadow_text(d, xy, txt, f, col, anchor="mm", sw=7):
    d.text(xy, txt, font=f, fill=col, anchor=anchor, stroke_width=sw, stroke_fill=INK)
def big_text(d, txt, y, size, col, k, x=540):
    if k <= 0: return
    f = F(size * min(1.15, k)); w = d.textlength(txt, font=f)
    if w > 1000: f = F(size * min(1.15, k) * 1000 / w)
    shadow_text(d, (x, y), txt, f, col)
def stamp(im, x, y, txt, dt, col=RED, rot=-8, size=110):
    if dt <= 0: return
    k = clamp(dt / 0.18); sc = lerp(2.2, 1.0, ease(k)); f = F(size)
    tw = int(ImageDraw.Draw(im).textlength(txt, font=f)) + 70; th = int(size * 1.45)
    cv = Image.new("RGBA", (tw, th), (0, 0, 0, 0)); d = ImageDraw.Draw(cv)
    d.rounded_rectangle([6, 6, tw - 6, th - 6], 18, outline=col, width=12)
    d.text((tw / 2, th / 2), txt, font=f, fill=col, anchor="mm", stroke_width=3, stroke_fill=(255, 255, 255))
    cv = cv.resize((max(1, int(tw * sc)), max(1, int(th * sc)))).rotate(rot, expand=True, resample=Image.BICUBIC)
    if k < 1: a = cv.split()[3].point(lambda p: int(p * k)); cv.putalpha(a)
    im.alpha_composite(cv, (int(x - cv.width / 2), int(y - cv.height / 2)))
def rays(im, cx, cy, T, col=(255, 214, 90, 40), n=14):
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov); R = 2200
    for i in range(n):
        a = T * 0.25 + i * 2 * math.pi / n
        d.polygon([(cx, cy), (cx + R * math.cos(a - .09), cy + R * math.sin(a - .09)), (cx + R * math.cos(a + .09), cy + R * math.sin(a + .09))], fill=col)
    im.alpha_composite(ov)
def panel(d, box, col=(18, 14, 16), out=GOLDC, w=6, r=28): d.rounded_rectangle(box, r, fill=col, outline=out, width=w)

# ---------------- Zeitachse aus Zeilen
class Timeline:
    def __init__(self, lines, pre, post, keys, voice_dir=HA + "ig/", start=0.35, tail=0.6):
        self.L = lines; self.ST = {}; self.D = {}; self.TEXT = {}; self.WHO = {}; t = start
        for n, w, txt, _ in lines:
            t += pre.get(n, 0.25); a, sr = sf.read(f"{voice_dir}{n}.wav", dtype="float32")
            self.ST[n] = t; self.D[n] = len(a) / sr; self.TEXT[n] = txt; self.WHO[n] = w; t += self.D[n] + post.get(n, 0)
        self.END = t + tail; self.N = int(self.END * FPS); self.KEYS = {k.upper() for k in keys}; self.voice_dir = voice_dir
        self.CHUNKS = []
        for n, *_ in lines:
            words = self.TEXT[n].split(); weights = [len(w_.strip(".,!?…")) + 2.5 for w_ in words]; tot = sum(weights); acc = 0.0
            groups = []; cur = []
            for w_ in words:
                cur.append(w_)
                if len(cur) >= 3 or w_[-1] in ".,!?…": groups.append(cur); cur = []
            if cur: groups.append(cur)
            i = 0
            for g in groups:
                gw = sum(weights[i:i + len(g)]); a = self.ST[n] + self.D[n] * acc / tot; acc += gw; i += len(g)
                self.CHUNKS.append((a, self.ST[n] + self.D[n] * acc / tot, g, n))
    def wt(self, n, word):
        t_ = self.TEXT[n].lower(); i = max(0, t_.find(word.lower().rstrip(".!?,")))
        return self.ST[n] + self.D[n] * (i / max(1, len(t_)))
    def speaking(self, n, T): return self.ST[n] <= T <= self.ST[n] + self.D[n]
    def talking(self, who, T): return any(self.WHO[n] == who and self.speaking(n, T) for n in self.ST)
    def key_times(self):
        out = []
        for a, b, g, n in self.CHUNKS:
            if any(w.upper().strip('".,!?…') in {k.strip('.,!?') for k in self.KEYS} for w in g) and (not out or a - out[-1] > 0.55): out.append(a)
        return out
    def captions(self, d, T, y=1640):
        for a, b, g, n in self.CHUNKS:
            if a <= T < b + 0.05:
                k = pop(T, a, 0.16); words = [w.strip('"') for w in g]; f = F(int(92 * min(1.08, max(k, .3))))
                total = sum(d.textlength(w.upper() + " ", font=f) for w in words); x = 540 - total / 2
                if total > 1000: f = F(int(f.size * 1000 / total)); total = sum(d.textlength(w.upper() + " ", font=f) for w in words); x = 540 - total / 2
                for w in words:
                    key = w.upper().strip('.,!?…') in {k_.strip('.,!?') for k_ in self.KEYS}
                    d.text((x, y), w.upper(), font=f, fill=GOLDC if key else WHITE, anchor="lm", stroke_width=8, stroke_fill=INK)
                    x += d.textlength(w.upper() + " ", font=f)
                return

# ---------------- Kamera + Look
_VIG = None
def vignette():
    global _VIG
    if _VIG is None:
        yy, xx = np.mgrid[0:H, 0:W]; r = np.sqrt(((xx - W / 2) / (W * .75)) ** 2 + ((yy - H / 2) / (H * .75)) ** 2)
        _VIG = (1 - 0.32 * np.clip(r - 0.35, 0, 1) ** 1.4)[..., None].astype(np.float32)
    return _VIG
_GR = None
def grain(fi):
    global _GR
    if _GR is None: _GR = [np.random.default_rng(i).integers(-5, 6, (H, W, 1)).astype(np.int16) for i in range(4)]
    return _GR[fi % 4]
def apply_cam(im, z, cx, cy, shake=0.0):
    z = max(1.0, z); w, h = W / z, H / z
    cx = clamp(cx + shake, w / 2, W - w / 2); cy = clamp(cy + shake * 0.6, h / 2, H - h / 2)
    return im.crop((int(cx - w / 2), int(cy - h / 2), int(cx + w / 2), int(cy + h / 2))).resize((W, H), Image.BICUBIC)
def finish(im, fi):
    arr = (np.asarray(im.convert("RGB")).astype(np.int16) + grain(fi)).astype(np.float32) * vignette()
    return Image.fromarray(arr.clip(0, 255).astype(np.uint8))

def camera(im, T, tl, SC, ORDER, SH, FOC, fi):
    """Schmackes: Drift, Punch-Zoom auf Schlagwörter, Zoom-Übergang, Wackler/Blitz bei Stempeln, Fahrt zum Sprecher."""
    z = 1.04 + 0.03 * math.sin(T * 0.9); cx, cy, sh = 540 + math.sin(T * 1.1) * 14, 960 + math.cos(T * .9) * 12, 0.0
    for t_ in tl.key_times():
        v = T - t_
        if 0 < v < 0.45: z += 0.1 * math.sin(clamp(v / 0.12) * math.pi / 2) * (1 - clamp((v - 0.12) / 0.33))
    for t_ in SH:
        if 0 < T - t_ < 0.35: sh = 20 * math.sin(T * 90) * (1 - (T - t_) / 0.35); z += 0.12 * (1 - (T - t_) / 0.35)
    for k in ORDER[1:]:
        v = T - SC[k]
        if 0 <= v < 0.35: z += 0.35 * (1 - ease(v / 0.35))
    for c_, (fx, fy) in FOC.items():
        if tl.talking(c_, T): z += 0.07; cx = lerp(cx, fx, 0.22); cy = lerp(cy, fy, 0.18)
    im = apply_cam(im, z, cx, cy, sh)
    for t_ in SH:
        if 0 < T - t_ < 0.12: im = Image.blend(im.convert("RGB"), Image.new("RGB", (W, H), (255, 255, 255)), 0.35 * (1 - (T - t_) / 0.12)).convert("RGBA")
    return im

# ---------------- Ton: eigene Effekte (synthetisch)
SR = 44100
def _t(d): return np.arange(int(d * SR)) / SR
def _env(n, a=.005, r=.2): t = np.arange(n) / SR; return np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / r)
def _lp(x, k):
    from scipy.signal import lfilter
    if np.ndim(k): k = float(np.mean(k))
    return lfilter([k], [1, k - 1], x)
def sfx(name):
    rng = np.random.default_rng(len(name))
    if name == "whoosh":
        t = _t(.45); n = rng.normal(0, 1, len(t)); env = np.sin(np.pi * t / .45) ** 2
        y = _lp(n, .05 + .25 * (t / .45)) * env; y = y - _lp(y, .02)
    elif name == "thump":
        t = _t(.35); y = np.sin(2 * np.pi * np.cumsum(np.linspace(110, 40, len(t))) / SR) * _env(len(t), .002, .12)
        y += rng.normal(0, .3, len(t)) * _env(len(t), .001, .01)
    elif name == "pop":
        t = _t(.12); y = np.sin(2 * np.pi * np.cumsum(np.linspace(900, 300, len(t))) / SR) * _env(len(t), .001, .03)
    elif name == "ding":
        t = _t(1.2); y = sum(np.sin(2 * np.pi * f * t) * a for f, a in ((1320, 1), (2640, .4), (3960, .2))) * _env(len(t), .002, .35)
    elif name == "sparkle":
        t = _t(.8); y = np.zeros(len(t))
        for k in range(7):
            o = int(k * .07 * SR); f = 2000 + 300 * k; tt = t[:len(t) - o]; y[o:] += np.sin(2 * np.pi * f * tt) * _env(len(tt), .002, .08) * .6
    elif name == "fanfare":
        t = _t(1.4); y = np.zeros(len(t))
        for k, (m, st, du) in enumerate(((60, 0, .2), (64, .18, .2), (67, .36, .2), (72, .54, .8))):
            f = 440 * 2 ** ((m - 69) / 12); o = int(st * SR); n = int(du * SR); tt = np.arange(n) / SR
            s = sum(np.sin(2 * np.pi * f * h * tt) / h for h in range(1, 6)) * np.minimum(1, tt / .02) * np.exp(-tt / (du * .9))
            y[o:o + n] += s[:len(y) - o]
    elif name == "cheer":
        t = _t(2.4); n = rng.normal(0, 1, len(t)); y = _lp(n, .25) - _lp(n, .03)
        y *= (0.6 + 0.4 * np.sin(2 * np.pi * 5 * t + rng.uniform(0, 6))) * np.minimum(1, t / .3) * np.minimum(1, (2.4 - t) / .8)
    elif name == "groan":
        t = _t(1.0); f = np.linspace(180, 110, len(t)); y = np.tanh(2 * np.sin(2 * np.pi * np.cumsum(f) / SR)) * np.minimum(1, t / .1) * np.minimum(1, (1 - t) / .3)
        y = _lp(y, .08)
    elif name == "roll":
        t = _t(.9); y = np.zeros(len(t))
        for k in range(30):
            o = int(k * .03 * SR); n = int(.04 * SR); y[o:o + n] += rng.normal(0, 1, n)[:len(y) - o] * _env(n, .001, .012)[:len(y) - o] * (0.4 + k / 50)
        y = y - _lp(y, .05)
    y = np.asarray(y, np.float32); y /= max(1e-6, np.abs(y).max()); return y
def build_audio(tl, fx, out, seed=7, song=None, swell=None):
    """fx: [(name, t, gain)]; Stimme + Effekte → Kompressor → −14 LUFS → Limiter → Musik mit Ducking."""
    import pyloudnorm as pln
    from pedalboard import Pedalboard, Limiter, Compressor
    n = int((tl.END + 0.5) * SR); mix = np.zeros(n, np.float32)
    for name in tl.ST:
        a, sr = sf.read(f"{tl.voice_dir}{name}.wav", dtype="float32"); i = int(tl.ST[name] * SR); mix[i:i + len(a)] += a[:n - i]
    cache = {}
    for nm, t, g in fx:
        if nm not in cache: cache[nm] = sfx(nm)
        s = cache[nm]; i = max(0, int(t * SR)); mix[i:i + len(s)] += s[:n - i] * g * 0.5
    mix = mix[:int(tl.END * SR)]
    mix = Pedalboard([Compressor(threshold_db=-18, ratio=2.5, attack_ms=5, release_ms=120)])(mix[None, :], SR)[0]
    l = pln.Meter(SR).integrated_loudness(mix); mix = pln.normalize.loudness(mix, l, -14.0)
    mix = Pedalboard([Limiter(threshold_db=-1.5, release_ms=80)])(mix[None, :].astype(np.float32), SR)[0]
    sf.write(out, mix, SR)
    vo = [(tl.ST[k], tl.ST[k] + tl.D[k]) for k in tl.ST]
    if song: return song_underlay(out, vo, song, swell=swell)
    import music
    return music.underlay(out, vo, duck_db=-14, seed=seed)

def render(frame_fn, out, f0, f1, maxrate="16M", bufsize="32M"):
    tmp = out[:-4] + ".tmp.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-maxrate", maxrate, "-bufsize", bufsize, "-tune", "animation", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    for f_ in range(f0, f1): p.stdin.write(frame_fn(f_).tobytes())
    p.stdin.close(); p.wait()
    if p.returncode == 0: os.replace(tmp, out)
    return p.returncode

def song_underlay(mix_path, vo_intervals, song_path, level_db=-20, duck_db=-12, swell=None):
    """Halverton-Song unter die Mischung legen (geloopt), unter Sprache leiser; swell=(t0,t1) dort voll."""
    import pyloudnorm as pln
    from pedalboard import Pedalboard, Limiter
    y, sr = sf.read(mix_path, dtype="float32")
    if y.ndim > 1: y = y.mean(1)
    a, sr2 = sf.read(song_path, dtype="float32")
    if a.ndim > 1: a = a.mean(1)
    reps = int(np.ceil(len(y) / len(a))) + 1; mus = np.tile(a, reps)[:len(y)]
    ml = pln.Meter(sr).integrated_loudness(a); mus = mus * 10 ** ((level_db - ml) / 20)
    g = np.ones(len(y), np.float32)
    for t0, t1 in vo_intervals: g[int(t0 * sr):int(t1 * sr)] = 10 ** (duck_db / 20)
    if swell:
        g[int(swell[0] * sr):int(swell[1] * sr)] = np.maximum(g[int(swell[0] * sr):int(swell[1] * sr)], 10 ** (6 / 20))
    sm = int(sr * .25); g = np.convolve(g, np.ones(sm) / sm, mode="same")
    fade = np.minimum(1, np.arange(len(y)) / (sr * .3)) * np.minimum(1, (len(y) - np.arange(len(y))) / (sr * .8))
    z = y + mus * g * fade
    l = pln.Meter(sr).integrated_loudness(z); z = pln.normalize.loudness(z, l, -14.0)
    z = Pedalboard([Limiter(threshold_db=-1.5, release_ms=80)])(z[None, :].astype(np.float32), sr)[0]
    z *= 10 ** ((-14 - pln.Meter(sr).integrated_loudness(z)) / 20)
    sf.write(mix_path, z, sr); return round(pln.Meter(sr).integrated_loudness(z), 1)
