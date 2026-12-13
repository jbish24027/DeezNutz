import os, struct, re, collections, json
root = r"C:\1. AUTHORIA"
skip = re.compile(r"(facegenmorphs|chargen|body|hands|feet|armor|collision|1stperson)", re.I)
# index all tri files per mod once
mod_tris={}
for m in os.listdir(os.path.join(root,"mods")):
    md=os.path.join(root,"mods",m)
    if not os.path.isdir(md): continue
    lst=[]
    for dp,dn,fn in os.walk(md):
        for f in fn:
            if f.lower().endswith(".tri"):
                rel=os.path.relpath(os.path.join(dp,f),md)
                if not skip.search(rel): lst.append(rel)
    if lst: mod_tris[m]=lst
def is_expr(p):
    d=open(p,"rb").read()
    if d[:8]!=b"FRTRI003": return False
    h=struct.unpack_from("<14I",d,8); V,T,U,nM=h[0],h[1],h[5],h[7]
    off=64+12*V+24*T+8*U
    try:
        for i in range(nM):
            nl=struct.unpack_from("<I",d,off)[0]; off+=4
            name=d[off:off+nl-1].decode("latin1"); off+=nl+4+6*V
            if name.startswith(("Dialogue","Mood","Combat")): return True
    except Exception: return False
    return False
cache={}
winners={}  # rel_lower -> {profile: (mod, rel)}
for prof in os.listdir(os.path.join(root,"profiles")):
    ml=os.path.join(root,"profiles",prof,"modlist.txt")
    if not os.path.isfile(ml): continue
    enabled=[l[1:].rstrip("\r\n") for l in open(ml,encoding="utf-8-sig") if l.startswith("+")]
    seen={}
    for m in enabled:  # top = highest priority
        for rel in mod_tris.get(m,[]):
            k=rel.lower()
            if k not in seen: seen[k]=(m,rel)
    for k,(m,rel) in seen.items():
        p=os.path.join(root,"mods",m,rel)
        if p not in cache: cache[p]=is_expr(p)
        if cache[p]: winners.setdefault(k,{})[prof]=(m,rel)
conf=0; union={}
for k,d in winners.items():
    mods=set(v[0] for v in d.values())
    if len(mods)>1:
        conf+=1; print("CONFLICT",k,{p:v[0] for p,v in d.items()})
    # pick the DEEZ CS NUTZ - PICTA winner if present, else DEEEZ NUTTZZZ, else any
    for pref in ("DEEZ CS NUTZ - PICTA","DEEEZ NUTTZZZ"):
        if pref in d: union[k]=d[pref]; break
    else: union[k]=next(iter(d.values()))
print("paths:",len(winners),"conflicting across profiles:",conf)
json.dump({k:{"mod":v[0],"rel":v[1]} for k,v in union.items()},open(os.path.join(os.path.dirname(__file__),"union.json"),"w"),indent=1)
