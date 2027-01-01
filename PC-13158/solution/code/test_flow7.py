"""Exact checks of the flow equations of at7.py at the two ends of the Ashkin-Teller line.   usage: test_flow7.py
 (i)  KT point (x_p=1/2, SU(2)xSU(2) current algebra at level 1).  The line w=sqrt2 g-g^2/2 (kind 'm') is SU(2)-symmetric.  O and the (1,2) operator belong to the multiplet (3/2,1/2), which splits into J=2 and J=1.
      The first-order anomalous dimensions (coefficient of g along the line) must be proportional to C_J-C_{3/2}-C_{1/2}, i.e. J=2 : J=1 = (6-15/4-3/4):(2-15/4-3/4) = -3/5, and the second-order matrix must commute with the first-order one.
 (ii) four-state Potts point: S4 symmetry on the same line of kind 'e': x_sigma=x_p to every order in g."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np,at7,theory as th
R2=2**.5
def line(eps): return R2*eps-eps*eps/2      # w(g)
def matrix(eps):
    """anomalous-dimension matrix of (O normalised, (1,2)) from the function beta() of at7.py at w=line(eps), minus its value 1/2 at g=0 (dimension minus 2)"""
    w=line(eps); y=(2+w)/16; x=1/(16*y); N=(1-2*x)**2/(2*(1+x)); s=np.sqrt(N); d=1e-6; o=[]
    b0=at7.beta('m',[y,eps,0.,0.,0.,0.,0.])
    for G,h in ((d/s,0.),(0.,d)):      # unit vectors of the normalised pair
        b=at7.beta('m',[y,eps,G,0.,0.,0.,h]); o.append(((b[2]-b0[2])*s/d,(b[6]-b0[6])/d))
    A=-np.array(o).T; dy=b0[0]; dx=-dy/(16*y*y); lnN=-4/(1-2*x)-1/(1+x)      # beta() is for gam=gamhat/sqrt N: remove the running of N
    A[0,0]-=.5*lnN*dx; return A-np.eye(2)*.5
if __name__=='__main__':
    e=np.array([.002,.004,.006,.008,.01]); M=np.array([matrix(t) for t in e]); c1=np.zeros((2,2)); c2=np.zeros((2,2))
    for i in range(2):
        for j in range(2): p=np.polynomial.polynomial.polyfit(e,M[:,i,j]/e,3); c1[i,j],c2[i,j]=p[0],p[1]
    ev=np.linalg.eigvalsh((c1+c1.T)/2); print('(i) KT point, SU(2)'); print('  order g   :',np.round(c1,5).tolist(),' eigenvalues',np.round(ev,5),' ratio %.5f (exact -3/5)'%(ev[0]/ev[1] if abs(ev[0])<abs(ev[1]) else ev[1]/ev[0]))
    print('  order g^2 :',np.round(c2,5).tolist()); print('  commutator of the two matrices: largest element %.1e;  off-diagonal/(difference of the diagonal): %.5f, %.5f'%(np.max(abs(c1@c2-c2@c1)),c1[0,1]/(c1[1,1]-c1[0,0]),c2[0,1]/(c2[1,1]-c2[0,0])))
    f=lambda j,g:(lambda w:th.Xl('e',j,(2+w)/16)+(R2*4**(-(2+w))*g if j=='s' else 0.)+th.Dv(j,w)*g*g)(line(g)); print("(ii) four-state Potts point, S4"); g=np.array([.001,.002,.003,.004])
    for j,n in (('s','x_sigma'),('p','x_p')): p=np.polynomial.polynomial.polyfit(g,[(f(j,t)-.125)/t for t in g],2); print(f'  {n:8s}: 1/8 {p[0]:+.7f} g {p[1]:+.6f} g^2')
