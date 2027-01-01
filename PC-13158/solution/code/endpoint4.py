"""Location of the four-state Potts end point.  At xi=3.0,3.2,3.4,3.5 the AT relations are imposed (they cannot be tested there independently for xi>=3.4); the running couplings w(20)=16x_p(20)-2 and g(20)
are interpolated in xi and the end point is where the trajectory meets the separatrix, i.e. where w(l),g(l)->0 for l->infinity.   usage: endpoint4.py nproc"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from at4 import *
from multiprocessing import Pool
XI=(3.0,3.2,3.4,3.5); VARI={'reference':{},'lmin=11':dict(lmin=11.),'lmin=16':dict(lmin=16.),'lmin=17':dict(lmin=17.),'s=.1':dict(s=.1),'s=1':dict(s=1.),'kG=1':dict(kG=1.),'kG=4':dict(kG=4.),'l0=3':dict(l0=3.),'l0=5':dict(l0=5.),'sd=1e-6':dict(sd=1e-6),'without c':dict(withc=False),'without plaq':dict(levels_=('s','p','t')),'diagonal only':dict(rows=False)}
D=R=None
def job(a):
    global D,R
    if D is None: D=load_diag(); R=load_row()
    n,xi=a; kw=VARI[n]; fx=tuple(k for k in ('s','t','pl','c') if k in kw.get('levels_',LV)+('c',)); best=None; s=START[xi]
    for h in (1.,1.7):
        r=fit(D,R,xi,start={xi:(s[0],s[1],h*s[2],*s[3:])},fix=fx,**kw)
        if best is None or (r['conv'],r['ev'])>(best['conv'],best['ev']): best=r
    return a,best
def inside(y,g,gam):       # True: the trajectory ends on the critical line (x_p>=1/8)
    v=flow('e',[y,g,0.,0.,0.,0.,0.],[60.],0.,.05,gam=gam)[0]; return 16*v[0]-2>-1e-3 and abs(v[1])<.3 and v[0]>.12
if __name__=='__main__':
    J=[(n,x) for n in VARI for x in XI]; O={}
    with Pool(int(sys.argv[1]) if len(sys.argv)>1 else 4) as P:
        for (n,x),r in P.imap(job,J): O[n,x]=r
    json.dump({f'{n}|{x}':r for (n,x),r in O.items()},open(os.path.join(DATA,'record4/endpoint.json'),'w'))
    for n in VARI:
        rs=[O[n,x] for x in XI]; X=np.array(XI); q=lambda f:np.polyfit(X-3.4,[f(r) for r in rs],2); py,pg,pG,pT=q(lambda r:r['P'][0]),q(lambda r:r['P'][1]),q(lambda r:r['P'][2]),q(lambda r:r['Tc']); a,b=3.0,4.2
        for _ in range(40):
            m=(a+b)/2
            if inside(np.polyval(py,m-3.4),np.polyval(pg,m-3.4),np.polyval(pG,m-3.4)): a=m
            else: b=m
        print(f"{n:<14} xi*={a:.4f} T*={np.polyval(pT,a-3.4):.5f} | "+' '.join(f"{x}: w={16*r['P'][0]-2:+.4f}({16e4*r['err'][0]:.0f}) g={r['P'][1]:.4f}({r['err'][1]*1e4:.0f}) chi2={r['chi']:.0f}/{r['n']}{'' if r['conv'] else '*'}" for x,r in zip(XI,rs)),flush=True)
