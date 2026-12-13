"""2026-10-25: batch 3BA + UBE conversion of every women's Northern Folk dress mesh the CNF distribution assigns
(_tools/coat-smp/designs/cnf_women_meshes.json, Hardanger black excluded - done 23 Oct). Output: stage-women/meshes/...
(3BA, BODYTRI 'clothes\\...\\<stem>.tri') and stage-women/meshes/!UBE/... (UBE, BODYTRI '!UBE\\clothes\\...').
usage: python -I convert_women_batch.py [first-substring]"""
import os, sys, json, time, traceback
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import convert_f3ba, convert_ube
CNF = r"C:\1. AUTHORIA\mods\Clothes of the Northern Folk\meshes"
OUT = os.path.join(HERE, 'stage-women', 'meshes')
L = json.load(open(r"C:\1. AUTHORIA\_tools\coat-smp\designs\cnf_women_meshes.json"))
first = sys.argv[1] if len(sys.argv) > 1 else 'Bunad_Valdres_forest'
L = sorted(L, key=lambda b: (first.lower() not in b.lower(), b))
os.makedirs(OUT, exist_ok=True)
log = open(os.path.join(HERE, 'stage-women', 'convert.log'), 'a', encoding='utf-8')


def P(*a):
    s = ' '.join(str(x) for x in a); print(s); log.write(s + '\n'); log.flush()


ok = bad = 0
for base in L:
    if 'Viking_Hardanger_black_f' in base: continue
    rel_dir = os.path.dirname(base); stem = os.path.basename(base)
    src = os.path.join(CNF, base + '_1.nif')
    d3 = os.path.join(OUT, rel_dir); du = os.path.join(OUT, '!UBE', rel_dir)
    if os.path.exists(os.path.join(du, stem + '_1.nif')): P('skip (done)', base); ok += 1; continue
    t = time.time(); P('==', base)
    try:
        convert_f3ba.main(src, d3, rel_dir + '\\' + stem + '.tri', 'f3ba', log=P)
        convert_ube.main(os.path.join(d3, stem + '_1.nif'), du, '!UBE\\' + rel_dir + '\\' + stem + '.tri', log=P)
        ok += 1; P('   done in %.0fs' % (time.time() - t))
    except Exception:
        bad += 1; P('   FAILED', base); P(traceback.format_exc())
P('TOTAL ok', ok, 'failed', bad)
