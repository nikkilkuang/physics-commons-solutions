"""Referee D: independent check of (8.7) at finite delta (an exact identity).
Graphs f1<f2 on [-r,r]; velocity = graphs only (u^ext=0), so e_i consists of the end-point terms B_ik.
(A) P' from the undifferentiated velocity: P' = sum_i int W_i d_tau(psi~_i) dX + delta^(-1/2) sum_i int psi~_i'' (V_i + ct F_i') dX
(B) P' from (8.7): sum_k int W_k E_k + sum_ik s_k th_k int psi~_i' Q_ik + sum e_i.
psi_i arbitrary Schwartz functions, d_tau psi_i DEFINED by (8.2)."""
import numpy as np
from scipy.special import gamma
gl,gw=np.polynomial.legendre.leggauss(16)
def comp(e):
    e=np.asarray(e); a=e[:-1,None]; b=e[1:,None]; return ((a+b)/2+(b-a)/2*gl).ravel(), ((b-a)/2*gw).ravel()
def graded(x,L,extra=()):          # nodes on [-L,L] graded geometrically at x
    g=[-L,L,x]+[t for t in extra if -L<t<L]
    h=2*L
    while h>1e-12:
        for y in (x-h,x+h):
            if -L<y<L: g.append(y)
        h/=2.2
    g=np.unique(np.array(g)); y,w=comp(g); ok=np.abs(y-x)>0; return y[ok],w[ok]
def test(al,th,d,seed=0):
    r=1.0; L=r/d; sg=(-1.,1.); K=lambda X,Y:(X*X+Y*Y)**(-al)
    dY=lambda X,Y:-2*al*Y*(X*X+Y*Y)**(-al-1)
    rng=np.random.default_rng(seed); c=rng.uniform(-1,1,12)
    # F_i(X)=f_i(delta X)/delta, f1(0)=0, f2(0)=delta(1+..), smooth; bumps b_i d^(3/2) phi_i(x/d) with phi_i = gaussian type
    p=[lambda x:.10*c[0]*x+.25*c[1]*x**2+.2*c[2]*x**3, lambda x:d*(1+.2*c[3])+.10*c[4]*x+(.6+.2*c[5])*x**2+.1*c[6]*x**3]
    p1=[lambda x:.10*c[0]+.5*c[1]*x+.6*c[2]*x**2, lambda x:.10*c[4]+2*(.6+.2*c[5])*x+.3*c[6]*x**2]
    p2=[lambda x:.5*c[1]+1.2*c[2]*x, lambda x:2*(.6+.2*c[5])+.6*c[6]*x]
    w=[(.5,1.1,.4),(.6,.9,-.5)]    # amplitude, inverse width, shift ; bump = amp*exp(-(s(X-m))^2)
    B=lambda i,X:w[i][0]*np.exp(-(w[i][1]*(X-w[i][2]))**2)
    B1=lambda i,X:B(i,X)*(-2*w[i][1]**2*(X-w[i][2])); B2=lambda i,X:B(i,X)*((2*w[i][1]**2*(X-w[i][2]))**2-2*w[i][1]**2)
    f10=p[0](0.)+d**1.5*B(0,0.)
    F=lambda i,X:(p[i](d*X)+d**1.5*B(i,X)-f10)/d
    Fp=lambda i,X:p1[i](d*X)+d**.5*B1(i,X)
    W=lambda i,X:d**.5*p2[i](d*X)+B2(i,X)
    # test functions: psi_i = gaussian*trig
    q=[(1.,.8,.3,.9),(.7,.6,-.4,1.2)]
    def psi(i,X,m):
        A,s,m0,k=q[i]; z=A*np.exp(-(s*(X-m0))**2+1j*k*X); l=-2*s*s*(X-m0)+1j*k
        return (z if m==0 else z*l if m==1 else z*(l*l-2*s*s) if m==2 else z*(l**3-6*s*s*l)).real
    R=2.5
    # smooth cut-off chi: 1 on [-1,1], 0 outside [-2,2]
    def chi(X,m):
        t=np.abs(X)-1; out=[np.where(t<=0,1.,0.)*1.,0*X,0*X]
        I=(t>1e-9)&(t<1-1e-9); u=t[I]; g=lambda s:np.exp(-1/s)
        a,b=g(1-u),g(u); a1=-a/(1-u)**2; b1=b/u**2; a2=a/(1-u)**4-2*a/(1-u)**3; b2=b/u**4-2*b/u**3
        S=a+b; S1=a1+b1; S2=a2+b2; v=a/S; v1=(a1*S-a*S1)/S**2; v2=(a2*S-a*S2)/S**2-2*S1*(a1*S-a*S1)/S**3
        out[0][I]=v; o1=np.zeros_like(X); o2=np.zeros_like(X); o1[I]=v1*np.sign(X[I]); o2[I]=v2; return (out[0],o1,o2)[m]
    ch=lambda X,m:chi(X/R,m)/R**m
    pt=lambda i,X,m: sum((1,m if m<2 else 2,1)[j]*ch(X,j)*psi(i,X,m-j) for j in range(m+1))
    a=-np.sqrt(np.pi)*gamma(al-.5)/gamma(al); lam=(0.,(th[0]+th[1])*a)
    Kc=lambda i,k,X:(X*X+(0. if i==k else 1.))**(-al)
    X,wX=comp(np.linspace(-2*R,2*R,61))      # outer nodes on supp chi_R
    # (K_ik*psi_i')(X) for all nodes
    def conv(i,k,x):
        y,wy=graded(x,60.,np.linspace(-20,20,41)); return np.sum(wy*Kc(i,k,x-y)*psi(i,y,1))
    KP=np.array([[[conv(i,k,x) for x in X] for k in (0,1)] for i in (0,1)])
    dt=np.array([sg[k]*th[k]*(KP[0,k]+KP[1,k])-lam[k]*psi(k,X,1) for k in (0,1)])        # (8.2)
    y0,w0=graded(0.,L,np.linspace(-20,20,41)); ct=sum(sg[k]*th[k]*np.sum(w0*K(y0,F(0,0.)-F(k,y0))) for k in (0,1))
    V=np.zeros((2,len(X))); Lam=np.zeros((2,len(X))); Q=np.zeros((2,2,len(X))); EB=np.zeros((2,len(X)))
    for j,x in enumerate(X):
        y,wy=graded(x,L,np.append(np.linspace(-20,20,41),0.))
        for i in (0,1):
            for k in (0,1):
                D=F(i,x)-F(k,y); KK=K(x-y,D); V[i,j]+=sg[k]*th[k]*np.sum(wy*KK*(Fp(k,y)-Fp(i,x)))
                Lam[i,j]+=sg[k]*th[k]*np.sum(wy*KK); Q[i,k,j]=d**-.5*np.sum(wy*dY(x-y,D)*(Fp(k,y)-Fp(i,x))**2)
                EB[i,j]+=sg[k]*th[k]*(K(x-L,F(i,x)-F(k,L))*(Fp(k,L)-Fp(i,x))-K(x+L,F(i,x)-F(k,-L))*(Fp(k,-L)-Fp(i,x)))
    Lam-=ct
    A=sum(np.sum(wX*W(i,X)*ch(X,0)*dt[i]) for i in (0,1))+d**-.5*sum(np.sum(wX*pt(i,X,2)*(V[i]+ct*Fp(i,X))) for i in (0,1))
    # (B): int W_k E_k  = int W_k chi_R [d_tau psi_k] ... assembled literally from the definition of E_k
    Z,wZ=comp(np.unique(np.concatenate((np.linspace(-2*R,2*R,41),np.linspace(-L,-2*R,60),np.linspace(2*R,L,60)))))     # X' on J
    kt=np.zeros((2,2,len(Z)))
    for m,z in enumerate(Z):
        x,wx=graded(z,2*R,np.linspace(-2*R,2*R,31)) if abs(z)<2*R else comp(np.unique(np.concatenate((np.linspace(-2*R,2*R,31),np.sign(z)*(2*R-4*R*2.2**-np.arange(1.,30)))) ))
        for i in (0,1):
            g=wx*pt(i,x,1)
            for k in (0,1): kt[i,k,m]=np.sum(g*K(x-z,F(i,x)-F(k,z)))
    T1=0.
    for k in (0,1):
        for i in (0,1):
            T1+=sg[k]*th[k]*(np.sum(wX*W(k,X)*ch(X,0)*KP[i,k])-np.sum(wZ*W(k,Z)*kt[i,k]))
        T1+=np.sum(wX*W(k,X)*(Lam[k]*pt(k,X,1)-lam[k]*ch(X,0)*psi(k,X,1)))
    T2=sum(sg[k]*th[k]*np.sum(wX*pt(i,X,1)*Q[i,k]) for i in (0,1) for k in (0,1))
    T3=d**-.5*sum(np.sum(wX*pt(i,X,1)*EB[i]) for i in (0,1))
    print(f"alpha={al:.4f} th={th} delta={d:g}: (A) {A:+.10f}  (B) {T1+T2+T3:+.10f}   [W E: {T1:+.6f}, Q: {T2:+.6f}, e: {T3:+.6f}]  diff {A-T1-T2-T3:+.1e}",flush=True)
if __name__=='__main__':
    for s,(al,th,d) in enumerate([(1/6,(1.,2.),.05),(.1,(1.,1.),.03),(.05,(2.,1.),.05),(1/6,(-1.,-1.5),.02),(1/6,(1.,-1.),.05)]): test(al,th,d,s)
