# Sparkling connections near a point of Sigma in an explicit polynomial field: count turns of w (I) and w' (I') as a function of the gap eps of E
import sys,time
from hpsolve import *
def hidden_eps(P,Q,Ji,x1,x2,y1,z1,delta,mu,itmax=60,tol=mpf(10)**(-26)):
    best=None
    for k in range(itmax):
        F=Field(P,Q,mu)
        un={a:sepy(F,a,0) for a in names}; st={a:sepy(F,a,1) for a in names}
        def passs(a,yv,b):
            for t in F.follow((mpf(ARR[a][0]),yv),1,2):
                if t[0]==b: return t[1]
            return None
        yb=passs('S2J',st['S2J']-x1,'JI'); yc=passs('JI',st['JI']+x2,'IS1'); yf=passs('MI',st['MI']-y1,'IS2'); yh=passs('S1J',st['S1J']+z1,'JN')
        if None in (yb,yc,yf,yh): return None,F,'lost'
        b={'S2J':-x1,'JI':un['JI']-yb+x2,'IS1':-(yc-un['IS1'])+delta,'S1M':mpf(0),'MI':-y1,'IS2':un['IS2']-yf,'S1J':z1,'JN':-(yh-un['JN']),'NS2':mpf(0)}
        r=[un[a]-st[a]-b[a] for a in names]; m=max(abs(v) for v in r)
        if best is None or m<best[0]: best=(m,mu,F)
        if m<tol: break
        if k>25 and m>best[0]*3: break
        mu=[mu[i]-mp.fsum(Ji[i][j]*r[j] for j in range(9)) for i in range(9)]
    return best[1],best[2],mp.nstr(best[0],2)
def count(F,nmax=40):
    E0=sepy(F,'S2J',0)
    s=None
    for t in F.orbit('S1','s',1,3):       # stable separatrix of S1 traced back
        if t[0]=='S2J': s=t[1];break
    eps=E0-s                               # coordinate t=E0-y ; int gamma side: t>0
    # w
    xs_=[];nu=0;st='?'
    for t in F.orbit('I','u',-1,nmax):
        if t[0]=='S2J':
            tt=E0-t[1]; xs_.append(tt)
            if tt<eps: st='crossed';break
            nu+=1
    ys_=[];nup=0;st2='?'
    for t in F.orbit('J','s',1,nmax):
        if t[0]=='S2J':
            tt=E0-t[1]; ys_.append(eps-tt)
            if tt>0: st2='crossed';break
            nup+=1
    return eps,nu,st,xs_,nup,st2,ys_
if __name__=='__main__':
    l=tuple(mpf(t) for t in sys.argv[1].split(',')); eta=mpf(sys.argv[2]); ks=[float(t) for t in sys.argv[3].split(',')]
    x1,x2,y1,z1=mp.exp(-eta/l[0]),mp.exp(-eta/l[1]),mp.exp(-eta/2/l[1]),mp.exp(-eta/2/l[0])
    P,Q,Ji,J=setup(l); mu,F,msg=hidden(P,Q,Ji,x1,x2,y1,z1,[mpf(0)]*9,tol=mpf(10)**(-20),itmax=30)
    print('l',[float(t) for t in l],'eta',float(eta),'x1,x2,y1,z1',[mp.nstr(v,3) for v in (x1,x2,y1,z1)],msg)
    ex={n:F.expo(n) for n in Z0}; lg=ex['S2']*ex['S1']*ex['M'];lgp=ex['S2']*ex['S1']*ex['N']
    print(' lam(gamma)',mp.nstr(lg,6),'lam(gamma\')',mp.nstr(lgp,6),'phi',mp.nstr(mp.log(lg)/abs(mp.log(lgp)),6))
    for sgn in (1,-1):
        m0=mu
        for k in ks:
            t0=time.time()
            m1,F1,ms=hidden_eps(P,Q,Ji,x1,x2,y1,z1,sgn*mpf(10)**(-k),m0)
            if m1 is None: print(k,ms);continue
            m0=m1; eps,nu,s1,xx,nup,s2,yy=count(F1)
            print(' delta %+.0e'%(sgn*10**-k),'res',ms,'eps',mp.nstr(eps,4),'lnln(1/|eps|) %.3f'%float(mp.log(mp.log(1/abs(eps)))),'| w turns',nu,s1,[mp.nstr(v,3) for v in xx[:7]],"| w' turns",nup,s2,[mp.nstr(v,3) for v in yy[:9]],'%.1fs'%(time.time()-t0))
