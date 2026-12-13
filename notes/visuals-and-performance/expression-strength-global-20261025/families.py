import collections,os,struct,hashlib
S=r"C:\Users\User\AppData\Local\Temp\claude\C--Users-User--claude-spares-spare-MK8IcF\19f05e51-ba61-42df-8dc3-92b6a57faf80\scratchpad\expr\winners.txt"
rows=[l.rstrip("\n").split(" | ") for l in open(S)]
def parse(d):
    h=struct.unpack_from("<14I",d,8); V,T,U,nM=h[0],h[1],h[5],h[7]
    verts=struct.unpack_from(f"<{3*V}f",d,64)
    xs=verts[0::3];ys=verts[1::3];zs=verts[2::3]
    bbox=max(max(xs)-min(xs),max(ys)-min(ys),max(zs)-min(zs)) or 1
    off=64+12*V+24*T+8*U; m={}
    for i in range(nM):
        nl=struct.unpack_from("<I",d,off)[0]; off+=4
        name=d[off:off+nl-1].decode("latin1"); off+=nl
        mult=struct.unpack_from("<f",d,off)[0]; off+=4
        dl=struct.unpack_from(f"<{3*V}h",d,off); off+=6*V
        mx=max(abs(x) for x in dl)
        m[name]=(mult,mx, mult*mx/bbox)
    return V,bbox,m
hashes=collections.Counter(); byhash={}
for rel,mod,*_ in rows:
    p=os.path.join(r"C:\1. AUTHORIA\mods",mod,rel)
    d=open(p,"rb").read(); hh=hashlib.md5(d).hexdigest()
    hashes[hh]+=1; byhash.setdefault(hh,(rel,mod,p))
print("unique files:",len(hashes),"of",len(rows))
print("--- top duplicated unique files ---")
for hh,c in hashes.most_common(12):
    rel,mod,p=byhash[hh]; print(f"{c:4d}x  {os.path.basename(rel)}  (first seen in {mod})")
keys=["DialogueHappy","DialogueAnger","DialogueSad","DialogueSurprise","DialogueFear","MoodHappy","MoodAnger","MoodSad","MoodSurprise","CombatAnger","BrowUpLeft","BrowDownLeft","Blink","LookUp","Aah"]
samples={
 "EFA FemaleHead":r"Expressive Facial Animation - Female Edition\meshes\actors\character\character assets\FemaleHead.tri",
 "EFA MaleHead":r"Expressive Facial Animation - Male Edition\meshes\actors\character\character assets\MaleHead.tri",
 "UBE FemaleHead (fixed)":r"Authoria - Fix - UBE Expression Strength\meshes\!UBE\Head\FemaleHead.tri",
}
# add HPH heads + a True Sons/Men of Skyrim head
for rel,mod,*_ in rows:
    b=os.path.basename(rel).lower()
    if b in("femalehead.tri","malehead.tri") and mod in("High Poly Head","True Sons of Skyrim Refined","Men of Skyrim Refined") :
        samples.setdefault(f"{mod} {b} [{rel[-60:]}]",os.path.join(mod,rel))
print("\n--- normalised reach (mult*maxdelta/bbox, x1000) ---")
print(f"{'':38s}"+"".join(f"{k[:9]:>10s}" for k in keys))
for lab,rel in list(samples.items())[:9]:
    V,bbox,m=parse(open(os.path.join(r"C:\1. AUTHORIA\mods",rel),"rb").read())
    print(f"{lab[:38]:38s}"+"".join(f"{(m[k][2]*1000 if k in m else -1):10.1f}" for k in keys), f" V={V}")
