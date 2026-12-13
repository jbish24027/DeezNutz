"""Builds make_voice.py for the Skills of the Wild lines from the Hjertesten script (paths + gentle rests changed)."""
import os, re
here = os.path.dirname(os.path.abspath(__file__))
s = open(os.path.join(here, "..", "eleonora-hjertesten", "make_voice.py"), encoding="utf-8-sig").read()
s = s.replace('T = "C:/1. AUTHORIA/_staging/omnivoice-test-20261017/reference"',
              'T = "D:/1. MOD STUFF/authoria-repo/tools/eleonora-voice-refs"')
new = 'OUT = "C:/1. AUTHORIA/Notes and Files/ELEONORA LINES/13 - SKILLS OF THE WILD"'
s = re.sub(r'OUT = r"[^"]+"', lambda m: new, s)
s = s.replace("BATCH, REST_LINE, REST_BATCH = 50, 0.1, 15", "BATCH, REST_LINE, REST_BATCH = 25, 2, 45")
open(os.path.join(here, "make_voice.py"), "w", encoding="utf-8").write(s)
print([l for l in s.splitlines() if l.startswith(("T =", "OUT =", "BATCH"))])
