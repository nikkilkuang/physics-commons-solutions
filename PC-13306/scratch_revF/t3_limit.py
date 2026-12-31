# own test: dI_i/dtau computed from the undifferentiated velocities of two arcs with bumps, against the claimed linear limit
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import gamma, kv
gx,gw=leggauss(20)
def panels(edges):
    e=np.asarray(edges);a=e[:-1];b=e[1:]
    x=(0.5*(a+b)[:,None]+0.5*(b-a)[:,None]*gx).ravel(); w=(0.5*(b-a)[:,None]*gw).ravel(); return x,w
def setup(al,th,dl,sl,b1,b2,r=0.5):
    sg=(-1,1)
    # bumps and test functions (Gaussian type, own choice)
    B1=lambda X:np.exp(-(X-0.4)**2); B1p=lambda X:-2*(X-0.4)*B1(X)
    B2=lambda X:np.exp(-(X+0.3)**2/1.3)*np.cos(X); 
    def B2p(X): return np.exp(-(X+0.3)**2/1.3)*(-np.sin(X)-2*(X+0.3)/1.3*np.cos(X))
    c1,c2=-0.6,0.8                                   # curvatures of the base arcs
    F=[lambda X:sl*X+c1*dl*X*X/2+b1*dl**0.5*B1(X), lambda X:1+sl*X+c2*dl*X*X/2+0.3*dl**2*X**3+b2*dl**0.5*B2(X)]
    Fp=[lambda X:sl+c1*dl*X+b1*dl**0.5*B1p(X), lambda X:sl+c2*dl*X+0.9*dl**2*X**2+b2*dl**0.5*B2p(X)]
    return sg,F,Fp,(B1,B2,c1,c2)
def run(al,th,dl,sl=0.0,b1=0.7,b2=0.5,r=0.5):
    sg,F,Fp,(B1,B2,c1,c2)=setup(al,th,dl,sl,b1,b2,r)
    K=lambda X,Y:(X*X+Y*Y)**(-al)
    L=r/dl
    # shift F so that F_1(0)=0 is not needed: frame uses F_1(0)
    geo=np.concatenate([[0],np.geomspace(1e-7,0.4,28),np.arange(0.8,14.1,0.4),np.geomspace(14.5,2*L+10,60)])
    def vel(X0,Y0,which):  # u_1 (which=0) or int K Fp (which=1) at the point (X0,Y0), separately k=0,1  (scaled)
        out=[]
        for s in (+1,-1):
            pass
        return out
    def quad_line(X0,g):
        tot=0
        for s in (1,-1):
            lim=L-s*X0
            e=geo[geo<lim]; e=np.append(e,lim)
            y,w=panels(e); tot+=np.sum(w*g(X0+s*y))
        return tot
    Xn,Wn=panels(np.linspace(-9,9,37))
    psi=lambda X:np.exp(-(X-0.2)**2/1.7)*(1+0.5*X)
    # derivatives of psi via hermite-like exact differentiation with numpy polynomials: psi=P(X)exp(-(X-m)^2/s)
    P=np.polynomial.polynomial.Polynomial([1,0.5]); m=0.2;s=1.7
    def D(P): return P.deriv()-np.polynomial.polynomial.Polynomial([-m,1])*(2/s)*P
    P1=D(P);P2=D(P1);P3=D(P2)
    E=np.exp(-(Xn-m)**2/s)
    ps1,ps2,ps3=P1(Xn)*E,P2(Xn)*E,P3(Xn)*E
    # c' scaled: u_1(c,f_1(c)) = delta^{1-2al} * sum sg th int K dX'
    F10=F[0](0.0)
    up=sum(sg[k]*th[k]*quad_line(0.0,lambda Xp:K(Xp,F10-F[k](Xp))) for k in (0,1))
    res=[]
    for i in (0,1):
        v=np.array([sum(sg[k]*th[k]*quad_line(x,lambda Xp:K(x-Xp,F[i](x)-F[k](Xp))*(Fp[k](Xp)-Fp[i](x))) for k in (0,1)) for x in Xn])
        # dI/dtau = dl^{-1/2} { int v psi'' - up int F_i psi''' }   (all powers: v_i=dl^{1-2al} v, f=dl F)
        # dl^{2al} * dl^{-1/2} * dl^{1-2al} * dl^{-1} = dl^{-1/2}
        res.append(dl**-0.5*(np.sum(Wn*v*ps2)-up*np.sum(Wn*F[i](Xn)*ps3)))
    # claimed limit
    xi=np.linspace(1e-6,14,14001); dx=xi[1]-xi[0]
    p=2*gamma(1-2*al)*np.sin(np.pi*al)*xi**(2*al-1); q=2*np.sqrt(np.pi)/gamma(al)*(xi/2)**(al-.5)*kv(.5-al,xi); a=-np.sqrt(np.pi)*gamma(al-.5)/gamma(al)
    ft=lambda h:np.array([np.sum(Wn*h*np.exp(-1j*x*Xn)) for x in xi])
    # W_i -> b_i B_i''
    Wh=[-xi**2*b1*ft(B1(Xn)),-xi**2*b2*ft(B2(Xn))]
    pm=np.conj(ft(psi(Xn)))   # psi^(-xi)
    A=[[th[0]*p,-th[1]*q],[th[0]*q,-th[1]*p+(th[0]+th[1])*a]]
    lim=[]
    for i in (0,1):
        d=-1j*xi*(A[i][0]*Wh[0]+A[i][1]*Wh[1])
        w=np.ones_like(xi)*dx; w[0]=w[-1]=dx/2
        lim.append(np.real(np.sum(w*d*pm))/np.pi)
    return res,lim
for al,th in ((1/6,(1,1.5)),(0.1,(1,1)),(1/6,(1,-1))):
    for dl in (1e-3,1e-4,1e-5,1e-6,1e-7):
        R,Lm=run(al,th,dl)
        print(f'al={al:.3f} th={th} dl={dl:.0e}  dI1/dtau={R[0]:+.6f} lim {Lm[0]:+.6f} diff {R[0]-Lm[0]:+.1e} | dI2/dtau={R[1]:+.6f} lim {Lm[1]:+.6f} diff {R[1]-Lm[1]:+.1e}  dl^(2al)={dl**(2*al):.1e}')
