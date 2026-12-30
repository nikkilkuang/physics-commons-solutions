"""Reviewer R6: constants of the linear estimate for ONE central hole glued as in Section 5 (R=0,c=0,A=B=1,mu=m), type l=1 even, own code.
g~ = chi(rho/r1) g_in + (1-chi) g_out, r1 = m^(1/2), chi_0 = chi(2 rho), Theta = chi(rho/(4m)) T.  Radial variable: areal radius r = rho*U(rho).
Norms: 'w' : int w^(-2nu)|k|^2 dv/w^3, w = min(1,m+rho), dv = sqrt(a/F) r^2 dr ;  'r': int r^(-2nu)|k|^2 dr/r as in the paragraph."""
import sys, os, pickle, numpy as np, sympy as sp, scipy.linalg as sl
from scipy.optimize import brentq
from numpy.polynomial import legendre as Le
here=os.path.dirname(os.path.abspath(__file__))
S=sp.symbols('a0 a1 a2 F0 F1 F2'); r_=sp.symbols('r',positive=True)
co=[[[sp.sympify(z) for z in c] for c in row] for row in pickle.load(open(os.path.join(here,'own_operator_general.pkl'),'rb'))]
cof=[[[sp.lambdify((r_,)+S,z,'numpy') for z in c] for c in row] for row in co]
Ef=[sp.lambdify((r_,)+S,sp.sympify(z),'numpy') for z in pickle.load(open(os.path.join(here,'own_E_general.pkl'),'rb'))]
# ---- truncated Taylor series in (rho-rho0): arrays c[k], k=0..K-1 (coefficients, not derivatives)
KT=5
def tmul(a,b): return np.array([sum(a[i]*b[k-i] for i in range(k+1)) for k in range(KT)])
def tinv(a):
    c=np.zeros_like(a); c[0]=1/a[0]
    for k in range(1,KT): c[k]=-sum(a[i]*c[k-i] for i in range(1,k+1))/a[0]
    return c
def tpow(a,al):
    c=np.zeros_like(a); c[0]=a[0]**al
    for k in range(1,KT): c[k]=sum((al*i-(k-i))*a[i]*c[k-i] for i in range(1,k+1))/(k*a[0])
    return c
def texp(a):
    c=np.zeros_like(a); c[0]=np.exp(a[0])
    for k in range(1,KT): c[k]=sum(i*a[i]*c[k-i] for i in range(1,k+1))/k
    return c
def tconst(v,like): c=np.zeros_like(like); c[0]=v; return c
def tdiff(a): c=np.zeros_like(a); c[:-1]=np.array([(k+1)*a[k+1] for k in range(KT-1)]); return c      # top coefficient lost
def tchi(tt):
    t0=tt[0]; c=np.zeros_like(tt); c[0]=np.where(t0<=1,1.,0.)
    i=(t0>1)&(t0<2); s0=tt[:,i]; phi0=1/(2-s0[0])-1/(s0[0]-1); ok=np.abs(phi0)<200
    out=np.zeros_like(s0); out[0]=np.where(phi0<0,1.,0.)
    z=s0[:,ok]; two=tconst(2.,z); one=tconst(1.,z); ph=tinv(two-z)-tinv(z-one); out[:,ok]=tinv(one+texp(ph)); c[:,i]=out; return c
def jet_all(rho,mm):
    p=np.zeros((KT,len(rho))); p[0]=rho; p[1]=1.; one=tconst(1.,p); H=0.5*tinv(p)
    ca=tchi(p/np.sqrt(mm)); c0=tchi(2*p); Phi=one+0.25*tmul(p,p); N0=tmul(one-0.25*tmul(p,p),tinv(Phi))
    up,dn=one+mm*H,one-mm*H; q=tmul(dn,tinv(up)); ai=tmul(q,q); bi=tpow(up,4.)
    psi=one+mm*tmul(c0,H); phi=one-mm*tmul(c0,H); q=tmul(N0,tmul(phi,tinv(psi))); ao=tmul(q,q); bo=tmul(tpow(psi,4.),tpow(Phi,-2.))
    a=tmul(ca,ai)+tmul(one-ca,ao); b=tmul(ca,bi)+tmul(one-ca,bo)
    r=tmul(p,tpow(b,0.5)); dr=tdiff(r); F=tmul(tmul(dr,dr),tinv(b)); idr=tinv(dr); D=lambda e: tmul(tdiff(e),idr)
    a1=D(a); F1=D(F)
    return r[0],a[0],a1[0],D(a1)[0],F[0],F1[0],D(F1)[0]
def chi(t):
    t=np.asarray(t,float); o=np.where(t<=1,1.,0.); i=(t>1)&(t<2); o[i]=1/(1+np.exp(np.clip(1/(2-t[i])-1/(t[i]-1),-700,700))); return o
def run(mm,nu,nel,P0,norm='w'):
    r1=np.sqrt(mm); U=lambda q: (1+mm/(2*q))**2
    rin=lambda q: q*U(q); rout=lambda q: q*(1+mm*chi(2*q)/(2*q))**2/(1+q*q/4)
    nodes_rho=[mm/2,4*mm,8*mm,r1,2*r1,0.5,1.0,2.0]
    def rofrho(q):
        q=np.atleast_1d(np.asarray(q,float)); c=chi(q/r1); return q*np.sqrt(c*(1+mm/(2*q))**4+(1-c)*(1+mm*chi(2*q)/(2*q))**4/(1+q*q/4)**2)
    rn=[float(rofrho(q)[0]) for q in nodes_rho]; rn[0]=2*mm; rn[-1]=1.0
    br=[np.log(rn[0])]
    for A,B,fac in zip(rn[:-1],rn[1:],(1,3,1,4,1,3,1)):
        n=max(1,int(np.ceil((np.log(B)-np.log(A))*nel*fac))); br+=list(np.linspace(np.log(A),np.log(B),n+1)[1:])
    br=np.array(br); ne=len(br)-1; P=P0+1; nb=ne*P; gx,gw=Le.leggauss(P0+8); ng=len(gx)
    V0=Le.legvander(gx,P0); D1=np.array([Le.legval(gx,Le.legder(np.eye(P)[n])) if n>0 else 0*gx for n in range(P)]).T
    D2=np.array([Le.legval(gx,Le.legder(np.eye(P)[n],2)) if n>1 else 0*gx for n in range(P)]).T
    x=np.zeros(ne*ng); q=x.copy(); S0=np.zeros((ne*ng,nb)); Sx=S0.copy(); Sxx=S0.copy()
    for e in range(ne):
        h=(br[e+1]-br[e])/2; I=slice(e*ng,(e+1)*ng); Jj=slice(e*P,(e+1)*P); x[I]=br[e]+(gx+1)*h; q[I]=gw*h; S0[I,Jj]=V0; Sx[I,Jj]=D1/h; Sxx[I,Jj]=D2/h**2
    con=[]
    for e in range(ne-1):
        h1=(br[e+1]-br[e])/2; h2=(br[e+2]-br[e+1])/2; n=np.arange(P)
        c=np.zeros(nb); c[e*P:(e+1)*P]=1.; c[(e+1)*P:(e+2)*P]=-(-1.)**n; con.append(c)
        d1=n*(n+1)/2.; c=np.zeros(nb); c[e*P:(e+1)*P]=d1/h1; c[(e+1)*P:(e+2)*P]=-((-1.)**(n+1))*d1/h2; con.append(c/np.abs(c).max())
    N=sl.null_space(np.array(con)); S0,Sx,Sxx=S0@N,Sx@N,Sxx@N; R=np.exp(x)
    Nd=[S0,Sx/R[:,None],(Sxx-Sx)/R[:,None]**2]
    # rho(r)
    rho=np.array([brentq(lambda s: float(rofrho(np.exp(s))[0])-Rk,np.log(mm/2)-1e-9,np.log(2.)+1e-9,xtol=1e-15,rtol=1e-15) for Rk in R]); rho=np.exp(rho)
    jet=np.zeros((6,len(R)))
    A1=R<=rn[3]; A5=R>=rn[6]; f=1-2*mm/R; fs=[f,2*mm/R**2,-4*mm/R**3]; 
    for i in range(3): jet[i][A1]=fs[i][A1]; jet[3+i][A1]=fs[i][A1]
    gs=[1-R**2,-2*R,-2*np.ones_like(R)]
    for i in range(3): jet[i][A5]=gs[i][A5]; jet[3+i][A5]=gs[i][A5]
    for lo,hi,Jf in ((rn[3],rn[4],jet_all),(rn[4],rn[5],jet_all),(rn[5],rn[6],jet_all)):
        I=(R>lo)&(R<=hi) if hi<rn[6] else (R>lo)&(R<rn[6])
        v=Jf(rho[I],mm); assert np.max(np.abs(v[0]-R[I])/R[I])<1e-11; 
        for i in range(6): jet[i][I]=v[1+i]
    a,F=jet[0],jet[3]; assert (a>0).all() and (F>0).all()
    w=np.minimum(1,mm+rho)
    E=[np.asarray(e(R,*jet),float) for e in Ef]
    cw2=[np.ones_like(R),np.ones_like(R),4*F/R**2,2*np.ones_like(R)]
    dv=q*R**3*np.sqrt(a/F)
    if norm=='w': wk=np.sqrt(dv*w**(-2*nu-3)); wl=np.sqrt(dv*w**(4-2*nu-3))
    else: wk=np.sqrt(q)*R**(-nu); wl=np.sqrt(q)*R**(2-nu)
    Zr=np.zeros_like(S0); vals=[[2*S0,Zr,Zr,Zr],[2*S0,F[:,None]*S0,Zr,Zr],[Zr,Zr,S0,Zr],[Zr,Zr,Zr,S0]]; G=[np.hstack(v) for v in vals]
    BB=np.vstack([(np.sqrt(cw2[i])*wk)[:,None]*G[i] for i in range(4)]); K=[]
    for i in range(4):
        bl=[]
        for j in range(4):
            M=0
            for kk in range(3): M=M+np.broadcast_to(np.asarray(cof[i][j][kk](R,*jet),float),R.shape)[:,None]*Nd[kk]
            bl.append(M)
        K.append((np.sqrt(cw2[i])*wl)[:,None]*np.hstack(bl))
    K=np.vstack(K); sc=np.linalg.norm(BB,axis=0); Rq=np.linalg.qr(BB/sc,mode='r'); KK=sl.solve_triangular(Rq.T,(K/sc).T,lower=True).T
    s0=np.linalg.svd(np.linalg.qr(KK,mode='r'),compute_uv=False)[-1]
    c=chi(rho/(4*mm)); thv=[2*mm/R**2*c,2*mm/R**2*c,2*mm/R*c,-2*mm/R**2*c]
    Th=np.concatenate([np.sqrt(cw2[i])*wl*thv[i] for i in range(4)]); nT=np.linalg.norm(Th)
    c2=sum(((cw2[i]*dv*thv[i])[:,None]*G[i]).sum(0) for i in range(4))/sc; c2=sl.solve_triangular(Rq.T,c2,lower=True); NN=sl.null_space(c2[None,:]/np.linalg.norm(c2))
    Pk=KK-np.outer(Th/nT,(Th/nT)@KK); s1=np.linalg.svd(np.linalg.qr(Pk,mode='r')@NN,compute_uv=False)[-1]
    Esup=max(np.max(np.abs(e)*w**(2-nu)) for e in E)
    return s0,s1,4*N.shape[1],Esup
if __name__=='__main__':
    for norm in ('w','r'):
        for nu in (-0.5,-0.1):
            for mm in (1e-3,1e-4,1e-5):
                for nel,P0 in ((1,12),(1.5,16)):
                    s0,s1,dim,Es=run(mm,nu,nel,P0,norm)
                    print(f'norm={norm} nu={nu} m={mm:.0e} dim={dim}: s0={s0:.4e} (1/s0={1/s0:.3e}, s0/m^2={s0/mm**2:.2f}) ; with lambda s1={s1:.4f} (1/s1={1/s1:.3f}); sup w^(2-nu)|E comp|={Es:.3e}',flush=True)
