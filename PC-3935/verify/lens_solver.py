"""Solver for Section 10: static triples (Lam = 1) with exactly TWO spherical horizons b, c on a lens space L(p,q) minus two balls.
Universal cover: S^3 minus 2p balls; horizons b,c,b,c,... on a circle; rotational symmetry (angle phi).  The Einstein metric h + U^2 dtau^2 + V^2 dphi^2 lives on a
right-angled hyperbolic 4p-gon with D_p symmetry and edges H_b, X, H_c, X, H_b, ...:  U = 0 on the H-edges (horizons), V = 0 on the X-edges (axis).
Poincare disc |w|<1,  h = e^{2f}|dw|^2,  f = log(2/(1-|w|^2)) + a.  An edge is the arc |w|^2+1 = 2 Re(w conj C) of the circle with centre C, |C|>1.
Unknowns: U = L_H*P, V = L_X*Q and a, where L_H, L_X are the products of 1+|w|^2-2Re(w conj C) over the H-, X-edges and P, Q, a are smooth and D_p-invariant
(expansion in Zernike-type polynomials of total degree <= deg), and the angle thx of the X-edges.  The parameter of the family is cb = |C| of the H_b-edges.
Equations, solved by Newton's method in the least-squares sense on Gauss points of a sector (derivatives in the flat metric |dw|^2):
 (1) V Lap U + <dU,dV> + e^{2f} U V = 0     (2) U Lap V + <dU,dV> + e^{2f} U V = 0     (3) U V Lap f = <dU,dV>
 (4) V (U_ww - 2 f_w U_w) + U (V_ww - 2 f_w V_w) = 0  (complex; trace-free part of Hess U/U + Hess V/V).
Together they are Ric = metric."""
import numpy as np, sys
from scipy.special import eval_jacobi
def zern(w,p,deg,rm):
    r=np.abs(w); th=np.angle(w); x=r/rm; t=2*x*x-1; out=[]
    F,Fw,Fww,Fl,idx=[],[],[],[],[]
    for k in range(0,deg+1,p):
        for n in range(0,(deg-k)//2+1):
            J=eval_jacobi(n,0,k,t); J1=.5*(n+k+1)*eval_jacobi(n-1,1,k+1,t) if n>0 else 0*t; J2=.25*(n+k+1)*(n+k+2)*eval_jacobi(n-2,2,k+2,t) if n>1 else 0*t
            # R(r)=x^k J(t), t=2x^2-1
            xk=x**k; R=xk*J; dJ=J1*4*x; ddJ=J2*16*x*x+4*J1
            R1=(k*x**(k-1)*J if k>0 else 0)+xk*dJ; R2=(k*(k-1)*x**(k-2)*J if k>1 else 0)+(2*k*x**(k-1)*dJ if k>0 else 0)+xk*ddJ
            R1=R1/rm; R2=R2/rm**2
            F.append(R*np.cos(k*th)); Fl.append((R2+R1/r-k*k*R/r**2)*np.cos(k*th))
            Fw.append(.25*(np.exp(1j*(k-1)*th)*(R1+k*R/r)+np.exp(-1j*(k+1)*th)*(R1-k*R/r)))
            Fww.append(.125*(np.exp(1j*(k-2)*th)*(R2+(2*k-1)*R1/r+k*(k-2)*R/r**2)+np.exp(-1j*(k+2)*th)*(R2+(-2*k-1)*R1/r+k*(k+2)*R/r**2))); idx.append((k,n))
    return np.array(F).T,np.array(Fw).T,np.array(Fww).T,np.array(Fl).T,idx
def prod(w,Cs):
    lam=[1+np.abs(w)**2-2*(w*np.conj(C)).real for C in Cs]; s=[(np.conj(w)-np.conj(C))/l for C,l in zip(Cs,lam)]
    L=np.prod(lam,axis=0); S=sum(s); m=np.min(lam,axis=0)
    return L,L*S,L*(S*S-sum(z*z for z in s)),4*L*(abs(S)**2-sum(abs(z)**2 for z in s)+sum(1/l for l in lam)),m
class Poly:
    def __init__(s,p,cb,thx):
        s.p,s.cb,s.thx=p,cb,thx; s.cx=1/(cb*np.cos(thx)); s.cc=1/(s.cx*np.cos(np.pi/p-thx)); e=lambda t:np.exp(1j*t)
        s.Hb=[cb*e(2*np.pi*k/p) for k in range(p)]; s.Hc=[s.cc*e(np.pi/p+2*np.pi*k/p) for k in range(p)]; s.X=[s.cx*e(sg*thx+2*np.pi*k/p) for k in range(p) for sg in(1,-1)]; s.H=s.Hb+s.Hc
        red=lambda c,t:c*np.cos(t)-np.sqrt(np.maximum((c*np.cos(t))**2-1,0)); s.red=red
        # corners: intersection of H_b (centre angle 0) and X (centre angle thx): solve red equality by bisection
        def cross(c1,t1,c2,t2,lo,hi):
            g=lambda t: red(c1,t-t1)-red(c2,t-t2) if (c1*np.cos(t-t1)>1 and c2*np.cos(t-t2)>1) else np.nan
            # analytic: points on both circles: |w|^2+1=2Re(w conj C1)=2Re(w conj C2) -> Re(w conj(C1-C2))=0
            C1=c1*e(t1); C2=c2*e(t2); d=1j*(C1-C2)/abs(C1-C2); A=(d*np.conj(C1)).real; r=abs(A)-np.sqrt(A*A-1); wv=np.sign(A)*r*d; return wv
        s.v1=cross(cb,0,s.cx,thx,0,0); s.v2=cross(s.cc,np.pi/p,s.cx,thx,0,0); s.t1,s.t2=np.angle(s.v1),np.angle(s.v2); s.rm=max(abs(s.v1),abs(s.v2))
    def bd(s,t): return np.where(t<s.t1,s.red(s.cb,t),np.where(t<s.t2,s.red(s.cx,t-s.thx),s.red(s.cc,t-np.pi/s.p)))
    def nodes(s,n):
        x,_=np.polynomial.legendre.leggauss(n); ts=np.concatenate([a+(b-a)*(np.polynomial.legendre.leggauss(m)[0]+1)/2 for a,b,m in((0,s.t1,max(4,n//2)),(s.t1,s.t2,max(6,2*n//3)),(s.t2,np.pi/s.p,max(4,n//2)))])
        return (((x+1)/2)[:,None]*s.bd(ts)[None,:]*np.exp(1j*ts)[None,:]).ravel()
def resid(p,cb,X,deg,n,jac=True):
    P=Poly(p,cb,X[-1]); w=P.nodes(n); F,Fw,Fww,Fl,idx=zern(w,p,deg,P.rm); m=len(idx); cU,cV,ca=X[:m],X[m:2*m],X[2*m:3*m]
    LH,LHw,LHww,LHl,mh=prod(w,P.H); LX,LXw,LXww,LXl,mx=prod(w,P.X); g4=lambda a,b:4*(a*np.conj(b)).real; c=lambda v:v[:,None]
    TU=c(LH)*F; TUw=c(LHw)*F+c(LH)*Fw; TUww=c(LHww)*F+2*c(LHw)*Fw+c(LH)*Fww; TUl=c(LHl)*F+2*g4(c(LHw),Fw)+c(LH)*Fl
    TV=c(LX)*F; TVw=c(LXw)*F+c(LX)*Fw; TVww=c(LXww)*F+2*c(LXw)*Fw+c(LX)*Fww; TVl=c(LXl)*F+2*g4(c(LXw),Fw)+c(LX)*Fl
    U,Uw,Uww,Ul=TU@cU,TUw@cU,TUww@cU,TUl@cU; V,Vw,Vww,Vl=TV@cV,TVw@cV,TVww@cV,TVl@cV
    q=1-np.abs(w)**2; fw=np.conj(w)/q+Fw@ca; fl=4/q**2+Fl@ca; ex=4/q**2*np.exp(2*(F@ca)); G=g4(Uw,Vw); wt=mh*mx/(LH*LX)
    R4=V*(Uww-2*fw*Uw)+U*(Vww-2*fw*Vw); F0=zern(np.array([1e-9+0j]),p,deg,P.rm)[0][0]
    R=np.concatenate([wt*(V*Ul+G+ex*U*V),wt*(U*Vl+G+ex*U*V),wt*(U*V*fl-G),wt*R4.real,wt*R4.imag,[F0@cU-1,F0@cV-1]])
    if not jac: return R
    dGU=g4(TUw,c(Vw)); dGV=g4(TVw,c(Uw)); Wt=c(wt); Z=0*TU
    J4U=c(V)*(TUww-2*c(fw)*TUw)+TU*c(Vww-2*fw*Vw); J4V=c(U)*(TVww-2*c(fw)*TVw)+TV*c(Uww-2*fw*Uw); J4a=-2*Fw*c(V*Uw+U*Vw)
    J=np.vstack([Wt*np.hstack([c(V)*TUl+dGU+c(ex*V)*TU,c(Ul)*TV+dGV+c(ex*U)*TV,2*c(ex*U*V)*F]),Wt*np.hstack([c(Vl)*TU+dGU+c(ex*V)*TU,c(U)*TVl+dGV+c(ex*U)*TV,2*c(ex*U*V)*F]),
      Wt*np.hstack([c(V*fl)*TU-dGU,c(U*fl)*TV-dGV,c(U*V)*Fl]),Wt*np.hstack([J4U.real,J4V.real,J4a.real]),Wt*np.hstack([J4U.imag,J4V.imag,J4a.imag]),np.hstack([F0,0*F0,0*F0])[None],np.hstack([0*F0,F0,0*F0])[None]])
    return R,J
def newton(p,cb,X,deg,n=None,itm=25,tol=1e-11):
    n=n or deg//2+6
    for it in range(itm):
        R,J=resid(p,cb,X,deg,n); e=1e-6; Xp=X.copy(); Xp[-1]+=e; Xm=X.copy(); Xm[-1]-=e
        col=(resid(p,cb,Xp,deg,n,False)-resid(p,cb,Xm,deg,n,False))/(2*e); J=np.hstack([J,col[:,None]]); sc=np.linalg.norm(J,axis=0); d=np.linalg.lstsq(J/sc,-R,rcond=1e-14)[0]/sc
        s=1.0; r0=np.linalg.norm(R)
        while s>1e-3:
            try:
                r1=np.linalg.norm(resid(p,cb,X+s*d,deg,n,False))
                if np.isfinite(r1) and r1<r0*(1-.1*s)+1e-12: break
            except Exception: pass
            s/=2
        X=X+s*d; 
        if np.max(np.abs(s*d))<tol or (s<=1e-3): break
    return X,np.max(np.abs(resid(p,cb,X,deg,n,False))),it+1
def lift(X,p,d0,d1):
    i0=[(k,n) for k in range(0,d0+1,p) for n in range(0,(d0-k)//2+1)]; i1=[(k,n) for k in range(0,d1+1,p) for n in range(0,(d1-k)//2+1)]; pos={z:i for i,z in enumerate(i1)}; m0,m1=len(i0),len(i1); Y=np.zeros(3*m1+1)
    for q in range(3):
        for i,z in enumerate(i0): 
            if z in pos: Y[q*m1+pos[z]]=X[q*m0+i]
    Y[-1]=X[-1]; return Y
def geom(p,cb,X,deg,nq=60):
    """kappas, areas, Smarr check, u at the centre and max of u on a grid;  all for Lam=1, one copy of each horizon"""
    P=Poly(p,cb,X[-1]); m=(len(X)-1)//3; cU,cV,ca=X[:m],X[m:2*m],X[2*m:3*m]; xg,wg=np.polynomial.legendre.leggauss(nq)
    def edge(C,ta,tb,skip,other):   # returns |d_n(product)|-type data on an edge: gradient of the vanishing function and value of the other, line element
        t=ta+(tb-ta)*(xg+1)/2; c=abs(C); phi=np.angle(C); r=P.red(c,t-phi); w=r*np.exp(1j*t); F=zern(w,p,deg,P.rm)[0]; ef=2/(1-abs(w)**2)*np.exp(F@ca)
        rho=np.sqrt(c*c-1); Lo=np.prod([1+abs(w)**2-2*(w*np.conj(D)).real for D in skip],axis=0); O=np.prod([1+abs(w)**2-2*(w*np.conj(D)).real for D in other],axis=0)
        ang=np.angle((w-C)); dl=np.abs(np.gradient(ang,t,edge_order=2)) ; # |dw|=rho*|d ang|; do it analytically:
        dr=-c*np.sin(t-phi)+c*c*np.sin(t-phi)*np.cos(t-phi)/np.sqrt((c*np.cos(t-phi))**2-1); dw=np.sqrt(dr**2+r**2)
        return w,F,ef,2*rho*Lo,O,dw*(tb-ta)/2*wg
    hb=edge(P.Hb[0],0,P.t1,[D for D in P.H if D is not P.Hb[0]],P.X); hc=edge(P.Hc[0],P.t2,np.pi/p,[D for D in P.H if D is not P.Hc[0]],P.X); xx=edge(P.X[0],P.t1,P.t2,[D for D in P.X if D is not P.X[0]],P.H)
    kb=hb[3]*(hb[1]@cU)/hb[2]; kc=hc[3]*(hc[1]@cU)/hc[2]; kx=xx[3]*(xx[1]@cV)/xx[2]; K=kx.mean()
    Ab=2*2*np.pi*np.sum(hb[4]*(hb[1]@cV)/K*hb[2]*hb[5]); Ac=2*2*np.pi*np.sum(hc[4]*(hc[1]@cV)/K*hc[2]*hc[5])
    # volume integral of U over M (= 2 sectors of angle pi/p)
    tot=0
    for a,b in((0,P.t1),(P.t1,P.t2),(P.t2,np.pi/p)):
        t=a+(b-a)*(xg+1)/2; R=P.bd(t); w=((xg+1)/2)[:,None]*R*np.exp(1j*t); W=(wg/2)[:,None]*R*np.abs(w)*(wg*(b-a)/2)
        F=zern(w.ravel(),p,deg,P.rm)[0]; U=prod(w.ravel(),P.H)[0]*(F@cU); V=prod(w.ravel(),P.X)[0]*(F@cV); ef=2/(1-abs(w.ravel())**2)*np.exp(F@ca); tot+=np.sum(U*V/K*ef**2*W.ravel())*2*np.pi*2; Um=max(locals().get('Um',0),U.max())
    U0=(prod(np.array([1e-12+0j]),P.H)[0]*(zern(np.array([1e-9+0j]),p,deg,P.rm)[0]@cU))[0]
    return dict(kb=kb.mean(),kc=kc.mean(),var=max(np.ptp(kb)/kb.mean(),np.ptp(kc)/kc.mean(),np.ptp(kx)/K),Ab=Ab,Ac=Ac,smarr=tot/(kb.mean()*Ab+kc.mean()*Ac)-1,U0=U0,Umax=max(Um,U0))
def start(p,deg):
    c=1/np.sqrt(np.cos(np.pi/2/p)); m=len([(k,n) for k in range(0,deg+1,p) for n in range(0,(deg-k)//2+1)]); X=np.zeros(3*m+1); X[0]=1; X[m]=1; X[-1]=np.pi/2/p; return c,X
def nbas(p,deg): return [(k,n) for k in range(0,deg+1,p) for n in range(0,(deg-k)//2+1)]
def solve_family(p,cbs,deg,verbose=False):
    """solutions for the decreasing list cbs (the first may be None = symmetric solution kappa_b = kappa_c)"""
    d=10 if p==2 else 12; c0,X=start(p,d); X,_,_=newton(p,c0,X,d); X=lift(X,p,d,16); d=16; X,_,_=newton(p,c0,X,d); cur=c0; out=[]
    for cb in cbs:
        cb=cb or c0; ns=int(np.ceil(np.log((cur-1)/(cb-1))/.35-1e-9)) if cb<cur else 0
        for t in range(1,ns+1): X,_,_=newton(p,1+(cur-1)*((cb-1)/(cur-1))**(t/ns),X,d)
        cur=cb; Y,dd=X,d
        while dd<deg:
            Y=lift(Y,p,dd,min(deg,dd+6)); dd=min(deg,dd+6); Y,r,it=newton(p,cb,Y,dd)
        out.append((cb,Y,r))
    return out
def summary(p,cb,X,deg,nq=70):
    g=geom(p,cb,X,deg,nq); kb,kc=g['kb'],g['kc']; k1,k2=max(kb,kc),min(kb,kc); S=kb*g['Ab']+kc*g['Ac']; ab,ac=g['Ab']/4/np.pi,g['Ac']/4/np.pi
    return dict(p=p,cb=cb,deg=deg,ratio=kc/kb,vb=kb/g['Umax'],vc=kc/g['Umax'],ab=ab,ac=ac,S_over_Sstar=S/(8*np.pi*(k1+k2-np.sqrt(k1*k1-k1*k2+k2*k2))),cor12=ab+np.sqrt(ab*ac)+ac,smarr=g['smarr'],var=g['var'],max_at_centre=bool(g['Umax']<=g['U0']*(1+1e-12)))
if __name__=='__main__':
    import json
    p=int(sys.argv[1]); deg=int(sys.argv[2]); cbs=[None if z=='s' else float(z) for z in sys.argv[3].split(',')]; rows=[]
    for cb,X,r in solve_family(p,cbs,deg):
        q=summary(p,cb,X,deg); q['resid']=r; q['X']=[float(z) for z in X]; rows.append(q)
        print(f"p={p} cb={cb:.5f} deg={deg} resid={r:.0e} var={q['var']:.0e} Smarr={q['smarr']:+.0e} | kc/kb={q['ratio']:.7f} kb/umax={q['vb']:.7f} kc/umax={q['vc']:.7f} | ab={q['ab']:.7f} ac={q['ac']:.7f} S/S*={q['S_over_Sstar']:.6f}",flush=True)
    if len(sys.argv)>4: json.dump(rows,open(sys.argv[4],'w'),default=float)
