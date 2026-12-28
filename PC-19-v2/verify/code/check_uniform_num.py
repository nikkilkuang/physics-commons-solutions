"""Numerical test of solution.md 2.8 (Corollary 2: uniformity along the LCF solutions; floating point; the proof does not use it).
For m = 1.5, 2, 3 (lambda = m+2, mu = m-1) all mirror-symmetric solutions with b(0) >= PMIN are computed and one prints
  T, max(a'^2+a^2), max(b'^2+b^2)          (fact (1): both <= 1),
  min b at interior critical points / b_*    (fact (2): >= 1),
  max a/b, and sup-distance of (a,b) from the sine-cone for t in [0.5, T-0.5]   (Claim D),
  nu_l = bottom of the spectrum of -(w chi')' - w r chi = nu (w/b^2) chi, w=a^2 b^m, for l = 2, 3.
nu_l is the gap of the mode equation (2.3) measured at the scale of G_0 = u_0^-2 g_0; uniformity needs it bounded below by a
positive constant along the sequence.  On the cone the spectrum starts at beta^2 [ (m+1)^2/4 + (m+1)(l-1)(l+2) ].
Usage: python3 check_uniform_num.py [PMIN]      (default 2e-4, about 40 s)"""
import numpy as np, sys
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.linalg import eigh_tridiagonal
def rhs(t,y,m):
    a,ap,b,bp=y; lam=m+2
    return [ap,a*((1-ap*ap)/a**2-m*ap*bp/(a*b)-lam),bp,b*((m-1)*(1-bp*bp)/b**2-2*ap*bp/(a*b)-lam)]
def shoot(p,m,dense=False):
    lam=m+2; t0=1e-3*p; b2=((m-1)/p-lam*p)/6; a3=(-lam-2*m*b2/p)/12
    y0=[t0+a3*t0**3,1+3*a3*t0**2,p+b2*t0**2,2*b2*t0]; ev=lambda t,y,m:y[1]; ev.terminal=True; ev.direction=-1
    return solve_ivp(rhs,(t0,10),y0,args=(m,),events=ev,rtol=1e-12,atol=1e-15,method='DOP853',dense_output=dense)
def gap(sol,m,l,n):
    """second-order finite differences in x=log t near the pole, mirror-even and mirror-odd parts on [0,T/2]"""
    lam=m+2; T=sol.t[-1]; s0=sol.t[0]; q=np.linspace(np.log(s0),np.log(T),n+1); t=np.exp(q); th=np.exp((q[1:]+q[:-1])/2); h=q[1]-q[0]
    a,ap,b,bp=sol.sol(t); A,_,B,_=sol.sol(th); w=a**2*b**m; W=A**2*B**m
    r=-l*(l+1)/a**2-4*(m+1)/m*(1-ap**2)/a**2+8*(m+1)*ap*bp/(a*b)-2*(m+1)*bp**2/b**2+(4*m+2)*lam/m
    c=W/th/h; vol=np.full(n+1,h); vol[0]=vol[-1]=h/2           # dt = t dx:  int w chi_t^2 dt = int (w/t) chi_x^2 dx
    d=-w*r*t*vol; d[:-1]+=c; d[1:]+=c; M=w/b**2*t*vol; out=[]
    for odd in (0,1):                                           # chi=0 at the pole end (chi=O(t^l)); free or zero at the mirror
        i=slice(1,n+1-odd); D=d[i]/M[i]; E=-c[1:n-odd]/np.sqrt(M[i][:-1]*M[i][1:])
        out.append(eigh_tridiagonal(D,E,select='i',select_range=(0,0))[0][0])
    return min(out)
if __name__=='__main__':
    PMIN=float(sys.argv[1]) if len(sys.argv)>1 else 2e-4; bad=0
    for m in (1.5,2.0,3.0):
        be=np.sqrt((m-1)/(m+1)); bst=np.sqrt(m*(m-1)/((m+1)*(m+2))); hom=np.sqrt((m-1)/(m+2)); al=1/np.sqrt(m+1)
        ps=np.exp(np.linspace(np.log(0.995*hom),np.log(PMIN),160)); f=lambda p:shoot(p,m).y[3,-1]; v=[f(p) for p in ps]
        roots=[brentq(f,ps[i+1],ps[i],xtol=1e-16,rtol=1e-13) for i in range(len(ps)-1) if v[i]*v[i+1]<0]
        print('m=%.1f  cone: a/b -> %.5f, bottom of the spectrum l=2: %.4f, l=3: %.4f;  b_*=%.4f'%(m,al/be,be**2*((m+1)**2/4+(m+1)*4),be**2*((m+1)**2/4+(m+1)*10),bst))
        for p in roots:
            s=shoot(p,m,True); T2=s.t[-1]; t=np.unique(np.concatenate([np.geomspace(s.t[0],T2,6000),np.linspace(s.t[0],T2,6000)])); t[-1]=T2; a,ap,b,bp=s.sol(t)
            crit=[b[i] for i in range(1,len(t)) if bp[i-1]*bp[i]<0]+[b[-1]]; k=t>0.5; d=max(np.abs(a[k]-al*np.cos(T2-t[k])).max(),np.abs(b[k]-be*np.cos(T2-t[k])).max())
            g=[gap(s,m,l,4000) for l in (2,3)]; g2=[gap(s,m,l,2000) for l in (2,3)]
            A1,B1=(ap**2+a**2).max(),(bp**2+b**2).max(); bad+=(A1>1+1e-9)+(B1>1+1e-9)+(min(crit)<bst)+(min(g)<=0)
            print("  b(0)=%.10f T=%.6f max(a'^2+a^2)-1=%+.1e max(b'^2+b^2)-1=%+.1e min b_crit/b_*=%.3f max a/b=%.5f dist sine-cone=%.1e nu_2=%.4f nu_3=%.4f (change on halving the grid %.0e)"%(p,2*T2,A1-1,B1-1,min(crit)/bst,(a/b).max(),d,g[0],g[1],max(abs(g[0]-g2[0]),abs(g[1]-g2[1]))))
    print('bounds hold in all cases' if not bad else 'VIOLATED %d'%bad); sys.exit(bool(bad))
