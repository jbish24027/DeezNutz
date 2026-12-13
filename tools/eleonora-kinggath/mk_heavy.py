import os
H = os.path.dirname(os.path.abspath(__file__))
s = open(os.path.join(H, "make_voice.py"), encoding="utf-8-sig").read()
def rep(a, b):
    global s
    assert a in s, a; s = s.replace(a, b)
rep('ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(), 0x00004000)\ntorch.set_num_threads(4)',
    'torch.set_num_threads(6)   # HEAVY MODE (user asked 2026-11-11): normal priority, no rests, 3 parallel shards')
rep('BATCH, REST_LINE, REST_BATCH = 50, 0.1, 15', 'BATCH, REST_LINE, REST_BATCH = 10**9, 0, 0')
rep('MAX = int(sys.argv[1]) if len(sys.argv) > 1 else 0', 'MAX = 0; SH, NSH = int(sys.argv[1]), int(sys.argv[2])')
rep('man_path = os.path.join(OUT, "manifest.json")',
    'done_main = {m["number"] for m in json.load(open(os.path.join(OUT, "manifest.json"), encoding="utf-8"))}\n'
    'lines = [e for e in lines if e["number"] % NSH == SH and e["number"] not in done_main]\n'
    'man_path = os.path.join(OUT, "manifest.part%d.json" % SH)')
open(os.path.join(H, "make_voice_heavy.py"), "w", encoding="utf-8").write(s)
