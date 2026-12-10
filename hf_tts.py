import sys, os; sys.path.insert(0, "/home/claude/ha"); os.environ.setdefault("OUT", "/home/claude/ha/hf/")
os.makedirs(os.environ["OUT"], exist_ok=True)
import eleven_tts as E; E.OUT = os.environ["OUT"]
from hf_lines import L_HF, EXTRA_VOICES
for k, v in EXTRA_VOICES.items(): E.VOICES[k] = (v, {"stability": 0.35, "similarity_boost": 0.8, "style": 0.55, "use_speaker_boost": True})
only = sys.argv[1:]
E.batch([(n, w, sp or t) for n, w, t, sp in L_HF if not only or n in only])
