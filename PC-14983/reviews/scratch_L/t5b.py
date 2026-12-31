# R13: model test of Proposition 6 (sides, sign of eps, densities); light version
import sys, math, copy, time
import t4_model as T4
from t4_model import *
l=[mpf(q) for q in sys.argv[1].split(',')]; eta=float(sys.argv[2]); seed=int(sys.argv[3]); dps=int(sys.argv[4]); N=int(sys.argv[5])
mp.dps=dps
m0=Model(l,delta=0.004,seed=seed); setup(m0,eta)
lg=m0.lam['S1']*m0.lam['S2']*m0.lam['M']; lgp=m0.lam['S1']*m0.lam['S2']*m0.lam["M'"]
print('ln lam(gamma)=%.4f'%float(log(lg)),"|ln lam(gamma')|=%.4f"%float(-log(lgp)),'phi=%.4f'%float(-log(lg)/log(lgp)))
lo=math.log(2.3*eta/float(min(l))); hi=math.log(dps*2.3*0.6)
t0=time.time()
for sg in (1,-1):
    rows=[]
    for k in range(N+1):
        u=lo+(hi-lo)*k/N; eps=exp(-mpf(math.exp(u)))
        m=copy.copy(m0); m.b=dict(m0.b); m.b[("I'",'I')]=m0.b[("I'",'I')]+sg*eps
        def fol(gen,first,good):
            n=0; out=None; st=0
            return n
        # w forward
        a=('I','S1'); c=m.b[a]; nt=0; exitw=None
        for _ in range(60):
            if abs(c)<mpf(10)**(-dps*0.9): exitw='precision'; break
            r=m.step(a,c)
            if r[0]!='on': exitw=r; break
            if a==('I','S1'):
                if r[1]==('S1','M'): nt+=1
                else: exitw='passes to '+r[1][1]; break
            a,c=r[1],r[2]
        a=('S2',"I'"); rr=-m.b[a]; ntp=0; exitp=None
        for _ in range(60):
            if abs(rr)<mpf(10)**(-dps*0.9): exitp='precision'; break
            q=m.back(a,rr)
            if q[0]!='on': exitp=q; break
            if a==('S2',"I'"):
                if q[1]==("M'",'S2'): ntp+=1
                else: exitp='passes to '+q[1][0]; break
            a,rr=q[1],q[3]
        # outgoing separatrix of S2
        a=('S2',"I'"); c=m.b[a]; sd=[]
        for _ in range(24):
            if abs(c)<mpf(10)**(-dps*0.9): break
            r=m.step(a,c)
            if r[0]!='on': sd.append(str(r)); break
            if a==('I','S1'): sd.append('+' if r[1]==('S1','M') else '-')
            a,c=r[1],r[2]
        rows.append((round(u,3),nt,exitw,ntp,exitp,''.join(sd)))
        if time.time()-t0>52: break
    print('sign of eps:',sg)
    last=None
    for r in rows:
        if last is None or r[1:]!=last[1:]: print('   ',r)
        last=r
