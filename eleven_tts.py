"""ElevenLabs-Stimmen für Halverton: Dale = Cedric, Ron = Jim. Erzeugt <name>.wav (44,1 kHz mono, -16 LUFS, Ränder getrimmt)."""
import json, os, subprocess, sys
import numpy as np, soundfile as sf
K = open(os.path.expanduser('~/.config/eleven/key')).read().strip()
VOICES = {
    "D": ("5hwrYfkFdtVsiDRs66iv", {"stability": 0.42, "similarity_boost": 0.8, "style": 0.35, "use_speaker_boost": True}),   # Dale – Cedric M
    "R": ("sQGQZsvZ9uPuxtTy1uNh", {"stability": 0.45, "similarity_boost": 0.8, "style": 0.3, "use_speaker_boost": True}),    # Ron – Jim Cockney
    "C": ("2mltbVQP21Fq8XgIfRQJ", {"stability": 0.4, "similarity_boost": 0.8, "style": 0.35, "use_speaker_boost": True}),    # Chase – Axell
    "B": ("wo6udizrrtpIxWGp2qJk", {"stability": 0.4, "similarity_boost": 0.8, "style": 0.35, "use_speaker_boost": True}),    # Bagel – Northern Terry
    "T": ("JxfH70f7jvYhi0DKD8Xs", {"stability": 0.42, "similarity_boost": 0.8, "style": 0.3, "use_speaker_boost": True}),    # Tay Lissa – Josh Midlands
    "P": ("9rR45HW0vcBmpCbkc4m9", {"stability": 0.45, "similarity_boost": 0.8, "style": 0.3, "use_speaker_boost": True}),    # Stadionsprecher – Nathaniel
    "G": ("kmSVBPu7loj4ayNinwWM", {"stability": 0.4, "similarity_boost": 0.8, "style": 0.35, "use_speaker_boost": True}),    # Mason – Archie
    "M": ("lcMyyd2HUfFzxdCaC4Ta", {"stability": 0.4, "similarity_boost": 0.8, "style": 0.35, "use_speaker_boost": True}),    # Mel – Lucy
}
OUT = os.environ.get("OUT", "/home/claude/ha/ig/")
def tts(name, who, text, prev=None, nxt=None):
    vid, vs = VOICES[who]
    body = {"text": text, "model_id": "eleven_multilingual_v2", "voice_settings": vs}
    if prev: body["previous_text"] = prev
    if nxt: body["next_text"] = nxt
    mp3 = f"{OUT}{name}_el.mp3"
    for attempt in range(3):
        code = subprocess.run(["curl", "-s", "-o", mp3, "-w", "%{http_code}", "-X", "POST", "-H", f"xi-api-key: {K}", "-H", "Content-Type: application/json",
                               f"https://api.elevenlabs.io/v1/text-to-speech/{vid}?output_format=mp3_44100_128", "-d", json.dumps(body)], capture_output=True, text=True).stdout
        if code == "200" and os.path.getsize(mp3) > 2000: break
    else: raise SystemExit(f"TTS fehlgeschlagen: {name} ({code})")
    raw = f"{OUT}{name}_raw.wav"
    subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-i", mp3, "-ac", "1", "-ar", "44100", raw], check=True)
    a, sr = sf.read(raw, dtype="float32"); idx = np.where(np.abs(a) > 0.01)[0]
    a = a[max(0, idx[0] - int(sr * .02)): idx[-1] + int(sr * .06)]; sf.write(raw, a, sr)
    subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-i", raw, "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", "44100", "-ac", "1", f"{OUT}{name}.wav"], check=True)
    return len(a) / sr
def batch(lines):
    """lines: [(name, who, text)] – gibt Dauer je Zeile aus"""
    tot = 0
    for i, (n, w, t) in enumerate(lines):
        prev = lines[i - 1][2] if i and lines[i - 1][1] == w else None; nxt = lines[i + 1][2] if i + 1 < len(lines) and lines[i + 1][1] == w else None
        d = tts(n, w, t, prev, nxt); tot += d; print(n, round(d, 2), flush=True)
    print("gesamt", round(tot, 1))
