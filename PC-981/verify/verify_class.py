"""Certified value of r|h_r| at the label b=1.05 on the cone u=-1 (phase S=0) of the Choptuik solution: the class U_AF of Theorem 6 (r|h_r|<0.18 for r>=x_b) is non-empty.
Also the radii x_*(0,1), x_b=x_*(0,b) and 2m/r at the label b.
Second part (used in Theorem 3(a)): lower bound over all phases of x_*(S,b)/x_*(S,1), from the polynomials of order 0 in manifold_A.npz (distance to y_* in q: <3e-13, correction.py);
and, not rigorous, the range over a period of the scaled radius r/|u| of the past light cone and of the label b.     usage: verify_class.py bgqH.txt existence.json   (manifold_A.npz in the same directory)"""
import sys,os,json,numpy as np; import slices as sl,fc; from flint import arb; from numpy.polynomial import chebyshev as C,legendre as Le
a=sys.argv; dy=json.load(open(a[2]))['dist_y']; sl.init(a[1],(85,1000),320,170); f=sl.functions(arb(0)); at=lambda p:sum(p.c,arb(0))+arb(0,float(p.e.upper())*1.0001); x=sl.eta_(f['a0']); xb=at(x); q=at(f['q']); He=at(sl.der(f['H'])); x1=sl.at1(x); d=arb(0,1e6*dy)      # |y_*-y_a|<=dy on D: values and eta-derivatives on [0,b] change by <1e6 dy
n=abs((He+d)*(xb+d)/(q+d)); w=2*(xb+d)*(at(f['kap'])+arb(0,1e12*dy))/(at(f['g'])+arb(0,1e12*dy))
print('x_*(0,1) =',(x1+d).str(20),'  x_b =',(xb+d).str(20)); print('r|h_r| at r=x_b, u=-1:',n.str(20),'  2m/r:',w.str(20),'   <0.18:', 'OK' if n<arb('0.18') else 'FAILS')
# ratio of the radii of the labels b and 1
m=np.load(os.path.join(os.path.dirname(a[2]),'manifold_A.npz')); mu=float(m['mu']); P=16; h=np.pi/P; N=1024; w1=2/1.05-1; R=[]; t=np.linspace(-1,1,N+1); X=[C.chebint(m['q%d'%i][0],lbnd=-1,axis=1)*1.05/2 for i in range(P)]
for c in X:
    c1,cb=c @ C.chebvander([w1],c.shape[1]-1)[0],c.sum(1); V=C.chebvander(t,len(c1)-1); x1,xb=V@c1,V@cb; d=lambda z:float(abs(C.chebder(z)).sum())/N+1e-11; R.append(float(((xb-d(cb))/(x1+d(c1))).min()))      # values at N+1 nodes; distance to the next node <=1/N in the variable t, |T_l|<=1; 1e-11: rounding and distance to y_*
print('x_*(S,b)/x_*(S,1) >= %.5f for all S'%(min(R)-5e-6))
y,wt=Le.leggauss(120); I=lambda f:Le.legint(Le.legfit(y,f,50),lbnd=-1)*h; L0=U0=0.; Q=[]
for i,c in enumerate(X):
    q,k=m['q%d'%i][0],m['k%d'%i][0]; B=2*C.chebval(y,q@(-1.)**np.arange(q.shape[1])); L=mu*(1+B*C.chebval(y,k @ C.chebvander([w1],k.shape[1]-1)[0])); A=I(L); ls=L0+Le.legval(y,A); L0+=Le.legval(1.,A); G=I(mu*np.exp(-ls)*B); Q.append((np.exp(-ls),U0+Le.legval(y,G),C.chebval(y,c @ C.chebvander([w1],c.shape[1]-1)[0]),C.chebval(y,c.sum(1)))); U0+=Le.legval(1.,G)
sg,U,x1,xb=map(np.concatenate,zip(*Q)); u=U0/(1-np.exp(-L0))-U; print('not rigorous: T=%.12f; r/|u| over a period: past light cone %.4f..%.4f, label b %.4f..%.4f'%(L0,(sg*x1/u).min(),(sg*x1/u).max(),(sg*xb/u).min(),(sg*xb/u).max()))
