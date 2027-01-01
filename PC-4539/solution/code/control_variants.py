"""Controls in the mean-field version (solution.md, 5.10): two other rate laws, same saddle point as meanfield.py.
 two : both yield directions contribute, r(sigma) ~ exp(-(1-sigma)_+^{3/2}/T) + exp(-(1+sigma)_+^{3/2}/T); an event in direction +- ends at +-(1-z).  The cusp at sigma = 0 disappears (rounding width ~ 2T/3); both histories have k > 0.
       For each T: D*(rho) = argmax_D e_D(rho), bisection on ln rho at the largest jump of ln D* (as control_rounded.py).
 p   : barrier E = (1-|sigma|)_+^p with the cusp kept, so that the inactive side stays exactly frozen; transition at e = 0.  Local analysis at the localised state: e_D/(p eps^2) = S0 + S1/T with S0 = a-(1-p)q/2, S1 = p(c-q/2)
       (q = <y^2>, a = b<y'>, c = b<|y|>, averages of meanfield.py:loc_slope).  S0+S1/T < 0: the localised state is a local maximum and k can vanish continuously.
usage: control_variants.py two out.json nproc T [T ...]   |   control_variants.py p|detached out.json nproc p T [T ...]   (T = inf allowed)   |   control_variants.py table two|p file.json"""
import sys,os,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, meanfield as mf
from scipy.optimize import minimize_scalar,brentq
from scipy.linalg import eig
J2=.22028
class OpV(mf.Op):
    def __init__(s,D,T,var):
        s.D=D; s.T=T; s.x,s.w,s.wl,A=mf.mesh(mf.edges(D)); x=s.x; s.var=var
        if var[0]=='two': s.R=.5*np.exp((1-np.clip(1-x,0,None)**1.5)/T); s.Rm=.5*np.exp((1-(1+x)**1.5)/T); s.pot=T*(s.R+s.Rm-1)
        else: v=1-np.clip(1-x,0,None)**var[1]; s.pot=v if T is None else T*np.expm1(v/T); s.R=np.ones_like(v) if T is None else np.exp(v/T); s.Rm=None
        s.S=-D*A/s.w[:,None]-np.diag(s.pot)
    def parts(s,lam,pw=0):
        x=s.x[:,None]; u=s.x[None]; a=(x-u)**2; b=(x+u)**2; g1=np.exp(-np.clip(1-u,0,None))*s.wl; g2=np.exp(-(1+u))*s.w; Ea=np.exp(-lam*a)*a**pw; Eb=np.exp(-lam*b)*b**pw; g=s.R[:,None]*(g1*Ea+g2*Eb)
        return g if s.Rm is None else g+s.Rm[:,None]*(g1*Eb+g2*Ea)
    def gain(s,lam): return s.parts(lam)
    def top(s,rho,lam,vec=False):
        g=s.parts(lam)/rho; M=s.S+g
        if not vec: return np.linalg.eigvals(M).real.max()
        d,l,r=eig(M,left=True); i=np.argmax(d.real); l=l[:,i].real; r=r[:,i].real; n=l@r; return d[i].real,l@g@r/n,l@(s.parts(lam,1)/rho)@r/n,l*r/n
def phi(rho,D,T,var):
    o=OpV(D,T,var); f=lambda q:o.top(rho,np.exp(q))+2*np.exp(q)*D/J2; f0,k0,q0,_=o.top(rho,0.0,True)
    if 2*D/J2-q0>=0: return f0,0.0,o
    m=minimize_scalar(f,bounds=(np.log(1e-4),np.log(50/min(1,D**(2/3)))),method='bounded',options=dict(xatol=1e-4)); return (m.fun,np.exp(m.x),o) if m.fun<f0 else (f0,0.0,o)
def best(rho,T,var,lo=2e-6,n=34):
    hi=3. if T is None or T>.6 else 3*T*np.expm1(min(1/T,30)); L=np.linspace(np.log(lo),np.log(hi),n); v=np.array([phi(rho,np.exp(l),T,var)[0] for l in L]); I=[i for i in range(1,n-1) if v[i]>=v[i-1] and v[i]>=v[i+1]] or [int(np.argmax(v))]; o=[]
    for i in I: m=minimize_scalar(lambda l:-phi(rho,np.exp(l),T,var)[0],bounds=(L[max(0,i-1)],L[min(n-1,i+1)]),method='bounded',options=dict(xatol=1e-4)); o.append((-m.fun,np.exp(m.x)))
    return max(o),len(I)
def act(rho,D,T,var): f,lam,o=phi(rho,D,T,var); return float(o.top(rho,lam,True)[1])
def two(T):
    var=('two',0); G=np.linspace(max(.35,.02-np.log(T)),max(2.2,1.2-np.log(T)),22); R=[(q,)+best(np.exp(q),T,var) for q in G]; d=[np.log(R[i][1][1]/R[i+1][1][1]) for i in range(len(R)-1)]; i=int(np.argmax(np.abs(d))); a,b=R[i],R[i+1]
    for _ in range(12):
        q=.5*(a[0]+b[0]); m=(q,)+best(np.exp(q),T,var)
        if abs(np.log(m[1][1]/a[1][1]))<abs(np.log(m[1][1]/b[1][1])): a=m
        else: b=m
    return dict(var='two',T=T,s=float(np.log(T)+.5*(a[0]+b[0])),e=float(.5*(a[1][0]+b[1][0])),D=(float(a[1][1]),float(b[1][1])),kT=(act(np.exp(a[0]),a[1][1],T,var),act(np.exp(b[0]),b[1][1],T,var)),scan=[(float(q),float(r[0]),float(r[1]),n) for q,r,n in R])
def local(p):
    """localised growth rate and slopes for the barrier exponent p"""
    r,b,kap=mf.loc(J2); s=mf.loc_slope(J2); q=s['x2']; a=s['S0']-.25*q; c=(s['S1']+.75*q)/1.5; S0=a-.5*(1-p)*q; S1=p*(c-q/2); return dict(p=p,lnrho_loc=float(np.log(np.exp(-1)/(p*b))),S0=float(S0),S1=float(S1),Tt=float(-S1/S0) if S0<0 else None,p_c=float(1-2*a/q))
def expo(a):
    """largest rho with max_D e_D(rho) = 0, compared with rho_loc; activity at ln rho slightly below it"""
    p,T=a; var=('p',p); l0=local(p)['lnrho_loc']; out=[]
    for dl in (-.04,-.02,-.01,-.005,-.0025,.0025,.005,.01,.02,.04,.08): (e,D),n=best(np.exp(l0+dl),T,var,lo=1e-9,n=40); out.append((dl,float(e),float(D),act(np.exp(l0+dl),D,T,var) if e>0 else 0.0))
    f=lambda q:best(np.exp(q),T,var,lo=1e-7,n=40)[0][0]; r=dict(var='p',p=p,T=T,lnrho_loc=l0,scan=out)
    if f(l0+1e-5)>0:                                                         # at rho_loc the localised state has e = 0; a state with D > 0 is better: jump
        hi=l0+.0025
        while f(hi)>0: hi+=.03
        q=brentq(f,l0+1e-5,hi,xtol=1e-6); (e,D),_=best(np.exp(q-1e-6),T,var,lo=1e-7); r.update(order='first',lnrho=float(q),D=float(D),kT=act(np.exp(q-1e-6),D,T,var))
    else: r.update(order='continuous',lnrho=l0,D=0.0,kT=0.0)
    return r
def detached(a):
    """barrier exponent p, above the end of the jump at e = 0: largest jump of ln D* between two active states, at ln rho < ln rho_loc"""
    p,T=a; var=('p',p); l0=local(p)['lnrho_loc']; G=-np.geomspace(.06,1e-4,18); R=[(q,)+best(np.exp(l0+q),T,var,lo=1e-9,n=44) for q in G]; d=[np.log(R[i][1][1]/R[i+1][1][1]) for i in range(len(R)-1)]; i=int(np.argmax(d)); a,b=R[i],R[i+1]
    for _ in range(11):
        q=-np.sqrt(a[0]*b[0]); m=(q,)+best(np.exp(l0+q),T,var,lo=1e-9,n=44)
        if abs(np.log(m[1][1]/a[1][1]))<abs(np.log(m[1][1]/b[1][1])): a=m
        else: b=m
    K=lambda u:act(np.exp(l0+u[0]),u[1][1],T,var)
    return dict(var='p_detached',p=p,T=T,dlnrho=float(.5*(a[0]+b[0])),e=float(.5*(a[1][0]+b[1][0])),D=(float(a[1][1]),float(b[1][1])),kT=(K(a),K(b)),scan=[(float(q),float(r[0]),float(r[1]),n) for q,r,n in R])
def table(w,R):
    f=lambda T:'∞' if T is None else '%g'%T; R=sorted(R,key=lambda r:r['T'] or 1e9)
    if w=='two':
        print('| T | s | e = T(ψ/r(0)+1) | T k/r(0), active side | T k/r(0), inactive side | |'); print('|'+'---|'*6)
        for r in R: a,b=max(r['kT']),min(r['kT']); j=a/b>1.1; print('| %s | %.4f | %.4f | %.3f | %s | %s |'%(f(r['T']),r['s'],r['e'],a,'%.3f'%b if j else '','jump' if j else 'no jump (steepest point)'))
    else:
        print('| T | '+' | '.join(f(r['T']) for r in R)+' |'); print('|'+'---|'*(1+len(R))); print('| log ρ̃(0⁺)−log ρ̃_loc | '+' | '.join(('%.3f' if r['lnrho']-r['lnrho_loc']>.003 else '%.4f')%(r['lnrho']-r['lnrho_loc']) if r['order']=='first' else '0' for r in R)+' |'); print('| T k(s*⁻)/r₀ | '+' | '.join('%.3f'%r['kT'] if r['order']=='first' else '0' for r in R)+' |')
if __name__=='__main__':
    if sys.argv[1]=='table': table(sys.argv[2],sum([json.load(open(f)) for f in sys.argv[3:]],[])); sys.exit()
    from multiprocessing import Pool; w,out,npr=sys.argv[1],sys.argv[2],int(sys.argv[3]); A=sys.argv[4:]; F=lambda x:None if x=='inf' else float(x); R=[]
    if w=='two': J=[F(x) for x in A]; fn=two
    elif w=='detached': p=float(A[0]); J=[(p,F(x)) for x in A[1:]]; fn=detached
    else: p=float(A[0]); print('local analysis:',local(p)); J=[(p,F(x)) for x in A[1:]]; fn=expo
    with Pool(npr) as P:
        for r in P.imap_unordered(fn,J,chunksize=1):
            R.append(r); json.dump(R,open(out,'w'))
            if w=='detached': print('p=%g T=%s: largest jump at ln rho - ln rho_loc = %.3g, e=%.3g: T k/r0 %.4f | %.4f  D %.3g | %.3g'%(r['p'],r['T'],r['dlnrho'],r['e'],*r['kT'],*r['D']),flush=True)
            elif w=='two': print('T=%g two-sided: s=%.4f e=%.5f  T k/r(0): %.4f | %.4f  D: %.3g | %.3g'%(r['T'],r['s'],r['e'],*r['kT'],*r['D']),flush=True)
            else: print('p=%g T=%s: %s, ln rho~(0+)=%.4f (localised %.4f), T k(s*-)/r0=%.4f'%(r['p'],r['T'],r['order'],r['lnrho'],r['lnrho_loc'],r['kT']),' scan (ln rho - ln rho_loc, e, D, T k/r0):',[tuple('%.3g'%v for v in q) for q in r['scan']],flush=True)
