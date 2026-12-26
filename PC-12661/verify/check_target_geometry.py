"""Target geometry used in Section 8: H = R^4 with metric du^2+e^{4u}(dv+chi dpsi-psi dchi)^2+e^{2u}(dchi^2+dpsi^2).
part 1: P=cosh^2 d = (cosh x+A)^2+B, x=u-u0, A=e^{u+u0}|Dz|^2/2, B=e^{2u+2u0}Dv^2 satisfies the eikonal equation |grad P|^2=4P(P-1) (symbolic).
part 2: e:=x-<grad u(q0),exp^{-1}_{q0} q> satisfies 0<=e<=min(h,2log^+ h+1) and e<=2h^2, h^2=e^{2u}|Dz|^2+e^{4u}Dv^2 (random samples, 50 digits spot check).
part 3: convexity inequality |q'|^2-|q0'|^2-2<q0',nabla_t xi> >= 0 for random 1-jets, xi=exp^{-1}_{q0}q.          usage: check_target_geometry.py 1|2|3"""
import sys, numpy as np, sympy as sp
part=sys.argv[1]
u,v,c,p,u0,v0,c0,p0=sp.symbols('u v c p u0 v0 c0 p0',real=True)
Dv=v-v0+c0*p-p0*c; A=sp.exp(u+u0)*((c-c0)**2+(p-p0)**2)/2; B=sp.exp(2*u+2*u0)*Dv**2; Pf=(sp.cosh(u-u0)+A)**2+B
if part=='1':
    # dual frame: E0=d_u, E1=e^{-2u}d_v, E2=e^{-u}(d_c+p d_v), E3=e^{-u}(d_p-c d_v)
    d=lambda s:sp.diff(Pf,s)
    g=d(u)**2+sp.exp(-4*u)*d(v)**2+sp.exp(-2*u)*((d(c)+p*d(v))**2+(d(p)-c*d(v))**2)
    print('eikonal equation:',sp.simplify(sp.expand((g-4*Pf*(Pf-1)).rewrite(sp.exp)))==0)
    # sectional curvatures of the metric at a point (homogeneous space, so one point is enough): must lie in [-4,-1]
    X=[u,v,c,p]; th=sp.Matrix([0,1,-p,c]); gm=sp.diag(1,0,sp.exp(2*u),sp.exp(2*u))+sp.exp(4*u)*th*th.T; gi=sp.simplify(gm.inv())
    Ga=[[[sum(gi[a,e]*(sp.diff(gm[e,b],X[k])+sp.diff(gm[e,k],X[b])-sp.diff(gm[b,k],X[e])) for e in range(4))/2 for k in range(4)] for b in range(4)] for a in range(4)]
    pt={u:0,v:0,c:0,p:0}; G0=[[[float(Ga[a][b][k].subs(pt)) for k in range(4)] for b in range(4)] for a in range(4)]
    dG=[[[[float(sp.diff(Ga[a][b][k],X[l]).subs(pt)) for l in range(4)] for k in range(4)] for b in range(4)] for a in range(4)]
    G0,dG=np.array(G0),np.array(dG)                                                # Riem^a_{b k l}=d_k G^a_{b l}-d_l G^a_{b k}+GG-GG ; metric = identity at pt
    Rm=np.einsum('ablk->abkl',dG)-dG+np.einsum('aek,ebl->abkl',G0,G0)-np.einsum('ael,ebk->abkl',G0,G0)
    rng=np.random.default_rng(0); S=[]
    for _ in range(20000):
        Q,_r=np.linalg.qr(rng.normal(size=(4,2))); S.append(np.einsum('abkl,a,b,k,l',Rm,Q[:,0],Q[:,1],Q[:,0],Q[:,1]))
    print('sectional curvatures in [%.4f,%.4f]'%(min(S),max(S)))
if part=='2':
    rng=np.random.default_rng(1); n=4000000
    x=rng.normal(size=n)*10**rng.uniform(-2,1.3,n); h=10**rng.uniform(-3,6,n); t=rng.uniform(0,1,n)
    al=h**2*t; be=h**2*(1-t)                                                       # e^{2u}|Dz|^2, e^{4u}Dv^2
    def efun(x,al,be,m=np):
        s=2/(1+m.exp(2*x)); th=m.tanh(x); w=al*s+(al**2/4+be)*s**2                 # P=cosh^2 x (1+w)
        lc=m.log(m.cosh(x)) if m is not np else np.logaddexp(x,-x)-np.log(2)
        sh=m.sqrt(th**2+w)                                                         # sqrt(P-1)/cosh x
        d=lc+m.log(m.sqrt(1+w)+sh)                                                 # arccosh sqrt(P)
        Q=(th-s**2*(al/2+al**2/4+be))/(m.sqrt(1+w)*sh)
        return x-d*Q, d
    e,d=efun(x,al,be); L=np.maximum(np.log(h),0)
    tol=1e-7*(1+np.abs(x))
    print('min e =',e.min(),' max(e-min(h,2log+h+1)) =',(e-np.minimum(h,2*L+1)-tol).max())
    k=h>3e-2; print('sup e/h^2 (h>0.03) =',(e/h**2)[k].max(),' sup of (|xi| - |x| - h) =',(d-np.abs(x)-h-tol).max())
    import mpmath as mp; mp.mp.dps=60; best=0
    for _ in range(4000):
        X=mp.mpf(rng.normal()*10**rng.uniform(-2,1.3)); H=mp.mpf(10**rng.uniform(-9,0)); T=mp.mpf(rng.uniform()); ee,_d=efun(X,H**2*T,H**2*(1-T),mp)
        assert ee>=-mp.mpf(10)**-45; best=max(best,ee/H**2)
    print('60-digit check: e>=0 and sup e/h^2 =',mp.nstr(best,8))
if part=='3':
    q=[u,v,c,p]; q0=[u0,v0,c0,p0]; F=sp.acosh(sp.sqrt(Pf))**2/2
    X0=sp.symbols('X0:4'); X1=sp.symbols('Y0:4')
    G=lambda q_,X: X[0]**2+sp.exp(4*q_[0])*(X[1]+q_[2]*X[3]-q_[3]*X[2])**2+sp.exp(2*q_[0])*(X[2]**2+X[3]**2)
    gm=sp.Matrix(4,4,lambda i,j: sp.diff(G(q0,X0),X0[i],X0[j])/2); gi=sp.simplify(gm.inv())
    Gam=[sum(gi[a,e]*sum((sp.diff(gm[e,b],q0[cc])-sp.diff(gm[b,cc],q0[e])/2)*X0[b]*X0[cc] for b in range(4) for cc in range(4)) for e in range(4)) for a in range(4)]
    dt=sum(-Gam[a]*sp.diff(F,q0[a]) for a in range(4))+sum(X0[a]*X0[b]*sp.diff(F,q0[a],q0[b]) for a in range(4) for b in range(4))+sum(X0[a]*X1[b]*sp.diff(F,q0[a],q[b]) for a in range(4) for b in range(4))
    expr=G(q,X1)-G(q0,X0)+2*dt
    fn=sp.lambdify(q+q0+list(X0)+list(X1),[expr,G(q,X1)+G(q0,X0)],'numpy',cse=True)
    rng=np.random.default_rng(3); n=300000
    vals=[rng.normal(size=n)*s for s in (1,1,.7,.7)]+[rng.normal(size=n)*s for s in (1,1,.7,.7)]
    fr=rng.normal(size=(8,n)); U0,C0,P0=vals[4],vals[6],vals[7]; U,C1,P1=vals[0],vals[2],vals[3]
    def coord(U,C,P,w): X2,X3=np.exp(-U)*w[2],np.exp(-U)*w[3]; return [w[0],np.exp(-2*U)*w[1]-C*X3+P*X2,X2,X3]
    e,nn=fn(*vals,*coord(U0,C0,P0,fr[:4]),*coord(U,C1,P1,fr[4:])); r=e/nn; r=r[np.isfinite(r)]
    print('convexity inequality: samples',r.size,' min of LHS/(|q\'|^2+|q0\'|^2) =',r.min())
