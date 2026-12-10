import sys, os; sys.path.insert(0, "/home/claude/ha"); os.environ.setdefault("OUT", "/home/claude/ha/ig7/")
os.makedirs(os.environ["OUT"], exist_ok=True)
import eleven_tts as E; E.OUT = os.environ["OUT"]
from ig7_lines import R
for k, L in R.items(): E.batch([(n, w, sp or t) for n, w, t, sp in L])
