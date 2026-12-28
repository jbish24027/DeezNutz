"""Convert built Reborn 3BA meshes (bsb/out_3ba) to the !UBE lane. usage: python -I run_ube.py [substring of 'Folder\\File' to limit]"""
import os, sys, glob, time, traceback
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
SP = r"C:\Users\User\AppData\Local\Temp\claude\C--Users-User--claude-spares-spare-JUb0aT\19ec7e77-fc7c-4d19-8dfd-10b9d76764b9\scratchpad\bsb"
sys.path.insert(0, HERE)
import nifbin as N
import convert_ube_smp as CS

SRC = os.path.join(SP, 'out_3ba', 'Meshes')
OUT = os.path.join(SP, 'out_ube', 'meshes', '!UBE')
only = sys.argv[1].lower() if len(sys.argv) > 1 else ''
log = open(os.path.join(SP, 'run_ube.log'), 'a', encoding='utf-8')


def P(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True); log.write(s + '\n'); log.flush()


def hdt_of(path):
    b = open(path, 'rb').read(); h = N.parse_header(b)
    for t, o, s in h['blocks']:
        if t == 'NiStringExtraData':
            a, v = np.frombuffer(b, '<i4', 2, o)
            if h['strings'][a].startswith('HDT'): return h['strings'][v]
    return ''


ok = bad = 0
for f in sorted(glob.glob(SRC + '/**/*_1.nif', recursive=True)):
    rel = os.path.relpath(f, SRC)                           # NordWar\SonsOfSkyrim\Whiterun\ArmorF_1.nif
    stem = os.path.basename(rel)[:-6]
    if only and only not in rel.lower(): continue
    rdir = os.path.dirname(rel)
    od = os.path.join(OUT, rdir)
    if os.path.exists(os.path.join(od, stem + '_1.nif')):
        P('skip (done)', rel); ok += 1; continue
    t = time.time(); P('==', rel)
    try:
        CS.main(f, od, '!UBE\\' + rdir + '\\' + stem + '.tri', hdt_of(f), log=P)
        ok += 1; P('   done in %.0fs' % (time.time() - t))
    except Exception:
        bad += 1; P('   FAILED', rel); P(traceback.format_exc())
P('TOTAL ok', ok, 'failed', bad)
