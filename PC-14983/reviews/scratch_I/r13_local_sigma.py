import sys,time,pickle
from local import *
from r12_local import make
def hidden(S,Ji,x1,x2,y1,z1,mu,delta=mpf(0),itmax=60,tol=mpf(10)**(-20),tmax=40):
    t0=time.time();best=None
    X=S.xs; ix={n:i for i,n in enumerate(names)}
    for k in range(itmax):
        F=Field(S,mu)
        un={a:sepy(F,a,0) for a in names}; st={a:sepy(F,a,1) for a in names}
        if None in list(un.values())+list(st.values()): return None,F,('sep lost',[a for a in names if un[a] is None or st[a] is None])
        def passs(a,yv,b):
            for t in F.follow((mpf(float(X[ix[a]])),yv),1,2):
                if t[0]==b: return t[1]
            return None
        yb=passs('S2J',st['S2J']-x1,'JI'); yc=passs('JI',st['JI']+x2,'IS1'); yf=passs('MI',st['MI']-y1,'IS2'); yh=passs('S1J',st['S1J']+z1,'JN')
        if None in (yb,yc,yf,yh): return None,F,('passage lost',[v is None for v in (yb,yc,yf,yh)])
        D=(un['JI']-yb,yc-un['IS1'],un['IS2']-yf,yh-un['JN'])
        b={'S2J':-x1,'JI':D[0]+x2,'IS1':-D[1]+delta,'S1M':mpf(0),'MI':-y1,'IS2':D[2],'S1J':z1,'JN':-D[3],'NS2':mpf(0)}
        r=[un[a]-st[a]-b[a] for a in names]; m=max(abs(v) for v in r)
        if best is None or m<best[0]: best=(m,mu,F,D)
        if m<tol or time.time()-t0>tmax: break
        mu=[mu[i]-mp.fsum(mpf(float(Ji[i][j]))*r[j] for j in range(9)) for i in range(9)]
    return best[1],best[2],(mp.nstr(best[0],2),[mp.nstr(v,3) for v in best[3]])
def report(S,F,l=(3,1,4),nc=20):
    ex={n:F.expo(n) for n in S.Z0}; lg=ex['S2']*ex['S1']*ex['M'];lgp=ex['S2']*ex['S1']*ex['N']
    print(' lam(gamma)=%.5f lam(gamma\')=%.5f phi=%.5f'%(lg,lgp,mp.log(lg)/abs(mp.log(lgp))))
    E={}
    for t in F.orbit('S2','u',-1,3): E.setdefault(t[0],t[1])
    lev=lambda li,t: float(li*mp.log(1/abs(t))) if t!=0 else float('inf')
    for nm,a in (('w',('I','u',-1)),('w2',('I','u',1)),("w'",('J','s',1)),("w'2",('J','s',-1))):
        s=[]
        for (q,yv,t) in F.orbit(*a,nc):
            if q in ('S2J','JI','IS1'): s.append('%s:%s%.1f'%(q,'int' if yv<E[q] else "INT'",lev(l[{'S2J':0,'JI':1,'IS1':2}[q]],yv-E[q])))
            else: s.append(q)
        print('  ',nm,'end',F.end,' '.join(s))
if __name__=='__main__':
    d=float(sys.argv[1]);eps=float(sys.argv[2]);eta=mpf(sys.argv[3]); t0=time.time()
    S,lp,lq=make(d,eps); dd,ee,mu,J=pickle.load(open('Tprime_%g_%g.pkl'%(d,eps),'rb')); mu=[mpf(m) for m in mu]; Ji=np.linalg.inv(J)
    l=(mpf(3),mpf(1),mpf(4)); sc=mpf(eps)
    x1,x2,y1,z1=[sc*t for t in (mp.exp(-eta/l[0]),mp.exp(-eta/l[1]),mp.exp(-eta/2/l[1]),mp.exp(-eta/2/l[0]))]
    m1,F,msg=hidden(S,Ji,x1,x2,y1,z1,mu); print('eta',float(eta),'x1,x2,y1,z1',[mp.nstr(v,3) for v in (x1,x2,y1,z1)],msg,'%.1fs'%(time.time()-t0))
    if m1: report(S,F); pickle.dump((d,eps,float(eta),[str(m) for m in m1],J),open('Sigma_%g_%g.pkl'%(d,eps),'wb'))
