import os,struct,json,collections
root=r"C:\1. AUTHORIA"; notes=r"D:\1. MOD STUFF\authoria-repo\notes\visuals-and-performance\expression-strength-global-20261025"
LP=chr(92)*2+chr(63)+chr(92)
G=os.path.join(root,"mods","Authoria - Fix - Expression Strength Global")
union=json.load(open(os.path.join(notes,"union.json")))
rat=collections.Counter(); miss=0; n=0; srcmiss=0
for k,v in union.items():
    b=LP+os.path.join(G,v["rel"]); a=LP+os.path.join(root,"mods",v["mod"],v["rel"])
    if not os.path.exists(b): miss+=1; continue
    if not os.path.exists(a): srcmiss+=1; continue
    a=open(a,"rb").read(); b=open(b,"rb").read(); n+=1
    if len(a)!=len(b): rat["LEN"]+=1; continue
    h=struct.unpack_from("<14I",a,8); V,T,U,nM=h[0],h[1],h[5],h[7]
    off=64+12*V+24*T+8*U
    for i in range(nM):
        nl=struct.unpack_from("<I",a,off)[0]; off+=4; name=a[off:off+nl-1].decode("latin1"); off+=nl
        ma=struct.unpack_from("<f",a,off)[0]; mb=struct.unpack_from("<f",b,off)[0]
        if ma!=mb: rat[round(mb/ma,2) if ma else "zero"]+=1
        off+=4+6*V
print("files",n,"not in global",miss,"source gone",srcmiss); print(rat.most_common(10))
