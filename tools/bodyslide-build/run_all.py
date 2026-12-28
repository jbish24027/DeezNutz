import sys, os, glob, time, traceback
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import bsbuild as BB

MODS = "C:/1. AUTHORIA/mods/"
JOBS = {
    '3ba': MODS + "Sons Of Skyrim SMP Reborn - 3BA Patch (BodySlide)/CalienteTools/BodySlide",
    'himbo': MODS + "Sons Of Skyrim SMP Reborn - HIMBO Patch (BodySlide)/CalienteTools/BodySlide",
}
which = sys.argv[1:] or list(JOBS)
log = open(os.path.join(HERE, 'run_all.log'), 'w', encoding='utf-8')
def P(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True); log.write(s + '\n'); log.flush()

t0 = time.time(); ok = bad = 0
for key in which:
    root = JOBS[key]; out = os.path.join(HERE, 'out_' + key)
    for osp in sorted(glob.glob(root + "/SliderSets/*.osp")):
        for S in BB.parse_osp(osp):
            try:
                st, nsh = BB.build(S, root + "/ShapeData", out, log=P)
                P('OK  [%s] %-60s %s tri-shapes=%d  moved(w0,w1)=%s' % (key, S['name'], S['outpath'] + '\\' + S['outfile'], nsh, (st.get('0'), st.get('1'))))
                ok += 1
            except Exception as e:
                bad += 1
                P('ERR [%s] %s: %s' % (key, S['name'], e)); P(traceback.format_exc())
P('done ok=%d err=%d in %.0fs' % (ok, bad, time.time() - t0))
