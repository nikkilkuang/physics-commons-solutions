"""The lines of constant (Omega1,Omega2) in the tables of Secs. 6.4 and 6.5 that are marked ">=" (largest S/S*_K at the coldest solution used): continuation to smaller kappa.  ln S, ln J1 and ln J2 of the coldest solutions (kappa < 1.7 kappa_c)
are fitted by polynomials in kappa of degree 1, 2, 3, shifted so that they pass through the coldest solution; Phi follows from dPhi=-S dkappa/2pi, then S/S*_K along the continued line.  Back test: the solutions with kappa < kappa_b=kappa_c/f (f=0.7, 0.5)
are left out and S/S*_K at kappa_c is predicted from the rest; positive error = prediction too large.  An extrapolation: it assumes that the line goes on smoothly in kappa; the true lines may end or turn back.  About 2 min."""
import numpy as np, tables6 as t6
from gg_entropy import sstar_d
pi=np.pi
def groups(Q):
    G={}
    for t in Q:
        for r in Q[t]:
            if abs(r['O1']-round(r['O1'],3))<3e-5 and abs(r['O2']-round(r['O2'],2))<2e-4: G.setdefault((round(r['O1'],3),round(r['O2'],2)),[]).append(r)
    o={}
    for k,q in G.items():
        s=[]
        for r in sorted(q,key=lambda r:r['xi2']*min(1.,r['S']**(2/3))+r['kerr']):
            if all(abs(np.log(r['kap']/w['kap']))>.008 for w in s): s.append(r)
        s.sort(key=lambda r:r['kap']); x=np.array([r['kap'] for r in s])
        if len(x)>3 and x[-1]/x[0]>1.25: o[k]=s
    return o
def cont(s,O1,O2,deg,K):
    """S/S* at the kappa values K (descending, below s[0]) from the solutions s (ascending in kappa)"""
    kc=s[0]['kap']; q=[r for r in s if r['kap']<1.7*kc]
    if len(q)<deg+2: return None
    x=np.array([r['kap'] for r in q]); f={}
    for n in ('S','J1','J2'):
        if n=='J2' and O2==0: f[n]=lambda y:0.*y; continue
        v=np.log([r[n] for r in q]); p=np.polynomial.Polynomial.fit(x,v,deg); c=v[0]-p(x[0]); f[n]=lambda y,p=p,c=c:np.exp(p(y)+c)                # through the coldest solution
    u,w=np.polynomial.legendre.leggauss(12); out=[]
    for k in K:
        y=k+(kc-k)*(u+1)/2; Phi=s[0]['Phi']+(kc-k)/2*np.sum(w*f['S'](y))/(2*pi); S,J1,J2=(float(f[n](np.array(k))) for n in ('S','J1','J2'))
        d=Phi+k*S/(2*pi)+(O1-1)*J1+(O2-1)*J2; out.append(S/float(np.squeeze(sstar_d(d,J1,J2))))
    return np.array(out)
if __name__=='__main__':
    R,_=t6.ring_rows(); T,_=t6.sat_rows(); F=lambda v:' '.join('-' if x is None else '%+.3f'%x for x in v); H=lambda v:' '.join('-' if x is None else '%.3f'%x for x in v)
    for name,Q in (('rings',R),('Saturns',T)):
        o=groups(Q); allr=[r for t in Q for r in Q[t]]; A=[]
        print('%s: line: kappa_c, S/S* there; back test from kappa_c/0.7, from kappa_c/0.5: error for degree 1 2 3; largest S/S* on the continued line down to kappa_c/2 and down to 0 for degree 1 2 3'%name)
        for (a,b),s in sorted(o.items()):
            q=[r for r in allr if abs(r['O1']-a)<3e-5 and abs(r['O2']-b)<2e-4]; m=max(q,key=lambda r:r['ratio']); kc=s[0]['kap']
            if m['kap']>1.01*min(r['kap'] for r in q): continue
            bt=[]
            for f in (.7,.5):
                h=[r for r in s if r['kap']>=kc/f*.999]
                if len(h)<5 or h[0]['kap']>1.3*kc/f: bt.append(None); continue
                v=[cont(h,a,b,g,[kc]) for g in (1,2,3)]; bt.append([None if z is None else float(z[0]-s[0]['ratio']) for z in v])
            K=kc*np.linspace(1,0,21)[1:]; v=[cont(s,a,b,g,K) for g in (1,2,3)]; c=[[None if z is None else max(m['ratio'],float(np.nanmax(z[K>=w*kc-1e-9]))) for z in v] for w in (.5,0.)]
            A.append(((a,b),bt,c)); print('   (%.4g,%.3g): %.3f, %.3f; %s; %s; %s; %s'%(a,b,kc,m['ratio'],*('none' if x is None else F(x) for x in bt),*map(H,c)))
        for lab,w in (('Omega2>1',lambda k:k[1]>1),('Omega2<=1',lambda k:k[1]<=1)) if name=='rings' else (('all',lambda k:True),):
            L=[x for x in A if w(x[0])]
            if not L: continue
            e=[(z,x[0]) for x in L for y in x[1] if y for z in y if z is not None]
            if not e: print('SUM %s, %s: %d lines marked >=, no back test possible'%(name,lab,len(L)))
            else: print('SUM %s, %s: %d lines marked >=, back tests on %d of them: error between %+.4f at (%.4g,%.3g) and %+.4f at (%.4g,%.3g)'%(name,lab,len(L),sum(any(x[1]) for x in L),min(e)[0],*min(e)[1],max(e)[0],*max(e)[1]))
            for j,u in enumerate(('kappa_c/2','0')): print('SUM %s, %s, continued to %s: largest S/S* for degree 1, 2, 3: '%(name,lab,u)+', '.join('%.3f at (%.4g,%.3g) (%d lines)'%(z[0],*z[1],n) for g in range(3) for v in [[(x[2][j][g],x[0]) for x in L if x[2][j][g] is not None]] if v for z,n in [(max(v),len(v))]))
