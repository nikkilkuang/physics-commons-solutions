import sys, time
from hpdd import *
def solve_gaps(P,Q,Ji,b,mu,tol=1e-6,it=60,verbose=False):
    for k in range(it):
        g=gaps(Field(P,Q,mu)); r=[g[i]-b[i] for i in range(9)]
        m=max(abs(v) for v in r)
        if verbose: print('   gapit',k,mp.nstr(m,3))
        if m<tol: return mu
        mu=[mu[i]-mp.fsum(Ji[i][j]*r[j] for j in range(9)) for i in range(9)]
    return mu
def hidden(P,Q,Ji,x1,x2,y1,z1,mu,itmax=80,tol=mpf(10)**(-29),verbose=False,expo=None):
    """conditions of Prop. 5 (1), D-terms evaluated by following the orbits"""
    hist=[]
    for k in range(itmax):
        F=Field(P,Q,mu)
        un={a:sepy(F,a,0) for a in names}; st={a:sepy(F,a,1) for a in names}
        if any(v is None for v in list(un.values())+list(st.values())): return None,F,'separatrix lost'
        # pass I' from S2: orbit starting on section S2J at y(J)-x1
        def passs(a,yv,b):
            r=F.follow((mpf(ARR[a][0]),yv),1,2); 
            for t in r:
                if t[0]==b: return t[1]
            return None
        # D-values measured on the next section relative to the separatrix of the saddle
        yb=passs('S2J',st['S2J']-x1,'JI')            # position on JI of the orbit at distance x1 from J-stable
        yc=passs('JI',st['JI']+x2,'IS1')
        yf=passs('MI',st['MI']-y1,'IS2')
        yh=passs('S1J',st['S1J']+z1,'JN')
        if None in (yb,yc,yf,yh): return None,F,('passage lost',[v is None for v in (yb,yc,yf,yh)])
        DJ=un['JI']-yb; DI=yc-un['IS1']; DIo=un['IS2']-yf; DJo=yh-un['JN']
        b={'S2J':-x1,'JI':DJ+x2,'IS1':-DI,'S1M':mpf(0),'MI':-y1,'IS2':DIo,'S1J':z1,'JN':-DJo,'NS2':mpf(0)}
        r=[un[a]-st[a]-b[a] for a in names]; m=max(abs(v) for v in r); hist.append(m)
        if verbose: print('   it',k,mp.nstr(m,3),'D:',[mp.nstr(v,3) for v in (DJ,DI,DIo,DJo)],'signs ok',all(v>0 for v in (DJ,DI,DIo,DJo)))
        if m<tol: return mu,F,'ok'
        step=mpf(1)
        mu=[mu[i]-step*mp.fsum(Ji[i][j]*r[j] for j in range(9)) for i in range(9)]
    return mu,F,'not converged %s'%mp.nstr(m,3)
def setup(l):
    P,Q=base(l); _,J=getJ(P,Q); Ji=np.linalg.inv(J); Ji=[[mpf(float(v)) for v in row] for row in Ji]
    return P,Q,Ji,J
if __name__=='__main__':
    l=tuple(mpf(t) for t in sys.argv[1].split(',')); eta=mpf(sys.argv[2])
    x1,x2,y1,z1=mp.exp(-eta/l[0]),mp.exp(-eta/l[1]),mp.exp(-eta/2/l[1]),mp.exp(-eta/2/l[0])
    t0=time.time(); P,Q,Ji,J=setup(l); print('setup',time.time()-t0,'sv',np.linalg.svd(J)[1][[0,-1]])
    print('x1,x2,y1,z1',[mp.nstr(v,4) for v in (x1,x2,y1,z1)])
    mu,F,msg=hidden(P,Q,Ji,x1,x2,y1,z1,[mpf(0)]*9,verbose=True)
    print(msg,time.time()-t0)
    if mu: print([mp.nstr(m,5) for m in mu])
