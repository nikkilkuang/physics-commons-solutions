"""Numbers of Section 10.6 [numerical, not part of the proof]: the same horizons from three codes.  usage: python3 compare_codes.py [3|4|5]
 1. u1solver.py : (1.7)-(1.9) on S^3, all metric components, DeTurck gauge, one U(1) assumed (n=3: K=40, n=4: K=45)     2. capnum.py : general reduced system of Lemma 10.1(a), 4 functions, K=100
 3. capt.py : reduced system (10.3), 3 functions, K=130.   In each code one or two further Newton steps are made from the stored solution before the invariants are evaluated."""
import sys,numpy as np
n=int(sys.argv[1]) if len(sys.argv)>1 else 4
import capnum,capt
f={3:'sol_n3_K40.npz',4:'sol_n4_K45.npz'}.get(n)
if f:
    from u1solver import *; from cont import res; from refine import invariants
    z=np.load(f); a,p,q,K=float(z['a']),int(z['p']),int(z['q']),int(z['K']); S=Sector(p,q,K); u=z['u']; ref=refconn(S,S.project_fields(family_vals(S,a*a,1/a**2)))
    print('DeTurck      n=%d K=%d  |residual| %.1e  Vol/2pi^2 %.10f  <Gam> %.10f'%((n,K,np.linalg.norm(res(S,u,ref,1.0)))+invariants(S,u,1.0)[:2])); sys.stdout.flush()
z=np.load('cap_n%d_K100.npz'%n); S=capnum.Cap(n,1,100); u=capnum.newton(S,z['u'],it=2,verbose=False); I=S.info(u); J=S.jets(u); V=S.L*np.exp(J[1,0]-J[0,0]); al=J[3,0]
print('4 functions  n=%d K=100 L2 residual %.1e  Vol/2pi^2 %.10f  <Gam> %.10f  max| |K|^2+A(K)^2-4n |/4n = %.1e'%(n,I['res2'],I['vol'],I['Gav'],abs(V**2+al**2-4*n).max()/(4*n))); sys.stdout.flush()
z=np.load('capt_n%d_K130.npz'%n); S=capt.Capt(n,1,130,float(z['bt']),float(z['bs'])); u=capt.newton(S,z['u'],it=2,verbose=False); I=S.info(u)
print('3 functions  n=%d K=130 L2 residual %.1e  Vol/2pi^2 %.10f  <Gam> %.10f  max|r| %.4f'%(n,I['res2'],I['vol'],I['Gav'],I['rmax']))
