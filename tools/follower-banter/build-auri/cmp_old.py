"""Old talks must mean exactly the same: inline every program (codes, forms by name, played by id) and compare."""
import json,sys
import opt_pass as o
def load(p): return json.load(open(p,encoding='utf-8'))
FA={2:[0],3:[0],4:[0],5:[0],6:[0],7:[1],8:[1],10:[0],11:[0],12:[0],13:[0],14:[0],17:[0],18:[0],19:[0],21:[0],22:[0],23:[1],24:[1],31:[0],52:[1],57:[0],58:[0],59:[0],63:[0],68:[0]}
ACT=(7,8,9,23,24,25,26,51,52,53,54,55,60)
def mk(d):
    memo={}
    def code(i):
        if i not in memo: memo[i]='?'; memo[i]=norm(d['codes'][i])
        return memo[i]
    def norm(p):
        if not p: return p
        out=[];pc=0
        while pc<len(p):
            op=p[pc];pc+=1
            if op>=100:
                out.append(op)
                if op in(113,115,116): out.append(p[pc] if op==113 else 'J');pc+=1
                continue
            n=1 if op in o.A1 else 2 if op in o.A2 else 2+int(p[pc+1]) if op==50 else 0
            a=list(p[pc:pc+n]);pc+=n
            for k in FA.get(op,[]): a[k]=d['forms'][a[k]]
            if op in ACT and isinstance(a[0],int) and a[0]>=1000: a[0]=d['forms'][a[0]-1000]
            if op==50: a=a[:2]+[d['forms'][x] if isinstance(x,int) else x for x in a[2:]]
            if op in(47,66): a=[d['tid'][a[0]]]
            if op==48: a=[code(a[0])]
            out.append([op]+a)
        return out
    return norm
A,B=load('../build/data/talks.json'),load('data/talks.json');na,nb=mk(A),mk(B);n=len(A['tid']);bad=[]
assert B['tid'][:n]==A['tid'],'order'
for k in('gate','ev'):
    bad+=[(k,A['tid'][i]) for i in range(n) if na(A['t'][k][i])!=nb(B['t'][k][i])]
for k in('mask','trig','after','bark','i'): bad+=[(k,A['tid'][i]) for i in range(n) if A['t'][k][i]!=B['t'][k][i]]
bad+=[('scene',A['tid'][i]) for i in range(n) if A['forms'][A['t']['scene'][i]]!=B['forms'][B['t']['scene'][i]]]
bad+=[('luna',A['tid'][i]) for i in range(n) if [[x[0],A['forms'][x[1]],x[2]] for x in A['t']['luna'][i]]!=[[x[0],B['forms'][x[1]],x[2]] for x in B['t']['luna'][i]]]
print('old talks',n,'new',len(B['tid'])-n,'differences',len(bad),bad[:10])
print('quiet same',[na(x) for x in A['quiet']]==[nb(x) for x in B['quiet']])
fa={f['name']+str(i):(na(f['set']),na(f['clear']),f['k']) for i,f in enumerate(A['flagdefs'])}
la=[(f['name'],na(f['set']),na(f['clear']),f['k']) for f in A['flagdefs']];lb=[(f['name'],nb(f['set']),nb(f['clear']),f['k']) for f in B['flagdefs'] if not f['name'].startswith('au_')]
print('old flags same',la==lb,len(la),'auri flags',len(B['flagdefs'])-len(lb))
print('free same',all(na(A['free'][w]['following'])==nb(B['free'][w]['following']) and [na(x) for x in A['free'][w]['busy']]==[nb(x) for x in B['free'][w]['busy']] for w in A['free']))
print('meet old kept',[A['tid'][i] for i in A['meet']]==[B['tid'][i] for i in B['meet'] if i<n],'new meet',[B['tid'][i] for i in B['meet'] if i>=n])
print('faith',[(B['codes'][c],B['tid'][t]) for c,t in B['ask']['faith']][:2])
for k in A:
    if k not in('t','tid','codes','forms','quiet','flagdefs','free','meet','datahash','ntalks','buckets','evp','qx') and A[k]!=B.get(k): print('other key differs',k,str(A[k])[:150],'|',str(B.get(k))[:200])
