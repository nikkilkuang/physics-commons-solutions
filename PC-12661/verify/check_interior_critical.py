# (written by an AI reviewer of Part II)
# Lemma 11.2, interior critical point: O = half plane minus a disc, whole boundary = axis (M = R^3 # S^2xS^1), arbitrary U.
import numpy as np
from scipy.optimize import brentq
rc,a=3.0,1.4; d=np.sqrt(rc**2-a**2); r0=(rc+a-d)/(rc+a+d); s0=np.log(r0)
n=np.arange(1,80); an=r0**n/(r0**n-r0**(-1.0*n))
def Zb(w):   # returns Zbar, Zbar', Zbar'' as functions of omega=s+i theta
    e=np.exp(w); q=1-e
    Z=d*(1+e)/q; Z1=2*d*e/q**2; Z2=2*d*e*(1+e)/q**3
    E=np.exp(np.multiply.outer(w,n)); Em=1/E
    F=Z-d*w/s0-2*d*((E-Em)@an); F1=Z1-d/s0-2*d*((E+Em)@(an*n)); F2=Z2-2*d*((E-Em)@(an*n*n))
    return F,F1,F2,Z,Z1
x_th=brentq(lambda s: Zb(np.array([s+1j*np.pi]))[1].real[0],s0*0.98,s0*0.02,xtol=1e-14)
xc=Zb(np.array([x_th+1j*np.pi]))
print("critical point: |Z'|=",abs(xc[1][0])," rhobar(x)=",xc[0].real[0]," Z=",xc[3][0])
# boundary check
t=np.linspace(0.3,np.pi,7); print("rhobar on circle",np.abs(Zb(s0+1j*t)[0].real).max()," on axis",np.abs(Zb(1j*t)[0].real).max())
m0=0.8; Z0=1.1+0.7j; amp=0.5; mu=1.3; ell=1.7
def terms(w):
    F,F1,F2,Z,Z1=Zb(w); rb=F.real
    G1=np.abs(F1)**2
    H=mu**2*rb**2*np.exp(-rb**2/ell**2); H1=mu**2*np.exp(-rb**2/ell**2)*(2*rb-2*rb**3/ell**2)
    H2=mu**2*np.exp(-rb**2/ell**2)*(2-6*rb**2/ell**2-(2*rb/ell**2)*(2*rb-2*rb**3/ell**2))
    G=G1+H
    # gradient (d_s,d_th): rb_s=Re F1, rb_th=-Im F1
    gs=2*(F2*np.conj(F1)).real+H1*F1.real; gt=-2*(F2*np.conj(F1)).imag-H1*F1.imag
    lapG=4*np.abs(F2)**2+H2*G1
    lap_half_logG=0.5*(lapG/G-(gs**2+gt**2)/G**2)
    # U as function of x=Re Z,y=Im Z, even in x (add mirror image) so that it is smooth across the axis; plus a compact bump
    X,Y=Z.real,Z.imag
    def rad(X,Y,x0,y0):
        R2=1+(X-x0)**2+(Y-y0)**2; g=R2**-0.5
        return g,-(X-x0)*R2**-1.5,-(Y-y0)*R2**-1.5,(-2*R2**-1.5+3*((R2-1))*R2**-2.5)
    u1=rad(X,Y,Z0.real,Z0.imag); u2=rad(X,Y,-Z0.real,Z0.imag)
    bx=amp*np.exp(-((X-2)**2+(Y+1)**2)); bx2=amp*np.exp(-((X+2)**2+(Y+1)**2))
    Ux=-m0/2*(u1[1]+u2[1])+bx*(-2*(X-2))+bx2*(-2*(X+2)); Uy=-m0/2*(u1[2]+u2[2])+(bx+bx2)*(-2*(Y+1))
    lapU=-m0/2*(u1[3]+u2[3])+bx*(4*((X-2)**2+(Y+1)**2)-4)+bx2*(4*((X+2)**2+(Y+1)**2)-4)
    # to omega coordinates: dU/domega: grad_w: U_s=Re((Ux-iUy)Z1), U_th=-Im((Ux-iUy)Z1)
    c=(Ux-1j*Uy)*Z1; Us=c.real; Ut=-c.imag; lapUw=lapU*np.abs(Z1)**2
    dot=F1.real*Us-F1.imag*Ut; g2=Us**2+Ut**2
    lapsig=-lapUw+lap_half_logG
    bulk=2*np.pi*(-2*rb*lapsig-2*(-rb*lapUw+rb*g2-2*dot))
    return bulk,4*np.pi*rb*g2
def gl(a_,b_,k): x,w=np.polynomial.legendre.leggauss(k); return a_+(b_-a_)*(x+1)/2,w*(b_-a_)/2
def panels(L,nd,nu): return np.concatenate([[0],L*2.0**(-np.arange(nd,-1,-1.0))])
def integ(k):
    tot=np.zeros(2)
    se=-panels(-s0,34,0); te=panels(np.pi,34,0)
    se=np.unique(np.concatenate([se,np.linspace(s0,s0/2,7),np.linspace(s0/2,0,7)])); te=np.unique(np.concatenate([te,np.linspace(np.pi/2,np.pi,9),np.linspace(0,np.pi/2,9)]))
    for i in range(len(se)-1):
        s,ws=gl(se[i],se[i+1],k)
        T,WT=[],[]
        for j in range(len(te)-1):
            t_,w_=gl(te[j],te[j+1],k); T.append(t_);WT.append(w_)
        T=np.concatenate(T);WT=np.concatenate(WT)
        for sg in (1,-1):
            W=s[:,None]+1j*sg*T[None,:]; b,e=terms(W.ravel()); ww=(ws[:,None]*WT[None,:]).ravel()
            ok=np.abs(W.ravel())>1e-9
            tot+=np.array([np.sum(ww[ok]*b[ok]),np.sum(ww[ok]*e[ok])])
    return tot
for k in (8,12):
    tot=integ(k); P2=8*np.pi**2*xc[0].real[0]
    print("k",k,"bulk,2|dU|^2:",tot," 2P:",P2," 16 pi m:",16*np.pi*m0," sum:",tot.sum()+P2," rel.diff",(tot.sum()+P2)/(16*np.pi*m0)-1)
