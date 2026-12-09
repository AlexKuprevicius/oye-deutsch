"""Eigene Halverton-Hintergrundmusik (selbst erzeugt, keine fremden Songs) + Unterlegen mit Ducking unter Dale."""
import numpy as np, soundfile as sf
SR = 44100
def _env(n, a=.005, r=.2):
    t = np.arange(n) / SR; return np.minimum(1, t / a) * np.exp(-t / r)
def _saw(f, n, ph=0):
    t = np.arange(n) / SR; return 2 * ((t * f + ph) % 1) - 1
def _lp(x, a):   # einfacher Tiefpass
    y = np.empty_like(x); s = 0.0
    for i in range(len(x)): s += a * (x[i] - s); y[i] = s
    return y
def make(dur, bpm=112, seed=1):
    rng = np.random.default_rng(seed); n = int(dur * SR); out = np.zeros(n + SR, np.float32)
    beat = 60 / bpm; step = beat / 2; hz = lambda m: 440 * 2 ** ((m - 69) / 12)
    CH = [[48, 55, 64, 67], [43, 55, 62, 67], [45, 52, 60, 64], [41, 53, 60, 65]]   # C G Am F
    MEL = [76, 79, 81, 79, 76, -1, 74, 76, 72, -1, 74, 76, 79, -1, 76, -1, 74, 72, 74, 76, 72, -1, 69, 72, 71, 72, 74, -1, 72, -1, -1, -1]
    k = 0; t = 0.0
    kick = np.sin(2 * np.pi * np.cumsum(np.linspace(120, 45, int(.18 * SR))) / SR) * _env(int(.18 * SR), .002, .09)
    hat = rng.uniform(-1, 1, int(.05 * SR)) * _env(int(.05 * SR), .001, .012); hat = hat - _lp(hat, .3)
    clap = rng.uniform(-1, 1, int(.14 * SR)) * _env(int(.14 * SR), .002, .04); clap = clap - _lp(clap, .08)
    while t < dur:
        i = int(t * SR); bar = (k // 8) % 4; pos = k % 8
        def add(sig, g):
            j = min(len(out), i + len(sig)); out[i:j] += sig[:j - i] * g
        if pos in (0, 4): add(kick, .55)
        if pos in (2, 6): add(clap, .22)
        add(hat, .09 if pos % 2 else .05)
        if pos in (0, 3, 4, 6):   # Bass
            nn = int(step * 1.8 * SR); add(np.tanh(2 * _saw(hz(CH[bar][0] - 12), nn)) * _env(nn, .005, .25), .16)
        if pos == 0:   # Akkord-Pad über den ganzen Takt
            nn = int(beat * 4 * SR); pad = sum(_saw(hz(m), nn, .1 * q) for q, m in enumerate(CH[bar][1:])) / 3
            pad = _lp(pad.astype(np.float64), .06).astype(np.float32) * np.minimum(1, np.arange(nn) / (SR * .08)) * np.exp(-np.arange(nn) / (SR * 3))
            add(pad, .11)
        m = MEL[k % 32]
        if m > 0:   # Zupf-Melodie
            nn = int(step * 1.6 * SR); tt = np.arange(nn) / SR
            pl = (np.sin(2 * np.pi * hz(m) * tt) + .3 * np.sin(4 * np.pi * hz(m) * tt)) * _env(nn, .003, .18); add(pl, .08)
        k += 1; t += step
    out = out[:n]; out /= max(1e-6, np.abs(out).max()); return out * .9
def underlay(mix_path, vo_intervals, level_db=-19, duck_db=-8, out_path=None, seed=1):
    """Musik unter eine fertige Mischung legen; unter Sprache um duck_db leiser."""
    import pyloudnorm as pln
    from pedalboard import Pedalboard, Limiter
    y, sr = sf.read(mix_path, dtype='float32')
    if y.ndim > 1: y = y.mean(1)
    mus = make(len(y) / sr + .5, seed=seed)[:len(y)]
    ml = pln.Meter(sr).integrated_loudness(mus); mus = mus * 10 ** ((level_db - ml) / 20)
    g = np.ones(len(y), np.float32)
    for a, b in vo_intervals: g[int(a * sr):int(b * sr)] = 10 ** (duck_db / 20)
    sm = int(sr * .25); g = np.convolve(g, np.ones(sm) / sm, mode='same')
    fade = np.minimum(1, np.arange(len(y)) / (sr * .3)) * np.minimum(1, (len(y) - np.arange(len(y))) / (sr * .8))
    z = y + mus * g * fade
    l = pln.Meter(sr).integrated_loudness(z); z = pln.normalize.loudness(z, l, -14.0)
    z = Pedalboard([Limiter(threshold_db=-1.5, release_ms=80)])(z[None, :].astype(np.float32), sr)[0]
    z *= 10 ** ((-14 - pln.Meter(sr).integrated_loudness(z)) / 20)
    sf.write(out_path or mix_path, z, sr); return round(pln.Meter(sr).integrated_loudness(z), 1)
if __name__ == "__main__":
    sf.write("/home/claude/ha/music_test.wav", make(16), SR)
