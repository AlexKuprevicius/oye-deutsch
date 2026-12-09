"""Qualitätscheck: Standbilder (Bild bewegt sich kaum) und Sprechpausen finden."""
import sys, subprocess, numpy as np
f = sys.argv[1]; FR = 10
raw = subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-i", f, "-vf", f"fps={FR},scale=108:192,format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
v = np.frombuffer(raw, np.uint8).reshape(-1, 192, 108).astype(np.float32)
# Bewegung ohne Untertitel-Zone (unten) messen
core = v[:, 20:150, :]
d = np.abs(np.diff(core, axis=0)).mean(axis=(1, 2))
still = d < 0.35
runs, start = [], None
for i, s in enumerate(still):
    if s and start is None: start = i
    if (not s or i == len(still) - 1) and start is not None:
        L = (i - start) / FR
        if L >= 0.7: runs.append((start / FR, L))
        start = None
print("STANDBILDER (>=0.7 s):", [(round(a, 1), round(b, 1)) for a, b in runs] or "keine")
a = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-i", f, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
dur = len(a) / 16000
if len(sys.argv) > 2:   # Sprachspur separat (nur Stimme) prüfen
    import soundfile as sf
    vo, sr = sf.read(sys.argv[2]); vo = vo if vo.ndim == 1 else vo.mean(1)
    win = int(sr * .05); e = np.array([np.sqrt(np.mean(vo[i:i + win] ** 2)) for i in range(0, len(vo) - win, win)])
    quiet = e < (np.median(e[e > 0]) * .12)
    gaps, st = [], None
    for i, q in enumerate(quiet):
        if q and st is None: st = i
        if (not q or i == len(quiet) - 1) and st is not None:
            L = (i - st) * .05
            if L >= .45: gaps.append((round(st * .05, 1), round(L, 2)))
            st = None
    print("SPRECHPAUSEN (>=0.45 s):", gaps or "keine")
print("Länge", round(dur, 1), "s")
