"""Compare one source tree with its backup copy by size + checksum; append good rows to checksums.csv."""
import os, sys, csv, hashlib
from concurrent.futures import ThreadPoolExecutor

SRC, DST, CHECKS, DEST = sys.argv[1:5]

def lp(p):
    return p if p.startswith("\\\\?\\") else "\\\\?\\" + p

def h(path):
    x = hashlib.blake2b(digest_size=16)
    with open(lp(path), "rb") as f:
        while True:
            b = f.read(4 * 1024 * 1024)
            if not b:
                break
            x.update(b)
    return x.hexdigest()

def rels(top):
    out = {}
    base = lp(top)
    for dp, dn, fn in os.walk(base):
        for n in fn:
            p = os.path.join(dp, n)
            out[p[len(base) + 1:]] = os.path.getsize(p)
    return out

s = rels(SRC)
d = rels(DST)
only_src = sorted(set(s) - set(d))
only_dst = sorted(set(d) - set(s))
size_diff = [r for r in s if r in d and s[r] != d[r]]
both = [r for r in s if r in d and s[r] == d[r]]

def chk(r):
    a = h(os.path.join(SRC, r)); b = h(os.path.join(DST, r))
    return r, a == b, b

bad = []
with open(CHECKS, "a", newline="", encoding="utf-8-sig") as cf:
    cw = csv.writer(cf)
    with ThreadPoolExecutor(max_workers=6) as ex:
        for r, ok, hx in ex.map(chk, both, chunksize=64):
            if ok:
                cw.writerow([os.path.join(DST, r)[len(DEST) + 1:], s[r], hx, os.path.join(SRC, r)])
            else:
                bad.append(r)
print(f"source files {len(s)}, backup files {len(d)}")
print(f"identical by checksum: {len(both) - len(bad)}  ({sum(s[r] for r in both) / 1024**3:.2f} GB)")
print(f"only in source: {len(only_src)} | only in backup: {len(only_dst)} | size differs: {len(size_diff)} | checksum differs: {len(bad)}")
for r in (only_src + size_diff + bad)[:15]:
    print("   problem:", r)
