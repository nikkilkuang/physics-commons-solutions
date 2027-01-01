"""Location of the four-state Potts end point.  At xi=3.0,3.2,3.4,3.5 the AT relations are imposed; the running couplings w(20)=16x_p(20)-2 and g(20)
are interpolated in xi and the end point is where the trajectory meets the separatrix, i.e. where w(l),g(l)->0 for l->infinity;  needs the fits 'AT imposed' of record7.py.   usage: endpoint7.py nproc [stored]      (stored: use the fits in endpoint.json, only the location is computed again)"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import at7
from at7 import *
from record7 import fitx,from_result,less
from multiprocessing import Pool
XI=(3.0,3.2,3.4,3.5); VARI={'reference':{},'lmin=14':dict(lmin=14.),'lmin=17':dict(lmin=17.),'s=.1':dict(s=.1),'s=1':dict(s=1.),'kG=1':dict(kG=1.),'kG=4':dict(kG=4.),'l0 x .8':dict(l0f=.8),'l0 x 1.25':dict(l0f=1.25),'no l^-8':dict(pw=()),'sd=1e-6':dict(sd=1e-6),'without c':dict(withc=False),'without plaq':dict(levels_=('s','p','t')),'diagonal only':dict(rows=False),'HS=1.5':dict(HS=1.5),'HS=3.5':dict(HS=3.5),'no gam^4g':dict(opt=dict(use=less('E5'))),'no gam^2g^2':dict(opt=dict(use=less('R'))),'no sigma':dict(opt=dict(use=less('S'))),'linear gam^2g':dict(opt=dict(lin=True)),'high=3':dict(high=3.)}
def job(a):
    n,xi=a; kw=dict(VARI[n]); kw['fix']=tuple(k for k in ('s','t','pl','c') if k in kw.get('levels_',LV)+('c',)); r0=from_result(json.load(open(os.path.join(DATA,f'record7/xi_{xi:g}.json')))['AT imposed']); best=None
    for st in (r0,(*r0[:2],1.3*r0[2],*r0[3:])):
        r=fitx(xi,kw,st)
        if best is None or (r['conv'],r['ev'])>(best['conv'],best['ev']): best=r
    return a,best
def inside(y,g,gam,hs=HA):
    """True: the trajectory ends on the critical line.  The flow is followed for 60 e-folds; gam has then decayed below 1e-3 and the point is compared with the separatrix of the remaining two-coupling flow, w=sqrt2 g-g^2/2 (the SU(2)-symmetric
    line, exact to the order of the beta functions).  A trajectory that leaves the perturbative region (g>.4 or w<-.4) on the way has run away (followed further, the truncated flow equations would bring it back)"""
    at7.SCH[0]=hs
    try: path=flow('e',[y,g,gam,0.,0.,0.,0.],[float(t) for t in range(1,61)],at7.FLOW,.05)
    finally: at7.SCH[0]=HA
    for v in path:
        if v[1]>.4 or 16*v[0]-2<-.4: return False
    v=path[-1]; return 16*v[0]-2>R2*v[1]-v[1]**2/2
def runaway(P,hs=HA):
    """number of e-folds of length (from l=20) after which the trajectory leaves the perturbative region (g>.4 or w<-.4); None: not within 600"""
    at7.SCH[0]=hs; ts=list(range(5,605,5))
    try: path=flow('e',[P[0],P[1],P[2],0.,0.,0.,0.],[float(t) for t in ts],at7.FLOW,.05)
    finally: at7.SCH[0]=HA
    return next((t for t,v in zip(ts,path) if v[1]>.4 or 16*v[0]-2<-.4),None)
if __name__=='__main__':
    J=[(n,x) for n in VARI for x in XI]; O={}
    if len(sys.argv)>2: O={(k.split('|')[0],float(k.split('|')[1])):r for k,r in json.load(open(os.path.join(DATA,'record7/endpoint.json'))).items()}
    else:
        with Pool(int(sys.argv[1]) if len(sys.argv)>1 else 4) as P:
            for (n,x),r in P.imap(job,J): O[n,x]=r
        json.dump({f'{n}|{x}':r for (n,x),r in O.items()},open(os.path.join(DATA,'record7/endpoint.json'),'w'))
    for n in VARI:
        rs=[O[n,x] for x in XI]; X=np.array(XI); q=lambda f:np.polyfit(X-3.4,[f(r) for r in rs],2); py,pg,pG,pT=q(lambda r:r['P'][0]),q(lambda r:r['P'][1]),q(lambda r:r['P'][2]),q(lambda r:r['Tc']); a,b=3.0,4.2
        for _ in range(40):
            m=(a+b)/2
            if inside(np.polyval(py,m-3.4),np.polyval(pg,m-3.4),np.polyval(pG,m-3.4),VARI[n].get('HS',HA)): a=m
            else: b=m
        print(f"{n:<14} xi*={a:.4f} T*={np.polyval(pT,a-3.4):.5f} | "+' '.join(f"{x}: w={16*r['P'][0]-2:+.4f}({16e4*r['err'][0]:.0f}) g={r['P'][1]:.4f}({r['err'][1]*1e4:.0f}) chi2={r['chi']:.0f}/{r['n']}{'' if r['conv'] else '*'}" for x,r in zip(XI,rs))+f" | runaway at 3.4: {runaway(O[n,3.4]['P'],VARI[n].get('HS',HA))}, at 3.5: {runaway(O[n,3.5]['P'],VARI[n].get('HS',HA))} e-folds",flush=True)
