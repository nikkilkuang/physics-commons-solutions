# plane integrator for the fields vhat[e] of (2.10) (own code)
import numpy as np, numba as nb
@nb.njit(cache=True)
def field(X,Y,g,h,s,pert):
    # g=(G2,G1,G0), h=(H2,H1,H0), s=(s0,s1,s2): P=G0 Z^2+G1 Z Y+G2 Y^2, Q=X(H0Z^2+H1ZY+H2Y^2)+s2Z^2+s1ZY+s0Y^2
    Z=X*(X-1.0)
    P=g[2]*Z*Z+g[1]*Z*Y+g[0]*Y*Y
    Q=X*(h[2]*Z*Z+h[1]*Z*Y+h[0]*Y*Y)+s[2]*Z*Z+s[1]*Z*Y+s[0]*Y*Y
    return P,Q
@nb.njit(cache=True)
def unit(X,Y,g,h,s,pert,sg):
    P,Q=field(X,Y,g,h,s,pert)
    n=np.sqrt(P*P+Q*Q)
    if n==0.0: return 0.0,0.0
    return sg*P/n,sg*Q/n
@nb.njit(cache=True)
def integrate(X,Y,g,h,s,pert,sg,Nbig,smax,tol,rec,out):
    # RK45 (Dormand-Prince) with respect to arclength; returns code,X,Y,n
    ds=1e-6; S=0.0; n=0
    m=0
    k1x,k1y=unit(X,Y,g,h,s,pert,sg)
    step=0
    while S<smax and step<30000:
        step+=1
        x2=X+ds*k1x/5; y2=Y+ds*k1y/5
        k2x,k2y=unit(x2,y2,g,h,s,pert,sg)
        x3=X+ds*(3*k1x+9*k2x)/40; y3=Y+ds*(3*k1y+9*k2y)/40
        k3x,k3y=unit(x3,y3,g,h,s,pert,sg)
        x4=X+ds*(44/45*k1x-56/15*k2x+32/9*k3x); y4=Y+ds*(44/45*k1y-56/15*k2y+32/9*k3y)
        k4x,k4y=unit(x4,y4,g,h,s,pert,sg)
        x5=X+ds*(19372/6561*k1x-25360/2187*k2x+64448/6561*k3x-212/729*k4x)
        y5=Y+ds*(19372/6561*k1y-25360/2187*k2y+64448/6561*k3y-212/729*k4y)
        k5x,k5y=unit(x5,y5,g,h,s,pert,sg)
        x6=X+ds*(9017/3168*k1x-355/33*k2x+46732/5247*k3x+49/176*k4x-5103/18656*k5x)
        y6=Y+ds*(9017/3168*k1y-355/33*k2y+46732/5247*k3y+49/176*k4y-5103/18656*k5y)
        k6x,k6y=unit(x6,y6,g,h,s,pert,sg)
        xn=X+ds*(35/384*k1x+500/1113*k3x+125/192*k4x-2187/6784*k5x+11/84*k6x)
        yn=Y+ds*(35/384*k1y+500/1113*k3y+125/192*k4y-2187/6784*k5y+11/84*k6y)
        k7x,k7y=unit(xn,yn,g,h,s,pert,sg)
        ex=ds*(71/57600*k1x-71/16695*k3x+71/1920*k4x-17253/339200*k5x+22/525*k6x-k7x/40)
        ey=ds*(71/57600*k1y-71/16695*k3y+71/1920*k4y-17253/339200*k5y+22/525*k6y-k7y/40)
        dp=np.sqrt(xn*xn+yn*yn); dq=np.sqrt((xn-1)**2+yn*yn)
        sc=min(1.0,dp,dq)
        err=np.sqrt(ex*ex+ey*ey)/(tol*max(sc,1e-8))
        if err<=1.0:
            S+=ds; X=xn; Y=yn; k1x=k7x;k1y=k7y
            if rec and m<out.shape[0]:
                out[m,0]=X; out[m,1]=Y; m+=1
            if X**4+Y*Y>Nbig**4: return 1,X,Y,m
            P_,Q_=field(X,Y,g,h,s,pert)
            if np.sqrt(P_*P_+Q_*Q_)<1e-5*min(dp,dq,1.0)**2: return 4,X,Y,m
        fac=0.9*(1.0/max(err,1e-10))**0.2
        if fac>4: fac=4.0
        if fac<0.2: fac=0.2
        ds*=fac
        lim=0.25*max(0.02,min(dp,dq,2.0))
        if ds>lim: ds=lim
        if ds<1e-14: return 3,X,Y,m
    return 2,X,Y,m
def polys(c,l):
    G=np.zeros(3);H=np.zeros(3)
    for i in range(3):
        o=[k for k in range(3) if k!=i]; pr=np.array([1,-(c[o[0]]+c[o[1]]),c[o[0]]*c[o[1]]])
        G+=l[i]*pr; H+=2*c[i]*l[i]*pr
    return G,H
def Sof(c,l,e):
    G,H=polys(c,l)
    F=-2*l.sum()*np.poly(c)
    ep=np.polyfit(c,e,2)
    S=np.concatenate([[0],ep])-np.concatenate([G,[0]])-F/2
    assert abs(S[0])<1e-9
    return S[1:]
def pv(p,x): return np.polyval(p,x)
def directions(c,l,e):
    G,H=polys(c,l); S=Sof(c,l,e)
    n_p=np.concatenate([[0],S])+np.concatenate([G,[0]])
    n_q=np.concatenate([[0],S+H])-np.concatenate([G,[0]])
    return G,H,S,np.roots(n_p),np.roots(n_q)
def index_ok(c,l,e):
    # index -2 at both points <=> three real simple roots and residues of equal sign
    G,H,S,ro,si=directions(c,l,e)
    if np.max(np.abs(ro.imag))>1e-7 or np.max(np.abs(si.imag))>1e-7: return None
    ro=np.sort(ro.real); si=np.sort(si.real)
    # residues: sign alternation of G at the roots  +,-,+
    gp=pv(G,ro); gq=pv(G,si)
    if not (gp[0]>0 and gp[1]<0 and gp[2]>0 and gq[0]>0 and gq[1]<0 and gq[2]>0): return None
    return G,H,S,ro,si
def start(point,side,j,c,l,e,dat,delta=1e-4):
    G,H,S,ro,si=dat
    F=-2*l.sum()*np.poly(c); dF=np.polyder(F)
    ep=np.polyfit(c,e,2); dep=np.polyder(ep)
    if point=='p':
        r=ro[j-1]; dN=-0.5*pv(dF,r)+pv(dep,r)
        b=-pv(F,r)/(pv(G,r)+dN); X=delta if side=='R' else -delta
        cc=r+b*X; return X,cc*X*(X-1)
    else:
        r=si[j-1]; dN=0.5*pv(dF,r)+pv(dep,r)
        b=pv(F,r)/(pv(G,r)-dN); xp=delta if side=='R' else -delta
        X=1+xp; cc=r+b*xp; return X,cc*X*(X-1)
OUT=[('p','R',1),('p','R',3),('p','L',2),('q','L',2),('q','R',1),('q','R',3)]
INC=[('p','R',2),('p','L',1),('p','L',3),('q','L',1),('q','L',3),('q','R',2)]
