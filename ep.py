"""Great Escape Ep. 2 (V=g2, >60 s) und Kurzfolge Ethan (V=ze). Werkstatt v2."""
import sys, os, json, math
sys.path.insert(0, "/home/claude/ha"); os.chdir("/home/claude/ha")
from halv import *
from ep_lines import L_ZE, L_G2
V = os.environ.get("V", "g2")
NAMES = json.load(open("names.json"))
POSL = ["ST", "LW", "CAM", "RW", "ST", "CM", "LW", "ST", "RW", "CB", "GK", "CAM"]
TABLE19_TOP = [("Onyxhaven City", 6), ("Throne Park Rangers", 6), ("Halverton Athletic", 3), ("Ironcrest Imperial", 3), ("Crownmere United", 3)]

# ---------- Bausteine
def card(im, cx, cy, s, name, ovr, pos, line2, T, gold=True):
    w, h = int(300 * s), int(420 * s); cv = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(cv)
    base = (214, 168, 52) if gold else (170, 170, 180)
    d.rounded_rectangle([0, 0, w - 1, h - 1], int(28 * s), fill=base, outline=INK, width=max(3, int(7 * s)))
    d.rounded_rectangle([int(14 * s), int(14 * s), w - int(14 * s), h - int(14 * s)], int(20 * s), outline=(255, 236, 160), width=max(2, int(4 * s)))
    d.text((int(36 * s), int(30 * s)), str(ovr), font=F(int(96 * s)), fill=INK, anchor="lt")
    d.text((int(40 * s), int(136 * s)), pos, font=F(int(40 * s)), fill=INK, anchor="lt")
    d.ellipse([w / 2 - 70 * s, 110 * s, w / 2 + 70 * s, 250 * s], fill=(122, 28, 46), outline=INK, width=max(2, int(5 * s)))
    d.text((w / 2, 180 * s), "HA", font=F(int(64 * s)), fill=(242, 214, 140), anchor="mm")
    f = F(int(50 * s)); nm = name.upper()
    while d.textlength(nm, font=f) > w - 40 * s and f.size > 10: f = F(f.size - 2)
    d.text((w / 2, 300 * s), nm, font=f, fill=INK, anchor="mm")
    d.text((w / 2, 360 * s), line2, font=F(int(30 * s)), fill=(90, 20, 30), anchor="mm")
    g = (math.sin(T * 2) + 1) / 2; sh = Image.new("RGBA", (w, h), (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
    x0 = int((T * 160) % (w * 2.2)) - w; sd.polygon([(x0, 0), (x0 + 60 * s, 0), (x0 + 60 * s - h * .4, h), (x0 - h * .4, h)], fill=(255, 255, 255, 70))
    cv.alpha_composite(sh); cv.putalpha(Image.composite(cv.split()[3], Image.new("L", cv.size, 0), cv.split()[3]))
    im.alpha_composite(cv, (int(cx - w / 2), int(cy - h / 2)))
def scoreboard(im, cx, cy, home, hs, away, as_, col, k):
    if k <= 0: return
    d = ImageDraw.Draw(im); w = 860 * min(1, k); x0, x1 = cx - w / 2, cx + w / 2
    panel(d, [x0, cy - 130, x1, cy + 130], col=(16, 14, 18), out=col, w=10)
    if k > 0.6:
        d.text((cx - 260, cy), home, font=F(80), fill=WHITE, anchor="mm"); d.text((cx + 260, cy), away, font=F(80), fill=WHITE, anchor="mm")
        shadow_text(d, (cx, cy), f"{hs} - {as_}", F(140), col, sw=8)
def carrot(d, x, y, s=1.0):
    d.polygon([(x - 14 * s, y - 20 * s), (x + 14 * s, y - 20 * s), (x, y + 40 * s)], fill=(240, 130, 30), outline=INK)
    for dx in (-8, 0, 8): d.line([(x + dx * s, y - 20 * s), (x + dx * 1.6 * s, y - 40 * s)], fill=(70, 150, 60), width=max(2, int(5 * s)))
def crown(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.new_path(); ctx.move_to(-20, 0); ctx.line_to(-22, -22); ctx.line_to(-10, -10); ctx.line_to(0, -26); ctx.line_to(10, -10); ctx.line_to(22, -22); ctx.line_to(20, 0); ctx.close_path()
    fill_stroke(ctx, rgb(242, 193, 78), 2.5); ctx.restore()
def phone(im, cx, cy, s, lines):
    w, h = int(460 * s), int(820 * s); cv = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(cv)
    d.rounded_rectangle([0, 0, w - 1, h - 1], int(60 * s), fill=(14, 14, 18), outline=(230, 230, 235), width=int(10 * s))
    d.rounded_rectangle([int(22 * s), int(60 * s), w - int(22 * s), h - int(40 * s)], int(30 * s), fill=(30, 24, 34))
    d.rounded_rectangle([40 * s, 84 * s, 200 * s, 140 * s], 14, fill=RED); d.text((120 * s, 112 * s), "LIVE", font=F(int(40 * s)), fill=WHITE, anchor="mm")
    for j, (nm, ps, a, hi) in enumerate(lines[-8:]):
        y = (200 + j * 72) * s; f = F(int(34 * s))
        d.text((44 * s, y), nm[:14] + ":", font=f, fill=((255, 214, 90) if hi else (150, 200, 255)) + (int(255 * a),), anchor="lm")
        d.text((44 * s + d.textlength(nm[:14] + ": ", font=f), y), ps, font=F(int(38 * s)), fill=(255, 255, 255, int(255 * a)), anchor="lm")
    im.alpha_composite(cv, (int(cx - w / 2), int(cy - h / 2)))

# ================= Kurzfolge Ethan (ze)
if V == "ze":
    L = L_ZE; tl = Timeline(L, {"ze1": 0.2, "ze2": 0.3, "ze3": 0.35}, {"ze3": 1.2}, {"GOALKEEPER", "TOP", "SCORER.", "EIGHTEEN", "GOAL.", "KEEPER", "FORWARD.", "MEMBERS'", "GOLDEN", "CROWN."})
    SC = {"goal": 0.0, "chat": tl.ST["ze2"] + tl.D["ze2"] * 0.33, "members": tl.ST["ze3"] - 0.25}; ORDER = ["goal", "chat", "members"]
    def sc_goal(fi, T, loop):
        s, ctx = new_surface(); pitch_bg(ctx, T)
        n = 18 if loop else int(18 * ease(clamp((T - 0.3) / 1.8)))
        mini(ctx, 540 + math.sin(T * 2) * 30, 560, 3.2, shirt=rgb(40, 160, 90), num=1, T=T, i=2, hair=rgb(150, 100, 50), run=0.3)
        for b in range(n): pass
        im = to_image(s); d = ImageDraw.Draw(im)
        panel(d, [120, 900, 960, 1260], out=GOLDC, w=10); shadow_text(d, (540, 990), "THE GOALKEEPER", F(70), GOLDC)
        shadow_text(d, (540, 1150), f"{n} GOALS", F(170), WHITE, sw=10); carrot(d, 880, 990, 1.1)
        d.rounded_rectangle([360, 640, 720, 730], 20, fill=(122, 28, 46), outline=GOLDC, width=6); d.text((540, 685), "ETHAN · GK", font=F(56), fill=WHITE, anchor="mm")
        if not loop and T > tl.wt("ze1", "top") - 0.1: stamp(im, 540, 1420, "TOP SCORER", T - tl.wt("ze1", "top") + 0.1, col=GOLDC, rot=-6, size=110)
        if loop: stamp(im, 540, 1420, "TOP SCORER", 5, col=GOLDC, rot=-6, size=110)
        return im
    def sc_chat(fi, T, loop):
        s, ctx = new_surface(); stadium(ctx, T, 0.8); v = T - SC["chat"]
        run = clamp((T - tl.wt("ze2", "running") + 0.2) / 1.5)
        mini(ctx, lerp(540, 900, ease(run)), lerp(1500, 900, ease(run)), 2.6, shirt=rgb(40, 160, 90), num=1, T=T, i=2, hair=rgb(150, 100, 50), run=1.0)
        dale(ctx, 170, 2010, 0.9, "shrug" if run > 0 else "talk", tl.talking("D", T), T)
        im = to_image(s); d = ImageDraw.Draw(im)
        lines = [(NAMES[(k * 37 + 5) % len(NAMES)], POSL[k % len(POSL)], 1.0, False) for k in range(5)]
        if T > tl.wt("ze2", "typed") - 0.1: lines.append(("Ethan", "GK", clamp((T - tl.wt("ze2", "typed") + 0.1) * 4), True))
        phone(im, 330, 620, 0.85, lines)
        if run > 0: shadow_text(d, (820, 380), "KEEPER?!", F(int(120 * min(1, run * 3)) + 1), RED, sw=8)
        if T > tl.wt("ze2", "forward") - 0.1: stamp(im, 600, 1180, "WRONG WAY", T - tl.wt("ze2", "forward") + 0.1, col=RED, rot=-7, size=100)
        return im
    def sc_members(fi, T, loop):
        s, ctx = new_surface(); stadium(ctx, T, 0.9)
        for i in range(7):
            x = 140 + i * 133; y = 1160 + (i % 2) * 40; m = i == 3
            mini(ctx, x, y, 2.2 if not m else 2.8, num=[7, 10, 4, 23, 9, 11, 2][i], T=T, i=i, run=0.2)
            if m:
                ctx.save(); ctx.translate(x, y); ctx.scale(2.8, 2.8); ctx.move_to(-19, -50); ctx.line_to(19, -24); ctx.set_source_rgb(*rgb(242, 193, 78)); ctx.set_line_width(6); ctx.stroke(); ctx.restore()
                crown(ctx, x, y - 2.8 * 92 + math.sin(T * 3) * 4, 2.0)
        ron(ctx, 900, 2000, 0.95, tl.talking("R", T), T)
        im = to_image(s); d = ImageDraw.Draw(im)
        if T > tl.wt("ze3", "same") - 0.1: big_text(d, "SAME GAME FOR EVERYONE", 360, 76, WHITE, pop(T, tl.wt("ze3", "same") - 0.1))
        if T > tl.wt("ze3", "members'") - 0.1:
            k = pop(T, tl.wt("ze3", "members'") - 0.1, 0.35); d.rounded_rectangle([540 - 380 * k, 470, 540 + 380 * k, 600], 26, fill=(122, 28, 46), outline=GOLDC, width=8)
            if k > .6: d.text((540, 535), "MEMBERS' CLUB", font=F(74), fill=GOLDC, anchor="mm")
        if T > tl.wt("ze3", "crown") - 0.15: stamp(im, 540, 790, "GOLDEN CROWN", T - tl.wt("ze3", "crown") + 0.15, col=GOLDC, rot=-5, size=90)
        return im
    FRS = {"goal": sc_goal, "chat": sc_chat, "members": sc_members}; LOOPSC = "goal"
    SH = [tl.wt("ze1", "top") - 0.1, tl.wt("ze2", "forward") - 0.1, tl.wt("ze3", "crown") - 0.15]
    FOC = {"D": (240, 1500), "R": (860, 1500)}; CAPY = 1640
    FX = [("pop", 0.25, 0.4), ("cheer", 0.3, 0.3), ("ding", tl.wt("ze2", "typed"), 0.4), ("groan", tl.wt("ze2", "running"), 0.3), ("sparkle", SC["members"] + 0.2, 0.4)]
    MAXR = ("16M", "32M")

# ================= Great Escape Ep. 2 (g2)
else:
    L = L_G2
    tl = Timeline(L, {"g2a": 0.25, "g2b": 0.3, "g2b2": 0.25, "g2c": 0.6, "g2d": 0.7, "g2e": 0.35, "g2f": 0.6, "g2f2": 0.35, "g2g": 0.6, "g2h": 0.4, "g2i": 0.35, "g2i2": 0.5, "g2j": 0.7, "g2k": 0.35, "g2l": 0.6},
                  {"g2l": 2.0}, {"EIGHTY-SIX.", "STILL", "TIER", "ONE!", "NEVER", "THREE", "DAYS,", "FOURTEENTH", "DOWN,", "REAL", "VIEWER", "LOST", "FOUR-SEVEN.", "FIVE-THREE", "TWENTY-ONE", "STILL", "CHAMPIONS,", "SIX-THREE.", "CARRIED", "MICHEALOLISE.", "SIXTEEN", "ASSISTS", "LEGENDS,", "TWENTY-SEVEN", "SAVES.", "GOALKEEPER.", "EIGHTEEN", "THIRD,", "PANIC.", "GREAT", "ESCAPE.", "TWO."})
    SC = {"news": 0.0, "recap": tl.ST["g2c"] - 0.35, "grim": tl.ST["g2d"] - 0.4, "safe": tl.ST["g2f"] - 0.4, "legend": tl.ST["g2g"] - 0.4, "mark": tl.ST["g2i2"] - 0.35,
          "ethan": tl.ST["g2j"] - 0.4, "s19": tl.ST["g2k"] - 0.3, "title": tl.ST["g2l"] - 0.35}
    ORDER = ["news", "recap", "grim", "safe", "legend", "mark", "ethan", "s19", "title"]
    def sc_news(fi, T, loop):
        s, ctx = new_surface(); stadium(ctx, T, 0.9); confetti(ctx, T, 40, 11)
        dale(ctx, 200, 2010, 0.95, "angry" if tl.speaking("g2b2", T) else ("talk" if T > tl.ST["g2b"] else "shrug"), tl.talking("D", T), T)
        rx = 905 if T > 1.2 or loop else lerp(1300, 905, ease(T / 1.2)); ron(ctx, rx, 2000, 1.0, tl.talking("R", T), T)
        im = to_image(s); u = 1.0 if loop else ease(clamp((T - 0.15) / 0.9))
        pw, ph = 760, 560; pp = Image.new("RGBA", (pw, ph), (0, 0, 0, 0)); d = ImageDraw.Draw(pp)
        d.rectangle([0, 0, pw - 1, ph - 1], fill=(240, 236, 222), outline=INK, width=8); d.text((pw / 2, 60), "THE HALVERTON HERALD", font=F(52), fill=INK, anchor="mm")
        d.line([(30, 100), (pw - 30, 100)], fill=INK, width=4); d.text((pw / 2, 210), "STILL IN", font=F(130), fill=(122, 28, 46), anchor="mm"); d.text((pw / 2, 350), "TIER 1!", font=F(150), fill=(122, 28, 46), anchor="mm")
        for k in range(4): d.line([(40, 450 + k * 26), (pw - 40, 450 + k * 26)], fill=(160, 150, 140), width=8)
        pp = pp.resize((max(1, int(pw * u)), max(1, int(ph * u)))).rotate((1 - u) * 720 - 4, expand=True, resample=Image.BICUBIC)
        im.alpha_composite(pp, (540 - pp.width // 2, 760 - pp.height // 2))
        if not loop and T > tl.wt("g2b", "never") - 0.1 and T < tl.ST["g2b2"]: stamp(im, 540, 1220, "NEVER DOUBTED", T - tl.wt("g2b", "never") + 0.1, col=GOLDC, rot=-6, size=90)
        if not loop and T > tl.wt("g2b2", "three") - 0.1: stamp(im, 540, 1220, "3 DAYS IN THE KIT ROOM", T - tl.wt("g2b2", "three") + 0.1, col=RED, rot=-6, size=72)
        if loop:
            d2 = ImageDraw.Draw(im); d2.rounded_rectangle([90, 1160, 990, 1340], 30, fill=(122, 28, 46), outline=GOLDC, width=8)
            shadow_text(d2, (540, 1215), "THE GREAT ESCAPE", F(84), GOLDC); d2.text((540, 1295), "EPISODE 2", font=F(50), fill=WHITE, anchor="mm")
        return im
    def sc_recap(fi, T, loop):
        s, ctx = new_surface(); chalk_bg(ctx)
        im = to_image(s); d = ImageDraw.Draw(im); v = T - SC["recap"]
        d.text((540, 230), "PREVIOUSLY…", font=F(110), fill=(235, 235, 220), anchor="mm")
        rows = [("13. GRIMHOLLOW ROVERS", 10), ("14. HALVERTON ATHLETIC", 9), ("15. CROWNMERE UNITED", 6), ("16. THRONE PARK RANGERS", 6)]
        for j, (nm, pt) in enumerate(rows):
            k = clamp((v - 0.2 - j * 0.15) / 0.25)
            if k <= 0: continue
            y = 430 + j * 120; col = (255, 230, 120) if j == 1 else (235, 235, 220)
            d.text((110 - (1 - k) * 200, y), nm, font=F(56), fill=col, anchor="lm"); d.text((970, y), str(pt), font=F(60), fill=col, anchor="rm")
        if T > tl.wt("g2c", "bottom") - 0.1:
            d.line([(90, 430 + 60), (990, 430 + 60)], fill=(240, 90, 90), width=7); d.text((980, 430 + 32), "DROP ZONE", font=F(36), fill=(240, 90, 90), anchor="rm")
        if T > tl.wt("g2c", "fourteenth") - 0.1:
            k = clamp((T - tl.wt("g2c", "fourteenth") + 0.1) / 0.5); d.arc([80, 550 - 70, 1000, 550 + 70], -90, -90 + int(360 * k), fill=(240, 90, 90), width=9)
        if T > tl.wt("g2c", "real") - 0.15:
            k = pop(T, tl.wt("g2c", "real") - 0.15, 0.35); d.rounded_rectangle([540 - 420 * k, 1000, 540 + 420 * k, 1180], 26, fill=(18, 14, 16), outline=GOLDC, width=8)
            if k > .6: d.text((540, 1090), "EVERY PLAYER = A REAL VIEWER", font=F(60), fill=GOLDC, anchor="mm")
        return im
    def sc_grim(fi, T, loop):
        s, ctx = new_surface(); stadium(ctx, T, 0.5 if T < tl.ST["g2e"] else 1.0)
        if T > tl.wt("g2e", "five") : confetti(ctx, T - tl.ST["g2e"], 50, 5)
        dale(ctx, 200, 2010, 0.95, "angry" if tl.speaking("g2d", T) and T > tl.wt("g2d", "lost") else ("cheer" if T > tl.wt("g2e", "five") else "talk"), tl.talking("D", T), T)
        ron(ctx, 905, 2000, 1.0, tl.talking("R", T), T)
        im = to_image(s); d = ImageDraw.Draw(im)
        if T < tl.ST["g2e"]:
            scoreboard(im, 540, 620, "HAL", 4, "GRI", 7, RED, pop(T, SC["grim"] + 0.2, 0.35)); big_text(d, "VS 13TH GRIMHOLLOW", 380, 70, WHITE, pop(T, SC["grim"] + 0.2))
            if T > tl.wt("g2d", "lost") - 0.1: stamp(im, 540, 960, "LOST", T - tl.wt("g2d", "lost") + 0.1, col=RED, rot=-8, size=150)
        else:
            big_text(d, "THE REMATCH", 380, 84, GOLDC, pop(T, tl.ST["g2e"]))
            scoreboard(im, 540, 620, "HAL", 5, "GRI", 3, GRN, pop(T, tl.wt("g2e", "five") - 0.1, 0.35))
            if T > tl.wt("g2e", "halverton") - 0.1: stamp(im, 540, 960, "REVENGE", T - tl.wt("g2e", "halverton") + 0.1, col=GOLDC, rot=-8, size=140)
        return im
    def sc_safe(fi, T, loop):
        s, ctx = new_surface(); stadium(ctx, T, 1.0); confetti(ctx, T - SC["safe"], 60, 8)
        dale(ctx, 200, 2010, 0.95, "cheer", tl.talking("D", T), T); ron(ctx, 905, 2000, 1.0, tl.talking("R", T), T)
        im = to_image(s); rays(im, 540, 620, T); d = ImageDraw.Draw(im)
        if T < tl.ST["g2f2"]:
            g = 9 + int(21 * ease(clamp((T - tl.wt("g2f", "twenty") + 0.1) / 1.4))) if T > tl.wt("g2f", "twenty") - 0.1 else 9
            shadow_text(d, (540, 430), f"GAME {g}/30", F(110), WHITE, sw=8)
            if T > tl.wt("g2f", "still") - 0.15:
                k = pop(T, tl.wt("g2f", "still") - 0.15, 0.4); d.rounded_rectangle([540 - 400 * k, 560, 540 + 400 * k, 860], 40, fill=(122, 28, 46), outline=GOLDC, width=12)
                if k > .6: shadow_text(d, (540, 650), "STILL IN", F(100), WHITE); shadow_text(d, (540, 780), "TIER 1", F(130), GOLDC)
        else:
            big_text(d, "THE CHAMPIONS", 380, 80, WHITE, pop(T, tl.ST["g2f2"]))
            scoreboard(im, 540, 640, "HAL", 6, "SOV", 3, GRN, pop(T, tl.wt("g2f2", "six") - 0.15, 0.35))
            if T > tl.wt("g2f2", "six") - 0.1: stamp(im, 540, 980, "GIANT KILLERS", T - tl.wt("g2f2", "six") + 0.1, col=GOLDC, rot=-7, size=100)
        return im
    def sc_legend(fi, T, loop):
        s, ctx = new_surface(); ctx.set_source_rgb(*rgb(24, 20, 26)); ctx.paint()
        for px in (120, 960):
            rrect(ctx, px - 55, 300, 110, 1050, 10); g = cairo.LinearGradient(px - 55, 0, px + 55, 0); g.add_color_stop_rgb(0, .72, .7, .66); g.add_color_stop_rgb(.5, .95, .94, .9); g.add_color_stop_rgb(1, .6, .58, .55)
            ctx.set_source(g); ctx.fill()
        ctx.move_to(380, 0); ctx.line_to(700, 0); ctx.line_to(880, 1400); ctx.line_to(200, 1400); ctx.close_path(); ctx.set_source_rgba(1, .93, .6, .18); ctx.fill()
        rrect(ctx, 0, 1350, W, 80, 0); ctx.set_source_rgb(*rgb(60, 50, 40)); ctx.fill()
        dale(ctx, 200, 2010, 0.95, "point" if T > tl.ST["g2i"] else "talk", tl.talking("D", T), T)
        im = to_image(s); rays(im, 540, 700, T, (255, 214, 90, 34)); d = ImageDraw.Draw(im)
        d.text((540, 170), "HALL OF LEGENDS", font=F(96), fill=GOLDC, anchor="mm", stroke_width=6, stroke_fill=INK)
        if T > tl.ST["g2h"] - 0.2:
            k = ease(clamp((T - tl.ST["g2h"] + 0.2) / 0.7)); card(im, 540, int(lerp(1500, 720, k)), 1.55, "MichealOlise", 86, "ST", "LEGEND · S18", T)
        if T > tl.wt("g2h", "sixteen") - 0.1 and T < tl.ST["g2i"] + 0.5:
            k = pop(T, tl.wt("g2h", "sixteen") - 0.1); d.rounded_rectangle([60, 1080, 60 + 420 * min(1, k), 1200], 22, fill=(18, 14, 16), outline=GOLDC, width=6)
            if k > .6: d.text((270, 1140), "16 GOALS", font=F(70), fill=WHITE, anchor="mm")
        if T > tl.wt("g2h", "assists") - 0.15 and T < tl.ST["g2i"] + 0.5:
            k = pop(T, tl.wt("g2h", "assists") - 0.15); d.rounded_rectangle([1020 - 460 * min(1, k), 1080, 1020, 1200], 22, fill=(18, 14, 16), outline=GOLDC, width=6)
            if k > .6: d.text((790, 1140), "#1 ASSISTS", font=F(70), fill=GOLDC, anchor="mm")
        if T > tl.wt("g2i", "legends") - 0.15: stamp(im, 540, 1230, "LEGEND", T - tl.wt("g2i", "legends") + 0.15, col=GOLDC, rot=-6, size=140)
        return im
    def sc_mark(fi, T, loop):
        s, ctx = new_surface(); pitch_bg(ctx, T)
        v = T - SC["mark"]
        for b in range(6):
            u = ((v * 1.3 + b * .37) % 1.0); bx = lerp(200 + b * 140, 540 + math.sin(b) * 120, u); by = lerp(1500, 420, u)
            circle(ctx, bx, by, 22 - 10 * u, rgb(250, 250, 250), 3)
        mini(ctx, 540 + math.sin(T * 5) * 120, 470, 2.6, shirt=rgb(230, 170, 40), num=1, T=T, i=1, run=0.8)
        dale(ctx, 200, 2010, 0.95, "point", tl.talking("D", T), T)
        im = to_image(s); d = ImageDraw.Draw(im)
        n = int(27 * ease(clamp((T - tl.wt("g2i2", "twenty") + 0.1) / 1.2))) if T > tl.wt("g2i2", "twenty") - 0.1 else 0
        panel(d, [160, 820, 920, 1120], out=GOLDC, w=10); d.text((540, 890), "MARK", font=F(70), fill=GOLDC, anchor="mm"); shadow_text(d, (540, 1020), f"{n} SAVES", F(130), WHITE, sw=8)
        if T > tl.wt("g2i2", "most") - 0.1: stamp(im, 600, 1300, "MOST IN THE LEAGUE", T - tl.wt("g2i2", "most") + 0.1, col=GOLDC, rot=-6, size=76)
        return im
    def sc_ethan(fi, T, loop):
        s, ctx = new_surface(); stadium(ctx, T, 0.8)
        u = clamp((T - tl.wt("g2j", "goalkeeper") + 0.2) / 2.0)
        mini(ctx, lerp(540, 820, ease(u)), lerp(900, 1350, ease(u)), lerp(2.2, 3.4, ease(u)), shirt=rgb(40, 160, 90), num=1, T=T, i=2, hair=rgb(150, 100, 50), run=1.0)
        ron(ctx, 160, 2000, 1.0, tl.talking("R", T), T)
        im = to_image(s); d = ImageDraw.Draw(im)
        big_text(d, "TOP SCORER", 330, 110, WHITE, pop(T, SC["ethan"] + 0.2))
        if T > tl.wt("g2j", "ethan") - 0.1:
            k = pop(T, tl.wt("g2j", "ethan") - 0.1); d.rounded_rectangle([540 - 300 * min(1, k), 440, 540 + 300 * min(1, k), 560], 24, fill=(122, 28, 46), outline=GOLDC, width=8)
            if k > .6: d.text((520, 500), "ETHAN", font=F(84), fill=WHITE, anchor="mm"); carrot(d, 700, 500, 0.9)
        if T > tl.wt("g2j", "goalkeeper") - 0.1: stamp(im, 540, 700, "GOALKEEPER", T - tl.wt("g2j", "goalkeeper") + 0.1, col=RED, rot=-7, size=110)
        if T > tl.wt("g2j", "eighteen") - 0.1: shadow_text(d, (540, 880), "18 GOALS", F(int(150 * min(1.1, pop(T, tl.wt("g2j", "eighteen") - 0.1))) + 1), GOLDC, sw=9)
        return im
    def sc_s19(fi, T, loop):
        s, ctx = new_surface(); stadium(ctx, T, 0.4)
        dale(ctx, 200, 2010, 0.95, "shrug" if T < tl.wt("g2k", "panic") else "angry", tl.talking("D", T), T)
        im = to_image(s); d = ImageDraw.Draw(im)
        d.rectangle([0, 160, W, 300], fill=(17, 12, 14, 220)); shadow_text(d, (540, 230), "SEASON 19 · TIER 1", F(84), GOLDC)
        for j, (nm, pt) in enumerate(TABLE19_TOP):
            k = clamp((T - SC["s19"] - 0.2 - j * 0.08) / 0.25)
            if k <= 0: continue
            y = 360 + j * 110; hi = nm.startswith("Halverton")
            d.rounded_rectangle([90 - (1 - k) * 900, y, 990 - (1 - k) * 900, y + 92], 16, fill=(122, 28, 46) if hi else (30, 26, 30), outline=GOLDC if hi else None, width=6 if hi else 0)
            d.text((140 - (1 - k) * 900, y + 46), f"{j + 1}.  {nm.upper()}", font=F(50), fill=(255, 214, 90) if hi else WHITE, anchor="lm")
            d.text((950 - (1 - k) * 900, y + 46), str(pt), font=F(54), fill=WHITE, anchor="rm")
        if T > tl.wt("g2k", "panic") - 0.15: stamp(im, 600, 1060, "DON'T PANIC", T - tl.wt("g2k", "panic") + 0.15, col=RED, rot=-6, size=120)
        return im
    def sc_title(fi, T, loop):
        s, ctx = new_surface(); stadium(ctx, T, 1.0); confetti(ctx, T, 50, 21)
        dale(ctx, 200, 2010, 0.95, "cheer", False, T); ron(ctx, 905, 2000, 1.0, tl.talking("R", T), T)
        im = to_image(s); rays(im, 540, 700, T, (255, 214, 90, 40)); d = ImageDraw.Draw(im)
        k = pop(T, SC["title"] + 0.2, 0.35); shadow_text(d, (540, 560), "THE GREAT", F(int(150 * k) + 1), WHITE, sw=10); shadow_text(d, (540, 740), "ESCAPE", F(int(210 * k) + 1), GOLDC, sw=12)
        if T > tl.wt("g2l", "episode") - 0.1:
            k2 = pop(T, tl.wt("g2l", "episode") - 0.1, 0.3); d.rounded_rectangle([540 - 260 * k2, 880, 540 + 260 * k2, 980], 20, fill=(122, 28, 46), outline=GOLDC, width=6)
            if k2 > .5: d.text((540, 930), "EPISODE 2", font=F(64), fill=WHITE, anchor="mm")
        return im
    FRS = {k: globals()["sc_" + k] for k in ORDER}; LOOPSC = "news"
    SH = [tl.wt("g2b2", "three") - 0.1, tl.wt("g2d", "lost") - 0.1, tl.wt("g2e", "halverton") - 0.1, tl.wt("g2f2", "six") - 0.1, tl.wt("g2i", "legends") - 0.15,
          tl.wt("g2i2", "most") - 0.1, tl.wt("g2j", "goalkeeper") - 0.1, tl.wt("g2k", "panic") - 0.15]
    FOC = {"D": (240, 1500), "R": (860, 1500)}; CAPY = 1640
    FX = [("cheer", 0.2, 0.35), ("whoosh", 0.15, 0.4), ("groan", tl.wt("g2d", "lost"), 0.35), ("fanfare", tl.wt("g2e", "five"), 0.35), ("cheer", tl.wt("g2e", "five"), 0.3),
          ("roll", tl.wt("g2f", "twenty"), 0.3), ("fanfare", tl.wt("g2f", "still"), 0.4), ("cheer", tl.wt("g2f2", "six"), 0.3), ("sparkle", tl.ST["g2h"], 0.4), ("fanfare", tl.wt("g2i", "legends"), 0.35),
          ("ding", tl.wt("g2j", "goalkeeper"), 0.35), ("groan", tl.wt("g2k", "panic"), 0.25), ("sparkle", SC["title"] + 0.2, 0.4), ("fanfare", SC["title"] + 0.2, 0.35)]
    MAXR = ("10500k", "21M")

for k in ORDER[1:]: FX.append(("whoosh", SC[k] - 0.12, 0.32))
for t_ in SH: FX.append(("thump", t_, 0.5))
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
    if a == "info": print(V, round(tl.END, 2), {k: round(v, 2) for k, v in SC.items()})
    elif a == "stills":
        for t in map(float, sys.argv[2:]): frame(int(t * FPS)).save(f"/home/claude/work/{V}_{t:.2f}.jpg", quality=85)
    elif a == "audio":
        last = max(tl.ST[k] + tl.D[k] for k in tl.ST)
        print("LUFS", build_audio(tl, FX, f"mix_{V}.wav", seed=len(V) * 31, song="/home/claude/ha/song_chant.wav", swell=(last + 0.2, tl.END)))
    elif a == "part":
        i, n = int(sys.argv[2]), int(sys.argv[3]); print(render(frame, f"{V}_part{i}.mp4", tl.N * i // n, tl.N * (i + 1) // n, *MAXR))
