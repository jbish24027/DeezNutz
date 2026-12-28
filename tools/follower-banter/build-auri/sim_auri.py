"""Play Luna's faith through the compiled data the way FB_Controller.psc does (flags each 60 s poll, then the priority list),
and list what Auri says. World state = Devotion's StorageUtil numbers + globals."""
import json,itertools,collections,sys
import opt_pass as o
D=json.load(open('data/talks.json',encoding='utf-8'));FM=D['forms'];T=D['t'];TID=D['tid']
BOS={'living':1,'oldc':0,'exch':2,'bandit':3};BRE={'knight':0,'hidden':1,'green':2}
G=lambda p,f:'__formData|%s|0x%X'%(p,f)
class W:
    def __init__(s,race):
        s.gh=8.0;s.poll=0;s.f=collections.defaultdict(int);s.ft={};s.fq={};s.fc=collections.defaultdict(int);s.pl={};s.wk={}
        s.si={};s.gl={G('Devotion.esp',0x2C5C6):race,G('Devotion.esp',0x499D1):0,G('Devotion.esp',0x945B):0,G('Devotion.esp',0x714EC):0,G('018Auri.esp',0x508FC3):1}
        s.ctx=1;s.race=race;s.party={12};s.extra={};s.log=[]
    def path(s,p):
        if p in BOS: s.si['PDV.Bosmer.SetupComplete']=1;s.gl[G('Devotion.esp',0x499D1)]=BOS[p]
        else: s.si['PDV.Breton.SetupComplete']=1;s.si['PDV.Breton.Tradition']=BRE[p]
    def atom(s,op,a):
        if op==1: return a[0]
        if op==64: return 1
        if op==49: return 0
        if op==48: return s.ev(D['codes'][a[0]])
        if op==50: return float(a[0]==s.ctx and a[1]==0)
        if op==44: return s.f[a[0]]
        if op==45: return s.fc[a[0]]
        if op==46:
            t=s.pl.get(a[0][7:]) if a[0].startswith('played:') else s.ft.get(a[0]); return -1 if t is None else s.gh-t
        if op==65: return s.poll-s.fq[a[0]] if a[0] in s.fq else -1
        if op==66: return float(TID[a[0]] in s.pl)
        if op==47:
            i=TID[a[0]]
            if i in s.pl: return 1
            s.wk.setdefault(i,s.gh); return float(s.gh-s.wk[i]>=240)
        if op==67: return s.si.get(a[0],-1)
        if op==6: return s.gl.get(FM[a[0]],0 if 'Devotion' in FM[a[0]] else -9999)
        if op==43: return float(a[0]=='Devotion.esp')
        if op==20: return float(a[0] in s.party)
        if op==33: return s.gh%24
        if op==16: return 1
        if op==42: return 10
        return s.extra.get(op,0)
    def ev(s,p):
        if not p: return 1
        st=[];pc=0
        while pc<len(p):
            op=p[pc];pc+=1
            if op>=100:
                if op==115:
                    n=p[pc];pc+=1
                    if st[-1]==0: pc+=n
                elif op==116:
                    n=p[pc];pc+=1
                    if st[-1]!=0: st[-1]=1;pc+=n
                elif op==100: st[-1]=float(st[-1]==0)
                elif op==112: c=st.pop();b=st.pop();st[-1]=float(b<=st[-1]<=c)
                elif op==113:
                    n=p[pc];pc+=1;xs=[st.pop() for _ in range(n)];st[-1]=float(st[-1] in xs)
                else:
                    b=st.pop();a=st[-1];st[-1]=float({101:a!=0 and b!=0,102:a!=0 or b!=0,103:a==b,104:a!=b,105:a>=b,106:a<=b,107:a>b,108:a<b,109:a+b,110:a-b,111:a*b}[op])
            else:
                n=1 if op in o.A1 else 2 if op in o.A2 else 2+int(p[pc+1]) if op==50 else 0
                st.append(s.atom(op,p[pc:pc+n]));pc+=n
        return st[-1]
    def setf(s,n,on):
        if on and not s.f[n]: s.ft[n]=s.gh;s.fq[n]=s.poll;s.fc[n]+=1
        s.f[n]=int(on)
    def step(s,talk=True):
        s.poll+=1;s.gh+=1/3.
        for em in(1,0):
            for d in D['flagdefs']:
                if d['ev']!=em or not d['name'].startswith('au_'): continue
                if s.ev(d['set']): s.setf(d['name'],True)
                elif d['clear'] and s.ev(d['clear']) or (not d['clear'] and not em): s.setf(d['name'],False)
        if talk and s.poll%5==0:
            m=sum(1<<x for x in s.party)
            for t in D['meet']:
                if TID[t] in s.pl or T['mask'][t]&m!=T['mask'][t]: continue
                if s.ev(T['gate'][t]): s.say(TID[t]);break
    def say(s,i): s.pl[i]=s.gh;s.log.append(i)
    def run(s,n): 
        for _ in range(n): s.step()
        l,s.log=s.log,[];return l
    def faith(s):
        for c,t in D['ask']['faith']:
            if s.ev(D['codes'][c]): return TID[t]
if __name__=='__main__':
    for race,P in((4,BOS),(2,BRE)):
        for p in P:
            w=W(race);a=w.run(20);w.path(p);b=w.run(300);print('tells by herself',p,a,b,'ask after:',w.faith())
            w=W(race);w.path(p);w.run(2);f=w.faith();w.say(f);w.log=[];print('   asked at the start',f,'then',w.run(60),w.faith())
        for p,q in itertools.permutations(P,2):
            w=W(race);w.path(p);w.run(200);w.path(q);x=w.run(200);w.path(p);y=w.run(200);w.path(q);z=w.run(200);print('%s->%s->back->again'%(p,q),x,y,z)
        for seq in itertools.permutations(P,3):
            w=W(race);w.path(seq[0]);w.run(200);w.path(seq[1]);w.run(200);w.path(seq[2]);print(' ->'.join(seq),w.run(200))
    w=W(4);w.path('living');w.run(200)
    for k,v in(('PDV.Bosmer.Favor.SignalCount',3),('PDV.Bosmer.Favor.SignalCount',6)): w.si[k]=v;print('tier',v,w.run(30))
    print('7 days at Faithful, no god',w.run(560)); w.si['PDV.PatronState']=2;w.gl[G('Devotion.esp',0x945B)]=3;print('patron devoted',w.run(60))
    w.gl[G('Devotion.esp',0x945B)]=0;print('lost all',w.run(130));w.gl[G('Devotion.esp',0x945B)]=3;print('regained',w.run(60))
    w=W(2);w.path('green');w.run(200);w.si['PDV.Breton.DruidicStanding']=20;print('frayed',w.run(30));w.si['PDV.Breton.DruidicStanding']=60;print('healed',w.run(30));w.gl[G('Devotion.esp',0x714EC)]=1;print('druid fork',w.run(30))
    w=W(2);w.path('hidden');w.run(200);w.si['PDV.Breton.WitchcraftExposure']=100;print('exposed',w.run(30))
    w=W(4);w.path('oldc');w.run(200);w.si['PDV.Bosmer.GreenPactPenaltyActive']=1;print('pact broken',w.run(30));w.si['PDV.Bosmer.GreenPactPenaltyActive']=0;w.run(30);w.si['PDV.Bosmer.GreenPactPenaltyActive']=1;print('again',w.run(30))
    w=W(4);w.path('oldc');w.run(200);w.party=set();w.path('living');w.run(400);w.party={12};print('switched while Auri was away',w.run(60))
    w=W(4);w.path('living');w.run(200);w.gl[G('Devotion.esp',0x945B)]=3;w.run(60);w.gl[G('Devotion.esp',0x945B)]=1;print('drop to first step',w.run(60))
    for race,P in((4,BOS),(2,BRE)):     # every ordinary talk of a road must be reachable (gate true in some hour/place)
        for p in P:
            w=W(race);w.path(p);w.run(300);w.si.update({'PDV.Bosmer.Favor.SignalCount':9,'PDV.Breton.KnightlyVowCount':9,'PDV.Breton.HiddenArtCount':9,'PDV.Breton.GreenWayCount':9});w.run(800);w.party=set(range(10))|{12};seen=set()
            for h in range(0,24*8):
                w.poll+=1;w.gh+=1
                for i,x in enumerate(TID):
                    if x[:2]=='AU' and x not in w.pl and w.ev(T['gate'][i]): seen.add(x)
                for x in list(seen): w.pl.setdefault(x,w.gh)
            print(p,'reachable talks',len(w.pl))
    w=W(0);print('no path race',w.run(60))
