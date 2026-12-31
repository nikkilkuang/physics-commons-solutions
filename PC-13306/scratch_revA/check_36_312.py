"""Independent check (referee A).
 (I)  formula (3.6): d/dx of (3.5) by high-order finite differences versus right side of (3.6)
 (II) formula (3.12) incl. explicit e_i at FINITE delta: LHS = delta^(2al-1/2) { int v_i zeta_xx dx - c' int f_i zeta_xxx dx }
Everything by graded Gauss-Legendre panels. u_ext is an arbitrary smooth field (not of the special form), f_i arbitrary smooth functions
with graph gap >0 near c. kappa0=1."""
import numpy as np, sys
gl,gw=np.polynomial.legendre.leggauss(16)
def panels(edges):
    a=edges[:-1,None];b=edges[1:,None]
    x=(a+b)/2+(b-a)/2*gl[None,:]; w=(b-a)/2*gw[None,:]
    return x.ravel(),w.ravel()
def graded(L,smin=1e-15,q=0.35):
    n=int(np.ceil(np.log(smin/L)/np.log(q)))
    return np.concatenate(([0.0],L*q**np.arange(n,-1,-1)))
r=1.0
# ---- data -------------------------------------------------------------------------------------------------
def f1(x):   return -0.05+0.06*np.sin(1.3*x+0.2)-0.03*x**2
def f1p(x):  return 0.06*1.3*np.cos(1.3*x+0.2)-0.06*x
def f1pp(x): return -0.06*1.69*np.sin(1.3*x+0.2)-0.06
def mk2(gap):
    def f2(x):   return f1(x)+gap+0.11*x**2+0.05*gap*np.cos(2*x/np.sqrt(gap))
    def f2p(x):  return f1p(x)+0.22*x-0.05*gap*2/np.sqrt(gap)*np.sin(2*x/np.sqrt(gap))
    def f2pp(x): return f1pp(x)+0.22-0.05*4*np.cos(2*x/np.sqrt(gap))
    return f2,f2p,f2pp
U1=lambda x,y: 0.3+0.7*np.sin(x-0.4)*np.exp(0.5*y)+0.2*x*y
U1x=lambda x,y: 0.7*np.cos(x-0.4)*np.exp(0.5*y)+0.2*y
U1y=lambda x,y: 0.35*np.sin(x-0.4)*np.exp(0.5*y)+0.2*x
U2=lambda x,y: -0.2+0.4*np.cos(1.1*x+y)
U2x=lambda x,y: -0.44*np.sin(1.1*x+y)
U2y=lambda x,y: -0.4*np.sin(1.1*x+y)
sg=(-1.0,1.0)
def nodes(x):
    eR=graded(r-x); eL=graded(r+x)
    sR,wR=panels(eR); sL,wL=panels(eL)
    return np.concatenate((x+sR,x-sL)),np.concatenate((sR,-sL)),np.concatenate((wR,wL))   # x', x'-x exact, w
class Sys:
    def __init__(s,al,th,gap):
        s.al,s.th=al,th; f2,f2p,f2pp=mk2(gap); s.f=(f1,f2);s.fp=(f1p,f2p);s.fpp=(f1pp,f2pp)
    def K(s,X,Y): return (X*X+Y*Y)**(-s.al)
    def KY(s,X,Y): return -2*s.al*Y*(X*X+Y*Y)**(-s.al-1)
    def dik(s,i,k,x,xp,ds):
        # accurate for i==k small ds: use f_i(x)-f_i(x') ~ via midpoint formula when |ds| small
        d=s.f[i](x)-s.f[k](xp)
        if i==k:
            sm=np.abs(ds)<1e-5; d=np.where(sm,-s.fp[i](x+ds/2)*ds,d)
        return d
    def v(s,i,x):
        xp,ds,w=nodes(x); t=0
        for k in (0,1):
            D=s.dik(i,k,x,xp,ds); t+=sg[k]*s.th[k]*np.sum(w*s.K(ds,D)*(s.fp[k](xp)-s.fp[i](x)))
        y=s.f[i](x); return t+U2(x,y)-s.fp[i](x)*U1(x,y)
    def dv(s,i,x):
        xp,ds,w=nodes(x); t=0
        for k in (0,1):
            D=s.dik(i,k,x,xp,ds); dp=s.fp[k](xp)-s.fp[i](x)
            t+=sg[k]*s.th[k]*(np.sum(w*s.K(ds,D)*(s.fpp[k](xp)-s.fpp[i](x)))-np.sum(w*s.KY(ds,D)*dp**2)+s.B(i,k,x))
        y=s.f[i](x); return t-s.fpp[i](x)*U1(x,y)+s.S(i,x)
    def B(s,i,k,x):
        g=lambda xp: s.K(x-xp,s.f[i](x)-s.f[k](xp))*(s.fp[k](xp)-s.fp[i](x)); return -(g(r)-g(-r))
    def S(s,i,x):
        y=s.f[i](x);p=s.fp[i](x); return U2x(x,y)+p*(U2y(x,y)-U1x(x,y))-p*p*U1y(x,y)
    def u1(s,x,y,k0):   # velocity u_1 at (x,f_{k0}(x))
        xp,ds,w=nodes(x); t=0
        for k in (0,1): t+=sg[k]*s.th[k]*np.sum(w*s.K(ds,s.dik(k0,k,x,xp,ds)))
        return t+U1(x,y)
if __name__=="__main__":
    print("(I) formula (3.6)"); 
    for al in (0.02,0.1,1/6):
        S=Sys(al,(1.3,0.6),0.05); h=2e-3
        for i in (0,1):
            for x in (0.07,-0.21,0.4):
                fd=(-S.v(i,x+2*h)+8*S.v(i,x+h)-8*S.v(i,x-h)+S.v(i,x-2*h))/(12*h)
                fd2=(-S.v(i,x+4*h)+8*S.v(i,x+2*h)-8*S.v(i,x-2*h)+S.v(i,x-4*h))/(24*h); fd=(16*fd-fd2)/15
                e=S.dv(i,x); print(f"  al={al:.3f} i={i+1} x={x:+.2f}  FD={fd:+.10f}  (3.6)={e:+.10f}  diff={fd-e:+.1e}")
    print("(II) formula (3.12) with explicit e_i at finite delta")
    R0=1.0
    c4=lambda X:(1-X**2)**6*(1+0.5*X)      # C^5 compactly supported psi on (-1,1)
    P=np.polynomial.Polynomial; psi=(P([1,0,-1])**6)*P([1,0.5]); p1,p2,p3=psi.deriv(1),psi.deriv(2),psi.deriv(3)
    Xn,Xw=np.polynomial.legendre.leggauss(80)
    for al in (0.02,0.1,1/6):
        for dl in (0.05,0.01):
            S=Sys(al,(1.3,0.6),dl); c=0.013; f=S.f
            cp=S.u1(c,f[0](c),0)
            for i in (0,1):
                V=np.array([S.v(i,c+dl*X) for X in Xn])
                lhs=dl**(2*al-.5)*(np.sum(Xw*V*p2(Xn))/dl-cp*np.sum(Xw*f[i](c+dl*Xn)*p3(Xn))/dl**2)
                # right side
                F=lambda i,X:(f[i](c+dl*X)-f[0](c))/dl; Fp=lambda i,X:S.fp[i](c+dl*X); W=lambda i,X:np.sqrt(dl)*S.fpp[i](c+dl*X)
                tot=0; e2ref=sum(sg[k]*S.th[k]*S.B(i,k,c) for k in (0,1))+S.S(i,c)
                xpc,dsc,wc=nodes(c); lam0=sum(sg[k]*S.th[k]*np.sum(wc*S.K(dsc,S.dik(0,k,c,xpc,dsc))) for k in (0,1))*dl**(2*al-1)
                T1=T2=T3=E1=E2=0
                for X,w in zip(Xn,Xw):
                    x=c+dl*X; xp,ds,wq=nodes(x); Xp=(xp-c)/dl; dX=ds/dl; wX=wq/dl
                    a1=a2=a3=0
                    for k in (0,1):
                        D=S.dik(i,k,x,xp,ds)/dl
                        a1+=sg[k]*S.th[k]*np.sum(wX*S.K(dX,D)*W(k,Xp)); a2+=sg[k]*S.th[k]*np.sum(wX*S.K(dX,D))
                        a3+=sg[k]*S.th[k]*dl**-.5*np.sum(wX*S.KY(dX,D)*(Fp(k,Xp)-Fp(i,X))**2)
                    L=a2-lam0
                    T1+=w*p1(X)*a1; T2+=w*p1(X)*L*W(i,X); T3+=w*p1(X)*a3
                    E1+=w*p1(X)*W(i,X)*dl**(2*al-1)*(U1(x,f[i](x))-U1(c,f[0](c)))
                    E2+=-dl**(2*al-.5)*w*p1(X)*(sum(sg[k]*S.th[k]*S.B(i,k,x) for k in (0,1))+S.S(i,x)-e2ref)
                rhs=-(T1-T2-T3)+E1+E2
                print(f"  al={al:.3f} delta={dl:.3f} i={i+1} LHS={lhs:+.9f} RHS={rhs:+.9f} diff={lhs-rhs:+.1e}   [T1={T1:+.4f} T2={T2:+.4f} T3={T3:+.2e} e_i={E1+E2:+.3e}, e_i/delta^(2al)={(E1+E2)/dl**(2*al):+.3e}]")
