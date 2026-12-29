# item 3: Proposition B.6(b), own check of the data (sympy + mpmath)
import sympy as sp, mpmath as mp
mu,nu=sp.symbols('mu nu',real=True)
for s in (1,-1):
    u=(sp.cosh(mu)-s*sp.cos(nu))**sp.Rational(-1,2)
    L=sp.diff(u,mu,2)+sp.diff(sp.sin(nu)*sp.diff(u,nu),nu)/sp.sin(nu)
    print('Delta_h u - u/4 =',sp.simplify(L-u/4))
# bispherical coordinates: (cosh mu - cos nu)^-2 h is flat -> psi=Phi*(cosh mu-cos nu)^(1/2) harmonic; second end at (0,pi): psi=Phi*(cosh mu+cos nu)^(1/2) -> c
mp.mp.dps=30; m0,c=mp.mpf(3),mp.mpf(1)/2
def Phi(m,n): return sum((mp.cosh(m+2*k*m0)-mp.cos(n))**-0.5+c*(mp.cosh(m+2*k*m0)+mp.cos(n))**-0.5 for k in range(-40,41))
# coordinate sphere |X|=L in the second end: X = inversion image; |X|^2 = (cosh mu - cos nu')/(cosh mu + cos nu') type with nu'=pi-nu: |X|^2=(cosh mu+cos nu'')/(cosh mu-cos nu''), nu''=pi-nu
def pt(L,a):  # point with |X|=L, polar angle a; X3 + i X_rho = i cot((nu''+ i mu)/2)-type formula: use  X3=sinh mu/(cosh mu-cos nu''), Xr=sin nu''/(cosh mu - cos nu'')
    X3,Xr=L*mp.cos(a),L*mp.sin(a); w=mp.mpc(X3,Xr); z=mp.log((w+1)/(w-1)); return z.real,-z.imag   # mu, nu''
def psi(L,a):
    m,n=pt(L,a); return Phi(m,mp.pi-n)*(mp.cosh(m)-mp.cos(n))**mp.mpf(0.5)
for L in (20,100):
    H=[]
    for a in (0.3,1.0,mp.pi/2,2.5):
        ps=psi(L,a); d=mp.diff(lambda s:psi(s,a),L); H.append(-(2/mp.mpf(L)+4*d/ps)/ps**2)    # mean curvature w.r.t. the normal that points away from the second end
    print('L=%d: psi=%s, H_Sigma (normal into M) = %s'%(L,mp.nstr(ps,8),[mp.nstr(h,6) for h in H]),' symmetric under mu->-mu:',mp.nstr(psi(L,0.4)-psi(L,mp.pi-0.4),3))
