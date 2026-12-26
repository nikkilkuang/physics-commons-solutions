"""STEP A2 (rigorous).  Bound of the residuals r_q,r_H (certify_background.py) of the exact polynomials q_a,H_a on R x D1.
At M' equispaced times S_i everything is one-dimensional ball arithmetic (slices.py).  r is (anti)periodic and analytic in |Im S|<=s1, where
|r|<=B0 (certify_background.py); hence by trigonometric interpolation (M' odd, degree h=(M'-1)/2; for the antiperiodic r_H the same with shifted
frequencies)  sup_S|r(S,.)| <= Lam max_i|r(S_i,.)| + 4 B0 e^{-s1 h}/(1-e^{-s1}),  Lam=slices.lebesgue(M').
Also T_a = int_0^{2pi} (mu+mu B kap(S,1)) dS by the trapezoidal rule at the same nodes (aliasing error 4 pi B7 e^{-s1 M'}/(1-e^{-s1 M'})).
usage: certify_residual.py bgqH.txt background_cert.json out.json M' N prec nproc"""
import sys,time,json; from multiprocessing import Pool; import slices as sl; from fc import *
def node(a):
    i,M=a; f=sl.functions(2*arb.pi()*i/M,True); u=lambda x:float(x.upper())*(1+1e-12); return u(f['rq'].norm()),u(f['rH'].norm()),u(f['phx'].e),u(f['g'].e),u(f['kap'].e),u(f['I2']),(f['B']*sl.at1(f['kap'])+arb(0,f['kap'].e)*f['B']).str(120,more=True)
if __name__=='__main__':
    a=sys.argv; t0=time.time(); J=json.load(open(a[2])); M,N,prec,npr=map(int,a[4:8]); assert M%2==1; semi=tuple(J['semi']); s1=J['strip'][0]/J['strip'][1]; B0=max(J['residual_q'],J['residual_H'])
    with Pool(npr,sl.init,(a[1],semi,N,prec)) as p: R=p.map(node,[(i,M) for i in range(M)],chunksize=4)
    r=np.array([x[:6] for x in R]); sl.init(a[1],semi,20,prec); mu=sl.G['mu']; al7=4*np.pi*J['norm_D1']['m7']*np.exp(-s1*M)/(1-np.exp(-s1*M)); Ta=2*arb.pi()*mu*(1+sum((arb(x[6]) for x in R),arb(0))/M)+arb(0,al7*1.001); print('T_a =',Ta.str(70),'  mu_a =',mu.str(70,radius=False))
    m=r.max(0); Lam=sl.lebesgue(M); al=4*B0*np.exp(-s1*(M-1)/2)/(1-np.exp(-s1)); eps=(Lam*max(m[0],m[1])+al)*(1+1e-9)
    print('nodes %d N %d: max residual at nodes q %.2e H %.2e; errors phi_x %.1e g %.1e kappa %.1e; sup 1/a0^2 %.1f; aliasing %.1e  =>  sup_{R x D1}|r| <= %.3e   %.0fs'%(M,N,*m[:5],m[5],al,eps,time.time()-t0)); json.dump(dict(eps_residual=eps,nodes=M,N=N,max_nodes=list(m[:2]),aliasing=al,semi=semi,T_a=Ta.str(90),mu_a=mu.str(90,radius=False)),open(a[3],'w'))
