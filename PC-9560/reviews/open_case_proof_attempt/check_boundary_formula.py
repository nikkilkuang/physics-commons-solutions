# Check: for a Jang solution f near a surface T={x3=0} (Gaussian coordinates, nu=d_3)
#   Hbar - q(nubar) = H cosh z - P sinh z - <dz - om, dtau>/L ,  sinh z = f_nu/L, L = sqrt(1+|dtau|^2), om = K(nu,.)|_T, P = tr_T K.
# Jang's equation tr_gbar(h-K)=0 is imposed at the test point only (by the choice of K_33).
import numpy as np
rng=np.random.default_rng(1)
def run():
    A=rng.normal(size=(2,2,3))*0.3; A=(A+A.transpose(1,0,2))/2
    M=rng.normal(size=(2,2))*0.3; G0=np.eye(2)+(M+M.T)/2
    a=rng.normal(size=3); B=rng.normal(size=(3,3)); B=(B+B.T)/2
    def g(x):
        m=np.eye(3); m[:2,:2]=G0+A@x; return m
    f=lambda x: a@x+0.5*x@B@x
    df=lambda x: a+B@x
    e=1e-5; I=np.eye(3)
    D=lambda F,x: np.array([(F(x+e*I[k])-F(x-e*I[k]))/(2*e) for k in range(3)])
    x0=np.zeros(3); gi=np.linalg.inv(g(x0)); dg=D(g,x0) # dg[k,i,j]
    Gam=0.5*np.einsum('kl,ijl->kij',gi,(np.einsum('ijl->ijl',dg)+np.einsum('jil->ijl',dg)-np.einsum('lij->ijl',dg)))
    p=df(x0); W=np.sqrt(1+p@gi@p); h=(B-np.einsum('kij,k->ij',Gam,p))/W; w=gi@p/W
    gbi=lambda x: np.linalg.inv(g(x)+np.outer(df(x),df(x)))
    K=rng.normal(size=(3,3)); K=(K+K.T)/2; gb=gbi(x0); K[2,2]+=np.sum(gb*(h-K))/gb[2,2]
    q=(h-K)@w
    nub=lambda x: gbi(x)[:,2]/np.sqrt(gbi(x)[2,2])
    vol=lambda x: np.sqrt(np.linalg.det(g(x)+np.outer(df(x),df(x))))
    Hbar=np.trace(D(lambda x: vol(x)*nub(x),x0))/vol(x0)
    lhs=Hbar-q@nub(x0)
    gam=lambda x: np.linalg.inv(g(x)[:2,:2])
    L=lambda x: np.sqrt(1+df(x)[:2]@gam(x)@df(x)[:2])
    z=lambda x: np.arcsinh(df(x)[2]/L(x))
    H=0.5*np.sum(gam(x0)*dg[2][:2,:2]); P=np.sum(gam(x0)*K[:2,:2]); dz=D(z,x0)[:2]; om=K[2,:2]; t=p[:2]
    rhs=H*np.cosh(z(x0))-P*np.sinh(z(x0))-(dz-om)@gam(x0)@t/L(x0)
    return lhs,rhs
for _ in range(6): print("%.8f  %.8f"%run())
# --- regression for the coefficients (the first version had the sign of om wrong: -<dz+om,.>; this fit gave the right one)
import re,inspect
src=inspect.getsource(run).replace("return lhs,rhs","return lhs,[H*np.cosh(z(x0)),P*np.sinh(z(x0)),dz@gam(x0)@t/L(x0),om@gam(x0)@t/L(x0)]").replace("def run","def run2")
exec(src)
Rw=[run2() for _ in range(40)]; Ls=np.array([r[0] for r in Rw]); M_=np.array([r[1] for r in Rw])
c,res,rk,sv=np.linalg.lstsq(M_,Ls,rcond=None); print("coefficients of [H cosh z, P sinh z, <dz,dtau>/L, <om,dtau>/L]:",c,"residual",res)
