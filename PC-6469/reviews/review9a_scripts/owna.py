"""own closed-loop test for X12r/X12s and X10r/s/t from the raw records: Phi along the run minus Phi along the line (1.03,O2) minus the step at fixed kappa"""
import json,numpy as np
from scipy.interpolate import CubicSpline, PchipInterpolator
from scipy.integrate import quad
D='scratch/review9/solution/data/'; pi=np.pi
def load(t): return [json.loads(x) for x in open(D+t+'.jsonl')]
Z=lambda r:r['xi2']*min(1.,r['S']**(2/3))
def cut(t):
    q=load(t); g=lambda r:r['kerr']<1e-3 and Z(r)<.1 and max(r.get('axes',[0.]))<5e-3; i=0
    while not g(q[i]): i+=1
    o=[]
    for r in q[i:]:
        if not g(r): break
        o.append(r)
    return o
def along(q):
    """Phi differences along a list of records (kappa, Omega1 vary) by splines of ln S, ln((O1-1)^2 J1) against arclength"""
    L=[q[0]]
    for r in q[1:]:
        if abs(np.log(r['kap']/L[-1]['kap']))+abs(np.log((r['O1']-1)/(L[-1]['O1']-1)))>1e-7: L.append(r)
        else: L[-1]=r
    x=np.array([[np.log(r['kap']),np.log(r['O1']-1)] for r in L]); s=np.r_[0,np.cumsum(np.hypot(*np.diff(x,axis=0).T))]
    k=CubicSpline(s,x[:,0]); e=CubicSpline(s,x[:,1]); S=CubicSpline(s,np.log([r['S'] for r in L])); J=CubicSpline(s,np.log([(r['O1']-1)**2*r['J1'] for r in L]))
    f=lambda t:-(np.exp(S(t)+k(t))/(2*pi)*k(t,1)+np.exp(J(t)-e(t))*e(t,1)); P=[0.]
    for a,b in zip(s,s[1:]): P.append(P[-1]+quad(f,a,b,epsabs=1e-12,epsrel=1e-11)[0])
    return L,np.array(P)
Xf=lambda e:e/(e+.2)
def run(tags,line,o2,others,strings):
    q=[r for t in line for r in load(t) if abs(r['O1']-1.03)<2e-5 and abs(r['O2']-o2)<1e-4 and Z(r)<.01 and r['kerr']<1e-3]; q=sorted(q,key=lambda r:r['kap']); u=[]
    for r in q:
        if u and np.log(r['kap']/u[-1]['kap'])<.006:
            if Z(r)<Z(u[-1]): u[-1]=r
        else: u.append(r)
    lk=np.log([r['kap'] for r in u]); ls=np.log([r['S'] for r in u]); lj=np.log([r['J1'] for r in u]); print('line (1.03,%g): %d points, lowest kappa %s'%(o2,len(u),[round(r['kap'],4) for r in u[:6]]))
    o=[]
    for (o1,tg) in others:
        v=sorted([r for t in tg for r in load(t) if abs(r['O1']-o1)<2e-5 and abs(r['O2']-o2)<1e-4 and Z(r)<.01],key=lambda r:r['kap']); w=[]
        for r in v:
            if not w or np.log(r['kap']/w[-1]['kap'])>.006: w.append(r)
        o.append((o1,np.log([r['kap'] for r in w]),np.log([r['J1'] for r in w])))
    L=[]; P=[]; base=0.; prev=None
    for t in tags:
        l,p=along(cut(t))
        if prev is not None:
            m=[i for i,r in enumerate(prev[0]) if abs(np.log(r['kap']/l[0]['kap']))+abs(np.log((r['O1']-1)/(l[0]['O1']-1)))<3e-5]
            if not m: print('   no common point',t,l[0]['kap'],l[0]['O1']); continue
            base=prev[1][m[0]]+prev[2]; print('   %s starts at point %d of previous run, J1 ratio-1 %.1e, S ratio-1 %.1e'%(t,m[0],l[0]['J1']/prev[0][m[0]]['J1']-1,l[0]['S']/prev[0][m[0]]['S']-1))
        prev=(l,p,base)
        for r,x in zip(l,p):
            if Z(r)<.01 and r['O1']<1.02999: L.append((t,r,x+base))
    k0=np.log(cut(tags[0])[0]['kap'])
    # absolute Phi only needed for normalisation
    PH={(round(r['kap'],6),round(r['O1'],6)):r['Phi'] for t in tags for r in json.load(open(D+'rows_rings.json'))['rows'][t]}
    res=[]
    for t,r,x in L:
        k=np.log(r['kap']); out=[]
        for kind in ('spline','quad6','quad10','cubic10'):
            if kind=='spline': fs,fj=CubicSpline(lk,ls),CubicSpline(lk,lj)
            else:
                n=int(kind[-1]) if kind!='quad10' and kind!='cubic10' else 10; d=2 if kind[0]=='q' else 3
                cs=np.polynomial.Polynomial.fit(lk[:n],ls[:n],d); cj=np.polynomial.Polynomial.fit(lk[:n],lj[:n],d); S0,Jn=CubicSpline(lk,ls),CubicSpline(lk,lj)
                fs=lambda z,cs=cs,S0=S0:cs(z) if z<lk[0] else S0(z); fj=lambda z,cj=cj,Jn=Jn:cj(z) if z<lk[0] else Jn(z)
            A=-quad(lambda z:float(np.exp(fs(z)+z))/(2*pi),k0,k,epsabs=1e-11,limit=200,points=[lk[0]] if min(k,k0)<lk[0]<max(k,k0) else None)[0]      # Phi(1.03,k)-Phi(1.03,k0)
            e=r['O1']-1; X=[Xf(e),Xf(.03)]; Y=[e*e*r['J1'],.03**2*float(np.exp(fj(k)))]
            for o1,a,b in o:
                if a[0]-.07<=k<=a[-1]: X.append(Xf(o1-1)); Y.append((o1-1)**2*float(np.exp(CubicSpline(a,b)(k))))
            if strings is not None:
                a,b=strings
                if a[0]<=k<=a[-1]: X.append(0.); Y.append(float(CubicSpline(a,b)(k)))
            p=np.polynomial.Polynomial.fit(X,Y,len(X)-1); I=-quad(lambda ee:float(p(Xf(ee)))/ee**2,.03,e,epsabs=1e-11)[0]
            out.append((x-A-I)/PH[round(r['kap'],6),round(r['O1'],6)]); n_=len(X); frac=I/PH[round(r['kap'],6),round(r['O1'],6)]
        res.append((t,r['kap'],r['O1'],out,n_,frac)); print('   %s %.4f %.4f n=%d step/Phi %.3f defect %s (spline, quad of 6, quad of 10, cubic of 10)'%(t,r['kap'],r['O1'],n_,frac,' '.join('%+.1e'%v for v in out)))
    return res
import sys; sys.path.insert(0,'scratch/r9a/run/code')
try:
    import limit_table as lt
    def st(b):
        q=[]
        for r in sorted(lt.line(b),key=lambda r:r['kap']):
            if not q or np.log(r['kap']/q[-1]['kap'])>.02: q.append(r)
        return np.log([r['kap'] for r in q]),np.array([r['fI'] for r in q])
    s12,s10=st(1.2),st(1.0)
except Exception as ex: print('no strings',ex); s12=s10=None
import re,os
T=[f[:-6] for f in os.listdir(D) if re.fullmatch(r'K10[357][a-z]?\.jsonl',f)]
run(['X12r','X12s'],[t for t in T if t.startswith('K103')],1.2,[(1.05,[t for t in T if t.startswith('K105')]),(1.07,[t for t in T if t.startswith('K107')])],s12)
run(['X10r','X10s','X10t'],[t for t in T if t.startswith('K103')],1.0,[(1.05,[t for t in T if t.startswith('K105')]),(1.07,[t for t in T if t.startswith('K107')])],s10)
