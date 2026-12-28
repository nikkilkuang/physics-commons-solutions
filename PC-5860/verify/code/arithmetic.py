"""Small divisors at a resonance to astronomically large order.
Input: file with digits of z_{l0,n0}.  alpha=pi/(2 K(-delta) sqrt(E)).  2(k n0-gamma_l)=p-alpha q-kap/q+O(q^-3), p=2 k n0+1, q=2l+1, kap=2 Rbar/alpha,
Rbar=mean of Q-Q_ref over the strip.  (H2): |k n0-alpha m|; (H1): |k n0-gamma_l|.
All (p,q) with |p-alpha q|<Kc/q are of the form p=r h_i+s h_{i-1}, q=r k_i+s k_{i-1} (h_i/k_i convergents) with r|s|<2Kc or s=0; they are enumerated.
step = n0 (default; Theorem A, parts 1 and 2: exponents k n0) or 1 (Theorem A, part 3: all integer exponents k, k=n0 excluded in (H1)).
usage: arithmetic.py file n0 digits [step]"""
import sys, math
from flint import arb, acb, ctx, fmpz
def params(z): lam=3*(1-z)/(3+z); d=z*(1-z)/(3+z); return lam,d,z-lam
def alpha(z): lam,d,E=params(z); return arb.pi()/2/acb(-d).elliptic_k().real/E.sqrt()
def Rbar(z):
    """mean of Q over the period pi/alpha on a line parallel to the real axis = mean of Q-Q_ref (solution.md, (7.2)); m=-d, K,E complete elliptic integrals:
    Rbar=[4-4d-3lam-E/4+(15/4)(1+d-2 E(m)/K(m))]/E   (Q is a Lame potential of index 3/2, solution.md (1.5))"""
    lam,d,E=params(z); K=acb(-d).elliptic_k().real; Ec=acb(-d).elliptic_e().real
    return (4-4*d-3*lam-E/4+arb(15)/4*(1+d-2*Ec/K))/E
def cf(a,N):
    out=[]; 
    while len(out)<N:
        fl=a.floor(); t=fl.unique_fmpz()
        if t is None: break
        out.append(int(t)); a=a-t
        if a.rel_accuracy_bits()<40: break
        a=1/a
    return out
def analyse(zstr,n0,digits,verbose=True,step=None):
    """returns dict(alpha,kappa,number of partial quotients,largest,(H2) minimum,(H1) minimum,log10 of range)"""
    ctx.prec=int(digits*3.3219)+20; st=step or n0
    z=arb(zstr.strip()[:digits+2]); z=arb(z.mid(),arb(10)**(-digits+5)); al=alpha(z); kapb=2*Rbar(z)/al; kap=float(kapb)
    A=cf(al,10**7); big=max(A[1:])
    h0,h1,k0,k1=1,A[0],0,1; Kc=abs(kap)+1.0; worst=(9,0,None); best2=(9,0,None); n=0
    S=int(2*Kc)+1; lead=float(al)
    for i in range(1,len(A)-3):
        a=A[i]
        for r in range(0,min(a+1,4000)+1):
            for s in range(-S,S+1):
                if r and abs(r*s)>=2*Kc+2 and s!=0: continue
                if r==0 and s<=0: continue
                p=r*h1+s*h0; q=r*k1+s*k0
                if q<5 or p<3: continue
                e=None
                if p%st==0:                                                      # (H2): |k step-alpha m|, p=k step, q=m
                    e=al*q-p; kk=p//st; v=float((abs(e)*kk).mid())
                    if v<best2[0]: best2=(v,len(str(kk))-1,kk if kk<10**9 else None)
                if p%2 and q%2 and (p-1)%(2*st)==0 and p>2*n0+1:                 # (H1): p=2k step+1, q=2l+1
                    if e is None: e=al*q-p
                    v=float((-e*q).mid())
                    if abs(v)<Kc+1:
                        n+=1; g=abs(v-kap)/2/(2*st)*lead                          # k*|k step-gamma_l| ~ (p/q)|v-kap|/(4 step)
                        if g<worst[0]: worst=(g,len(str(p))-1,(p-1)//(2*st) if p<10**9 else None)
        h0,h1,k0,k1=h1,a*h1+h0,k1,a*k1+k0
    out=dict(alpha=al,kappa=kap,nq=len(A),big=big,idx=A.index(big),first=A[:25],H2=best2,H1=worst,near=n,range=len(str(k1))-1)
    if verbose:
        print('alpha =',al.str(50,radius=False),' kappa =',kapb.str(30,radius=False)); print('partial quotients certified from the digits:',len(A),' first:',A[:25],' largest:',big,'at index',out['idx'])
        print('largest convergent denominator: 10^%d'%out['range']); print('step %d: (H2) min over all k,m in range of k*|k step-alpha m| = %.4e at k~10^%d'%((st,)+best2[:2]),best2[2] or '')
        print('(H1) near-coincidences tested: %d ; min of k*|k step-gamma_l| (large-l formula) = %.4e at p~10^%d'%((n,)+worst[:2]),worst[2] or '')
    return out
if __name__=='__main__': analyse(open(sys.argv[1]).read(),int(sys.argv[2]),int(sys.argv[3]),step=int(sys.argv[4]) if len(sys.argv)>4 else None)
