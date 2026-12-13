"""Builds make_voice_heavy.py + merge_manifest.py for Word Travels from the KingGath heavy-mode scripts (output folder changed)."""
import os, re
H = os.path.dirname(os.path.abspath(__file__))
K = os.path.join(H, "..", "eleonora-kinggath")
OUT = "C:/1. AUTHORIA/Notes and Files/ELEONORA LINES/14 - WORD TRAVELS"
os.makedirs(os.path.join(OUT, "other takes"), exist_ok=True)
mp = os.path.join(OUT, "manifest.json")
if not os.path.exists(mp):
    open(mp, "w", encoding="utf-8").write("[]")
for name in ("make_voice_heavy.py", "merge_manifest.py"):
    s = open(os.path.join(K, name), encoding="utf-8-sig").read()
    s, n = re.subn(r'OUT = r"[^"]+"', lambda m: 'OUT = "%s"' % OUT, s)
    assert n == 1, name
    open(os.path.join(H, name), "w", encoding="utf-8").write(s)
    print(name, "ok")
