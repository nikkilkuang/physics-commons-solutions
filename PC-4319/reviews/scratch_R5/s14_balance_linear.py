"""R5 script 14: one hole displaced by R from the centre of de Sitter (sigma=0): first order in R solve  L u - lambda Theta = -E_1, <u,Theta>=0 in the l=1 even sector.
Prediction of Prop. 8.2's computation: c_* lambda = -16 pi gamma/A, gamma=-R  =>  c_* lambda_1/(16 pi) -> 1."""
import numpy as np, sympy as sp, pickle
import scipy.linalg as sl
from scipy.interpolate import BSpline
from glue import *
from s13_onehole import background, J1
class One:   # one hole at (0,0,R), c=0
    def __init__(S,m,R):
        S.m=LD(m); S.R=LD(R); S.q=np.array([[0,0,R]],dtype=LD); S.c=LD(0); S.r1=np.sqrt(S.m)
        S.Phiq=1+S.R**2/4; S.N0q=(1-S.R**2/4)/S.Phiq; S.mu=S.m*(1-S.R**2/4); S.mup=S.mum=S.mu
        S.A=1/S.Phiq; S.B=S.N0q; S.Ms=S.A*S.mu; S.P=np.array([[0,0,1]],dtype=LD)
    Hs=Glue.Hs; inner=Glue.inner; outer=Glue.outer; metric=Glue.metric
def E_pull(m,R,x):
    """F_R^* E_R at points x, F_R(x)=x+R e3 chi(2|x|) ; returns E_tt and E_ij"""
    S=One(m,R); rr=np.sqrt((x**2).sum(1)); c0,c1,_=chi_fun(2*rr)
    y=x.copy(); y[:,2]+=LD(R)*c0
    N2,U=S.metric(coord(y)); Et,E=ein3(N2,U)
    J=np.zeros((len(x),3,3),dtype=LD); J[:]=np.eye(3); J[:,2,:]+=LD(R)*(c1*2/rr)[:,None]*x
    return Et,np.einsum('nki,nlj,nkl->nij',J,J,E)
def solve(m,nu=-0.5,nper=9.0,deg=7,R=1e-3):
    co,names=pickle.load(open('oh_1_even.pkl','rb')); sy=sp.symbols('n0 n1 n2 w0 w1 w2')
    lam=[[[sp.lambdify(sy,q,'numpy') for q in x] for x in row] for row in co]
    t0,t1=np.log(m/2),np.log(2.); ne=int(np.ceil((t1-t0)*nper)); br=np.linspace(t0,t1,ne+1); kn=np.r_[[t0]*deg,br,[t1]*deg]
    gx,gw=np.polynomial.legendre.leggauss(deg+3); T=(br[:-1,None]+(gx+1)/2*np.diff(br)[:,None]).ravel(); w_=(gw/2*np.diff(br)[:,None]).ravel()
    nb=len(kn)-deg-1; I=np.eye(nb); Bs=[np.nan_to_num(BSpline(kn,I,deg)(T)),np.nan_to_num(BSpline(kn,I,deg).derivative(1)(T)),np.nan_to_num(BSpline(kn,I,deg).derivative(2)(T))]
    N,W,e=background(T,m); w=np.minimum(1,m+e); meas=np.sqrt(np.abs(N.v)*W.v/w*w_); L=2
    cw=dict(a=1,b=1,j=np.sqrt(2),i=2.0); n=len(names); M=len(T); bg=(N.v,N.d,N.dd,W.v,W.d,W.dd); K=np.zeros((n*M,n*nb)); B0=np.zeros((n*M,n*nb))
    for r_ in range(n):
        for q in range(n):
            c2,c1,c0=[np.broadcast_to(np.asarray(f(*bg),float),T.shape) for f in lam[r_][q]]
            K[r_*M:(r_+1)*M,q*nb:(q+1)*nb]=(cw[names[r_]]*meas*w**(2-nu))[:,None]*(c2[:,None]*Bs[2]+c1[:,None]*Bs[1]+c0[:,None]*Bs[0])
        B0[r_*M:(r_+1)*M,r_*nb:(r_+1)*nb]=(cw[names[r_]]*meas*w**(-nu))[:,None]*Bs[0]
    mu=m; rr=W.v; f=1-2*mu/rr; ct=np.asarray(chi_fun(e/(4*mu))[0],float)
    th=dict(a=2*mu/rr**2,b=2*mu/rr**2,i=np.sqrt(np.maximum(f,0))*2*mu/rr**2,j=-2*mu/rr**2)
    Th=np.concatenate([cw[nm]*meas*w**(2-nu)*ct*th[nm] for nm in names])
    lin=np.concatenate([((cw[nm]**2*np.abs(N.v)*W.v**3*w_*ct*th[nm])[:,None]*Bs[0]).sum(0) for nm in names])
    # forcing E_1 in l=1: evaluate at theta0
    tht=0.8; om=np.array([np.sin(tht),0,np.cos(tht)],dtype=LD); eth=np.array([np.cos(tht),0,-np.sin(tht)],dtype=LD); eph=np.array([0,1,0],dtype=LD)
    x=(np.exp(T).astype(LD))[:,None]*om
    Ep=E_pull(m,R,x); Em=E_pull(m,-R,x); dt=(Ep[0]-Em[0])/(2*R); dE=(Ep[1]-Em[1])/(2*R)
    N2=(N.v**2).astype(LD); U=(W.v**2/np.exp(2*T)).astype(LD); q2=lambda a,b: np.einsum('nij,i,j->n',dE,a,b)
    F=dict(a=dt/N2/np.cos(tht),b=q2(om,om)/U/np.cos(tht),i=-q2(om,eth)/U/np.sin(tht),j=(q2(eth,eth)+q2(eph,eph))/2/U/np.cos(tht))
    chk=float(np.abs((q2(eth,eth)-q2(eph,eph))/U).max()/max(np.abs(F['a']).max(),np.abs(F['b']).max()))
    Fv=np.concatenate([cw[nm]*meas*w**(2-nu)*np.asarray(F[nm],float) for nm in names])
    sc=np.sqrt((B0**2).sum(0)); Kc=K/sc; lin=lin/sc
    ths=np.linalg.norm(Th); Amat=np.hstack([Kc,-(Th/ths)[:,None]]); 
    big=1e6; row=np.r_[lin/np.linalg.norm(lin),0]*big*np.linalg.norm(Kc,2)*1e-3
    sol,res,rk,sv=np.linalg.lstsq(np.vstack([Amat,row]),np.r_[-Fv,0],rcond=1e-15)
    lam1=sol[-1]/ths; resid=np.linalg.norm(Amat@sol+Fv)/np.linalg.norm(Fv)
    # c_*
    rho=np.exp(np.linspace(np.log(.5),np.log(8),200001)); y=rho; r=y*(1+1/(2*y))**2; ff=1-2/r; g_=np.asarray(chi_fun(y/4)[0],float)*(1+ff)/r**2
    cs=4*np.pi/3*16*np.trapezoid(g_,r)
    return lam1,cs,resid,chk
for m in (1e-3,1e-4,1e-5,1e-6,1e-7,1e-8):
    l1,cs,resid,chk=solve(m); l1b,_,residb,_=solve(m,nper=12.0)
    v=cs*l1/(16*np.pi); vb=cs*l1b/(16*np.pi)
    print('m=%.0e  c_*lambda_1/(16 pi)= %.6f (finer grid %.6f)  1-value=%.2e  rel.resid %.1e %.1e  (l=1 purity %.1e)'%(m,v,vb,1-vb,resid,residb,chk),flush=True)
