import sys, os; sys.path.insert(0, "/home/claude/ha"); os.environ.setdefault("OUT", "/home/claude/ha/cd/")
os.makedirs(os.environ["OUT"], exist_ok=True)
import eleven_tts as E
from cd_lines import L_CD, EXTRA_VOICES
for k, v in EXTRA_VOICES.items(): E.VOICES[k] = (v, {"stability": 0.38, "similarity_boost": 0.8, "style": 0.4, "use_speaker_boost": True})
E.OUT = os.environ["OUT"]
only = sys.argv[1:]
E.batch([(n, w, sp or t) for n, w, t, sp in L_CD if not only or n in only])
