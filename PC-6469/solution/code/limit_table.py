"""The limit Omega1 -> 1 of black rings (nullgeom.py, nullsolve.py, nullpath.py): tables of Sec. 6.6 of solution.md from the stored limit solutions.
   With e=Omega1-1 -> 0 at fixed kappa, Omega2:  e S -> Se,  e^2 J1 -> f,  e J2 -> Je,  e Phi -> f;  first law df=-Se dkappa/2pi-Je dOmega2;
   e(E-J1) -> D=2f+kappa Se/2pi+Omega2 Je,  S/S*_K -> Se D/(pi(D^2-Je^2)).
   fI: f from the first law, integrated along the line from its most accurate solution (a check of the direct value f).
   Kerr membrane (limit a -> 1 of Kerr-AdS5 at the same kappa, Omega2): S/S*_K=2r/(1+r^2).  Where a string line merges with it, f and Se agree; merger() extrapolates the line to this point.
usage: limit_table.py"""
import json,os,sys,numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
pi=np.pi; data=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'data')
# runs used for each Omega2, with the range of kappa taken from each run
LINES={0.:(('LB',2.,9.),('M3',1.195,2.),('Y1',0.,1.195),('Y6',0.,1.195),('LT4',0.,1.195)),.5:(('Z05',0.,9.),),1.:(('Z10h',.85,9.),('Z10i',0.,.85)),1.1:(('Z11',0.,9.),('LT11',0.,.46)),1.15:(('LT115',0.,9.),),1.2:(('Z12h',.85,9.),('Z12i',.395,.85),('Z12j',.2,.395),('LT12',.19,.24),('LT12b',.1745,.2),('LT12c',0.,.1745)),1.25:(('LT125',0.,9.),),1.3:(('Z13',0.,9.),),1.5:(('Z15j',0.,9.),)}; KMAX=4e-3
def membranes(k,O2):
    """all Kerr membranes with surface gravity k and Omega2: list of (r,b,f,Se,Je)"""
    out=[]
    for sg in (1,-1):
        b=lambda r:2*O2*r*r/((1+r*r)+sg*np.sqrt(max((1+r*r)**2-4*O2*O2*r*r,0))) if O2>0 else 0*r
        if O2==0 and sg<0: continue
        rm=1. if O2<=1 else O2-np.sqrt(O2*O2-1); g=np.linspace(1e-3,rm*(1-1e-9),4000); kp=lambda r:r+r*(1+r*r)/(r*r+b(r)**2)-1/r-k; v=np.array([kp(r) for r in g])
        for i in np.where(v[:-1]*v[1:]<0)[0]:
            r=brentq(kp,g[i],g[i+1],xtol=1e-14); B=b(r); X=1-B*B
            if B<1: q=r*r+B*B; out.append((r,B,pi*q*(1-r*r)**2/(16*r*r*X),pi*pi*q*(1-r*r)/(4*r*X),pi*B*(1+r*r)*q*(1-r*r)/(8*r*r*X*X)))
    return out
def ratio(k,O2,f,S,J): D=2*f+k*S/(2*pi)+O2*J; return S*D/(pi*(D*D-J*J)),D
def line(O2):
    """solutions with this Omega2, ordered by kappa; at nearly equal kappa the one with the smaller kappa error"""
    L=[]
    for t,k0,k1 in LINES[O2]:
        if os.path.exists(os.path.join(data,t+'.jsonl')): L+=[r for r in map(json.loads,open(os.path.join(data,t+'.jsonl'))) if k0<=r['kap']<k1]
    L=sorted([r for r in L if abs(r['O2']-O2)<1e-9 and r['kerr']<KMAX],key=lambda r:r['kap']); out=[]
    for r in L:
        if out and r['kap']/out[-1]['kap']-1<4e-3:
            if r['kerr']<out[-1]['kerr']: out[-1]=r
        else: out.append(r)
    k=np.array([r['kap'] for r in out]); S=np.array([r['Se'] for r in out]); f=np.array([r['f'] for r in out]); s=CubicSpline(np.log(k),S*k).antiderivative(); i=int(np.argmin([r['kerr']+.02*(r['kap']<.5*k.max()) for r in out])); fI=f[i]-(s(np.log(k))-s(np.log(k[i])))/(2*pi)
    for r,x in zip(out,fI): r['fI']=float(x)
    return out
def merger(O2,L,n,p=None):
    """merger of the string line L with the Kerr membranes: f=f_K-Se_K x/2pi+C x^p, Se=-2pi df/dkappa, x=kappa-kappa*, with (kappa*,f_K,Se_K) on the curve of membranes (one parameter r*),
    fitted to f and Se of the n coldest solutions; exponent p given or free (1.3..2.5).  Returns kappa*, r*, S/S* there, rms relative residual, p"""
    from scipy.optimize import least_squares
    k=np.array([r['kap'] for r in L[:n]]); f=np.array([r['fI'] for r in L[:n]]); S=np.array([r['Se'] for r in L[:n]]); best=None
    def mem(r,sg):
        d=(1+r*r)**2-4*O2*O2*r*r
        if d<0 or (O2==0 and sg<0): return None
        b=2*O2*r*r/((1+r*r)+sg*np.sqrt(d)); X=1-b*b; q=r*r+b*b; return (r+r*(1+r*r)/q-1/r,pi*q*(1-r*r)**2/(16*r*r*X),pi*pi*q*(1-r*r)/(4*r*X)) if b<1 else None
    for sg in (1,-1):
        for r0 in np.linspace(.3,.75,10):
            def res(z):
                m=mem(z[0],sg)
                if m is None: return np.full(2*n,1e3)
                x=k-m[0]; P=p or z[2]
                if (x<=0).any(): return np.full(2*n,1e2)+np.repeat(np.maximum(-x,0),2)
                C=np.exp(z[1]); return np.r_[(m[1]-m[2]*x/(2*pi)+C*x**P)/f-1,(m[2]-2*pi*C*P*x**(P-1))/S-1]
            s=least_squares(res,[r0,-2.]+([] if p else [1.8]),bounds=([.05,-12]+([] if p else [1.3]),[.99,5]+([] if p else [2.5])),xtol=1e-12,ftol=1e-12)
            if best is None or s.cost<best[0]: best=(s.cost,s.x,mem(s.x[0],sg))
    c,z,m=best; return m[0],z[0],2*z[0]/(1+z[0]**2),np.sqrt(c/n),p or z[2]
MERGE=1.15
def thin(L,q=1.02):
    M=L[:1]
    for r in L[1:]:
        if r['kap']>q*M[-1]['kap']: M.append(r)
    return M
def summary():
    best=(0,0,0)
    for O2 in LINES:
        L=line(O2)
        if len(L)<4: continue
        d=np.array([r['f']/r['fI']-1 for r in L]); g=np.array([r['kerr'] for r in L]); print('\nOmega2=%.2f: %d solutions, kappa %.4f..%.4f, kappa error <= %.1e; f(direct)/f(first law)-1: median %.1e, max %.1e (max %.1e where the kappa error is < 1e-3)'%(O2,len(L),L[0]['kap'],L[-1]['kap'],g.max(),np.median(np.abs(d)),np.abs(d).max(),np.abs(d[g<1e-3]).max(initial=0)))
        print('   coldest solution: kappa error %.1e, xi^2 %.1e;  solutions with kappa error < 1e-3: %d, coldest of them at kappa=%.4f'%(L[0]['kerr'],L[0]['xi2'],(g<1e-3).sum(),min(r['kap'] for r in L if r['kerr']<1e-3)))
        print('|  κ  | Se | f | Je | S/S* | gap f−f_K | gap S_K−Se |')
        for r in L[::-1]:
            q,D=ratio(r['kap'],O2,r['fI'],r['Se'],r['J2e']); m=membranes(r['kap'],O2); m=min(m,key=lambda z:abs(z[3]-r['Se'])) if m else None; best=max(best,(q,r['kap'],O2)); s='| %.4f | %.5f | %.5f | %.5f | %.4f |'%(r['kap'],r['Se'],r['fI'],r['J2e'],q)
            if m and r['kap']<1.6*(1-.45*O2): s+=' %.5f | %.4f |'%(r['fI']-m[2],m[3]-r['Se'])
            print(s)
        if O2<=MERGE:          # for larger Omega2 the strings stay away from the axis (limit_inner.py)
            G=[r for r in L if r['kerr']<1e-3]; res=[]
            for lab,A in (('all solutions',L),('only solutions with kappa error < 1e-3',G)):
                V=[]
                for X in (A,thin(A)): V+=[(n,p,merger(O2,X,n,p)) for n in (4,6,8) if n<=len(X) for p in (1.5,1.75,2.,None)]
                if len(V)<8: print('   merger with the Kerr membrane, %s: too few solutions (%d)'%(lab,len(A))); continue
                W=[v for _,_,v in V if v[0]>0 and v[3]<1.5e-2]; neg=sum(v[0]<=0 for _,_,v in V); big=len(V)-len(W)-neg; k,r,s=([v[i] for v in W] for i in (0,1,2)); q=[v[4] for _,p,v in V if p is None]
                print('   merger with the Kerr membrane, %s: %d fits (4, 6, 8 coldest solutions, all or at least 2 %% apart in kappa; exponent 1.5, 1.75, 2, free), not used: %d with kappa*<0, %d with an error above 1.5 %%; kappa*=%.3f..%.3f, r*=%.3f..%.3f, S/S*=%.3f..%.3f; free exponents %.2f..%.2f'%(lab,len(V),neg,big,min(k),max(k),min(r),max(r),min(s),max(s),min(q),max(q)))
        elif O2==1.2:          # comparison only
            for lab,A in (('all solutions',L),('only solutions with kappa error < 1e-3',[r for r in L if r['kerr']<1e-3])):
                V=[merger(O2,X,n,p) for X in (A,thin(A)) for n in (4,6,8) if n<=len(X) for p in (1.5,1.75,2.,None)]; W=[v for v in V if v[0]>0 and v[3]<1.5e-2]; N=[v for v in V if v[0]<=0]
                print('   the same fits for comparison (not used: the strings stay away from the axis, limit_inner.py), %s: %d fits, %d with kappa*>0 and an error below 1.5 %%: kappa*=%.3f..%.3f, S/S*=%.3f..%.3f, smallest residual %.1e; %d with kappa*<=0, smallest residual %.1e'%(lab,len(V),len(W),min(v[0] for v in W),max(v[0] for v in W),min(v[2] for v in W),max(v[2] for v in W),min(v[3] for v in W),len(N),min(v[3] for v in N) if N else np.nan))
    print('\nlargest S/S* among the limit solutions: %.4f at kappa=%.4f, Omega2=%.2f'%best)
    X=[dict(r,q=ratio(r['kap'],r['O2'],r['f'],r['Se'],r['J2e'])[0]) for t in [t for v in LINES.values() for t,_,_ in v]+['LT117','LT118','QT115'] if os.path.exists(os.path.join(data,t+'.jsonl')) for r in map(json.loads,open(os.path.join(data,t+'.jsonl')))]
    for lab,c in (('kappa error < 4e-3',lambda r:r['kerr']<KMAX),('kappa error < 1e-3',lambda r:r['kerr']<1e-3),('kappa error < 1e-3 and xi^2 < 0.01 (cut of the rings)',lambda r:r['kerr']<1e-3 and r['xi2']<.01)):
        for o,sel in (('Omega2=0',lambda r:r['O2']==0),('Omega2>0',lambda r:r['O2']>0)):
            v=max([r for r in X if c(r) and sel(r)],key=lambda r:r['q']); print('largest S/S* with the direct f, %s, %s: %.4f at kappa=%.4f, Omega2=%.4g, kappa error %.1e, xi^2 %.1e'%(lab,o,v['q'],v['kap'],v['O2'],v['kerr'],v['xi2']))
    w=min((r['fI']*pi*(1+u*u)/((1-u*u)**3*D*D),r['kap'],O2) for O2 in LINES for r in line(O2) for D in [ratio(r['kap'],O2,r['fI'],r['Se'],r['J2e'])[1]] for u in [r['J2e']/D])
    print('condition f >= (1-u^2)^3 D^2/(pi(1+u^2)), u=Je/D, for S*_K -> pi(D^2-J2^2)/D: smallest f divided by the bound %.3f at kappa=%.4f, Omega2=%.2f'%w)
def thinrow():
    """R=infinity in the table of Sec. 4.3: eps=2D^2/(3 pi f), leading-order entropy Se=(4 pi/sqrt3) eps D at the same (E,J1)"""
    print('\nR=infinity, comparison with the leading-order thin ring:\n|  κ  | ε | S/S_lead | (S/S_lead−1)/ε | S/S* |')
    for r in line(0.)[::-1]:
        q,D=ratio(r['kap'],0.,r['fI'],r['Se'],0.); e=2*D*D/(3*pi*r['fI'])
        if e<=.104: x=r['Se']/(4*pi/np.sqrt(3)*e*D); print('| %.3f | %.4f | %.4f | %.3f | %.4f |'%(r['kap'],e,x,(x-1)/e,q))
if __name__=='__main__': summary(); thinrow()
