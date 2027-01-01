"""Checks for Secs. 2, 4.1 and 5.1 of solution.md: folds of the thin families, and strings of arbitrary shape around a hole.
(a) the thin-ring family (R,mu,chi) -> (M,J1,J2) has no fold;  (b) thin Saturns at fixed hole do have folds (extrema of M_r/J_r);
(c) exchange ring -> hole along r0 -> (1-e) r0 raises the entropy if T_r >= T_c and |Omega_c| <= 1 (sampled);
(d) (-det h)|K|^2 increases with r for orbits of c1 d_phi1 + c2 d_phi2 at any (r,theta) around Kerr-AdS5 if |Omega_i| <= 1 (sampled).
(a),(b) follow suggestions of reviews/review1.md."""
import numpy as np, sympy as sp, warnings, sys, os; warnings.filterwarnings('ignore'); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import mpmath as mp
# (a)
x=sp.symbols('x',positive=True); d=sp.factor(sp.together(sp.diff(sp.log(9*(1+x)**3/(x*(1+3*x)*(2+3*x))),x)/2)); print('(a) d ln(M/J1)/d(R^2) =',d)
assert sp.simplify(d+(1+7*x+9*x**2)/(x*(1+x)*(1+3*x)*(2+3*x)))==0
R,mu,ch=sp.symbols('R mu chi',positive=True); M=3*sp.pi*mu*R*(1+R**2)**sp.Rational(3,2); J=sp.pi*mu*R**2*sp.sqrt((1+3*R**2)*(2+3*R**2)); J2=2*sp.pi*R*mu**2*ch*sp.sqrt(2+3*R**2)
Jac=sp.factor(sp.simplify(sp.Matrix([M,J,J2]).jacobian([R,mu,ch]).det())); print('    d(M,J1,J2)/d(R,mu,chi) =',Jac); assert sp.simplify(Jac+12*sp.pi**3*mu**3*R**3*sp.sqrt(1+R**2)*(1+7*R**2+9*R**4)/sp.sqrt(1+3*R**2))==0
# (b)
def fam(rp,a,b,xs):
    Xa=1-a*a; y0=rp*rp; m=(y0+a*a)*(y0+b*b)*(1+y0)/(2*y0); gtt=lambda X:-(1+X)/Xa+2*m/((X+b*b)*Xa**2); gtp=lambda X:-2*m*a/((X+b*b)*Xa**2); gpp=lambda X:(X+a*a)/Xa+2*m*a*a/((X+b*b)*Xa**2); h=1e-6; c=[]
    D=lambda Z:gtp(Z)**2-gtt(Z)*gpp(Z)
    for fn in (gpp,gtp,gtt): c.append((D(xs*(1+h))*fn(xs*(1+h))-D(xs*(1-h))*fn(xs*(1-h)))/(2*h*xs))
    A,B,C=c; O=(-B+np.sqrt(B*B-A*C))/A; N=-(gtt(xs)+2*O*gtp(xs)+O*O*gpp(xs)); return O,np.where(N>0,O+2*N/(gtp(xs)+O*gpp(xs)),np.nan)
for rp,a,b in ((.1,0,0),(1.,0,0),(.3,.09,.09),(1.,.5,.3),(2.,.9,0)):
    xs=rp*rp*(1+np.logspace(-3,5,20001)); O,e=fam(rp,a,b,xs); k=np.isfinite(e); q=np.diff(e[k]); i=np.where(q[1:]*q[:-1]<0)[0]; print('(b) hole r+=%.2f a=%.2f b=%.2f: fold (extremum of M_r/J_r) at x/r+^2 ='%(rp,a,b),['%.3f'%(xs[k][j+1]/rp**2) for j in i],'Omega_ring there',['%.3f'%O[k][j+1] for j in i])
# (c)
import scan_thin_saturn as st
ix={k:i for i,k in enumerate(st.NAMES)}; rng=np.random.default_rng(11); n=200000; Rr=np.concatenate([o[1] for o in st.saturns(*st.sample(n,rng),10**rng.uniform(-4,np.log10(.3),n),0*np.ones(n),np.ones(n))]); c=lambda k:Rr[:,ix[k]]
O2c=np.abs(c('b'))*(1+c('rp')**2)/(c('rp')**2+c('b')**2); k=(np.abs(c('O1c'))<=1)&(O2c<=1); dS=(c('Mr')-c('O1c')*c('Jr'))/c('Tc')-2*c('Sr'); hot=c('Tr')>=c('Tc'); print('(c) thin Saturns with |Omega_c|<=1: %d, of these T_r>=T_c: %d, with dS<=0: %d'%(k.sum(),(k&hot).sum(),(k&hot&(dS<=0)).sum())); assert (k&hot&(dS<=0)).sum()==0
# (d) induced metric on orbits of K=d_t+O1 d_1+O2 d_2 and c=c1 d_1+c2 d_2 (Gibbons-Perry-Pope form, frame non-rotating at infinity)
def F(r,th,a,b,m,O1,O2,c1,c2,xp=np):
    s2,k2=xp.sin(th)**2,xp.cos(th)**2; Xa,Xb=1-a*a,1-b*b; Dt=1-a*a*k2-b*b*s2; rho2=r*r+a*a*k2+b*b*s2; lap=Dt*(1+r*r)/(Xa*Xb); g1,g2=(r*r+a*a)*s2/Xa,(r*r+b*b)*k2/Xb
    e=lambda t,p,q:Dt/(Xa*Xb)*t-a*s2/Xa*p-b*k2/Xb*q; G=lambda u,v:-lap*u[0]*v[0]+g1*u[1]*v[1]+g2*u[2]*v[2]+2*m/rho2*e(*u)*e(*v); K=(1,O1,O2); C=(0,c1,c2); kk,kc,cc=G(K,K),G(K,C),G(C,C); return (kc*kc-kk*cc)*(-kk),-kk
def sample(n,rng):
    rp=10**rng.uniform(-3,2,n); a=rng.choice([-1,1],n)*(1-10**rng.uniform(-3,0,n)); b=1-10**rng.uniform(-3,0,n); m=(rp**2+a*a)*(rp**2+b*b)*(1+rp**2)/(2*rp**2); r2=rp**2*(1+10**rng.uniform(-2,6,n)); al=rng.uniform(0,2*np.pi,n)
    return np.sqrt(r2),rng.uniform(0,np.pi/2,n),a,b,m,rng.uniform(-1,1,n),rng.uniform(-1,1,n),np.cos(al),np.sin(al)
T=lambda rp,a,b:rp*(1+rp*rp)*(1/(rp*rp+a*a)+1/(rp*rp+b*b))-1/rp
rng=np.random.default_rng(5); n=600000; p=sample(n,rng); h=1e-5; f1,N1=F(p[0]*(1+h),*p[1:]); f0,N0=F(p[0]*(1-h),*p[1:]); fm,Nm=F(*p); ok=(N1>0)&(N0>0)&(fm>0)&(f1>0)&(f0>0); g=(np.log(f1)-np.log(f0))/(2*h); err=1e-15*np.maximum(1,p[4]/np.maximum(Nm,1e-300))/h*50; sus=np.where(ok&~(g>err))[0]; bad=0
mp.mp.dps=50
for i in sus:
    q=[mp.mpf(float(z)) for z in (v[i] for v in p)]
    # exact rational data: recompute m from the stored doubles is not needed, the statement is tested for the metric with these parameters
    hh=mp.mpf(10)**-15; A,NA=F(q[0]*(1+hh),*q[1:],xp=mp); B,NB=F(q[0]*(1-hh),*q[1:],xp=mp)
    if NA>0 and NB>0 and A>0 and B>0 and (mp.log(A)-mp.log(B))/(2*hh)<=0: bad+=1
print('(d) %d orbits with K timelike, smallest d ln[(-det h)|K|^2]/d ln r (double precision, safe points) = %.3g; %d delicate points redone with 50 digits; violations: %d'%(ok.sum(),g[ok&(g>err)].min(),len(sus),bad)); assert bad==0
print('ALL CHECKS PASSED')
