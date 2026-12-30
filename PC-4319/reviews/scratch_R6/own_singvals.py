"""Reviewer R6: independent computation of the constants of the one-hole control.
 own operator (own_operator.pkl) + own discretisation: Legendre polynomials on elements in x = log r, C^1 matching imposed through a null space,
 cut-off nodes of Theta are element boundaries.  Norms as in the paragraph: ||k||^2 = int r^(-2nu)|k|^2 dr/r, ||Lk||^2 = int r^(4-2nu)|Lk|^2 dr/r.
 Prints 1/s without lambda, 1/s with lambda, and the constant with the term m^(1-nu)|lambda| included."""
import sys, os, pickle, numpy as np, sympy as sp, scipy.linalg as sl
here = os.path.dirname(os.path.abspath(__file__))
r, m = sp.symbols('r m', positive=True)
co = [[[sp.sympify(z) for z in c] for c in row] for row in pickle.load(open(os.path.join(here,'own_operator.pkl'),'rb'))]
cof = [[[sp.lambdify((r,m),z,'numpy') for z in c] for c in row] for row in co]
from numpy.polynomial import legendre as Le
def chi(t):
    o = np.where(t<=1,1.,0.); i=(t>1)&(t<2); a=np.exp(-1/(2-t[i])); b=np.exp(-1/(t[i]-1)); o[i]=a/(a+b); return o
def run(mm, nu, nel, p, pc, chi_nodes=(8.,16.), theta='script', chifac=8.):
    ro = np.sort(np.roots([-1,0,1,-2*mm]).real); rb, rc = ro[1], ro[2]
    a, b = np.log(rb), np.log(rc); z1, z2 = np.log(chi_nodes[0]*mm), np.log(chi_nodes[1]*mm)
    n1 = max(1,int(np.ceil((z1-a)*nel))); n2 = max(2,int(np.ceil((z2-z1)*nel*3))); n3 = max(1,int(np.ceil((b-z2)*nel)))
    br = np.r_[np.linspace(a,z1,n1+1)[:-1], np.linspace(z1,z2,n2+1)[:-1], np.linspace(z2,b,n3+1)]
    ne = len(br)-1; P=p+1; nb=ne*P
    gx,gw = Le.leggauss(p+pc)
    V0 = Le.legvander(gx,p); D1 = np.array([Le.legval(gx,Le.legder(np.eye(P)[n])) if n>0 else 0*gx for n in range(P)]).T
    D2 = np.array([Le.legval(gx,Le.legder(np.eye(P)[n],2)) if n>1 else 0*gx for n in range(P)]).T
    x=[];q=[];S0=np.zeros((ne*len(gx),nb));Sx=S0.copy();Sxx=S0.copy()
    for e in range(ne):
        h=(br[e+1]-br[e])/2; x+=list(br[e]+(gx+1)*h); q+=list(gw*h); I=slice(e*len(gx),(e+1)*len(gx)); J=slice(e*P,(e+1)*P)
        S0[I,J]=V0; Sx[I,J]=D1/h; Sxx[I,J]=D2/h**2
    x=np.array(x);q=np.array(q);R=np.exp(x)
    # C^1 matching
    con=[]
    for e in range(ne-1):
        h1=(br[e+1]-br[e])/2;h2=(br[e+2]-br[e+1])/2
        c=np.zeros(nb);c[e*P:(e+1)*P]=1.;c[(e+1)*P:(e+2)*P]=-(-1.)**np.arange(P);con.append(c)
        n=np.arange(P);d1=n*(n+1)/2.
        c=np.zeros(nb);c[e*P:(e+1)*P]=d1/h1;c[(e+1)*P:(e+2)*P]=-((-1.)**(n+1))*d1/h2;con.append(c/np.abs(c).max())
    N = sl.null_space(np.array(con)) if con else np.eye(nb)
    S0,Sx,Sxx=S0@N,Sx@N,Sxx@N; nn=N.shape[1]
    Nd=[S0,Sx/R[:,None],(Sxx-Sx)/R[:,None]**2]
    f=(R-rb)*(rc-R)*(R+rb+rc)/R
    # |k|^2 integrated over S^2 (int Y^2=1, int|dY|^2=2): (2A)^2 + B^2 + 4 f I^2/r^2 + 2 J^2
    cw2=[np.ones_like(R),np.ones_like(R),4*f/R**2,2*np.ones_like(R)]
    Z=np.zeros_like(S0)
    vals=[[2*S0,Z,Z,Z],[2*S0,f[:,None]*S0,Z,Z],[Z,Z,S0,Z],[Z,Z,Z,S0]]; G=[np.hstack(v) for v in vals]
    wk=np.sqrt(q)*R**(-nu); wl=np.sqrt(q)*R**(2-nu)
    BB=np.vstack([(np.sqrt(cw2[i])*wk)[:,None]*G[i] for i in range(4)])
    K=[]
    for i in range(4):
        blocks=[]
        for j in range(4):
            M=0
            for kk in range(3):
                M=M+np.broadcast_to(np.asarray(cof[i][j][kk](R,mm),float),R.shape)[:,None]*Nd[kk]
            blocks.append(M)
        K.append((np.sqrt(cw2[i])*wl)[:,None]*np.hstack(blocks))
    K=np.vstack(K)
    sc=np.linalg.norm(BB,axis=0); Q,Rq=np.linalg.qr(BB/sc); 
    KK=sl.solve_triangular(Rq.T,(K/sc).T,lower=True).T
    s0=np.linalg.svd(np.linalg.qr(KK,mode='r'),compute_uv=False)
    c=chi(R/(chifac*mm))
    # T = Lie_{dphi} g_S, phi=(r-m)Y : (2A,B,I,J) = (2m/r^2, 2m/r^2, 2m/r, -2m/r^2)
    thv=[2*mm/R**2*c,2*mm/R**2*c,2*mm/R*c,-2*mm/R**2*c]
    Th=np.concatenate([np.sqrt(cw2[i])*wl*thv[i] for i in range(4)]); nTh=np.linalg.norm(Th)
    # pairing int <k,Theta> dv, dv = r^2 dr = r^3 dx
    con2=sum(((cw2[i]*q*R**3*thv[i])[:,None]*G[i]).sum(0) for i in range(4))/sc
    con2=sl.solve_triangular(Rq.T,con2,lower=True); NN=sl.null_space(con2[None,:]/np.linalg.norm(con2))
    Pk=KK-np.outer(Th/nTh,(Th/nTh)@KK)
    s1=np.linalg.svd(np.linalg.qr(Pk,mode='r')@NN,compute_uv=False)[-1]
    # including lambda: min |L k - lam Theta|^2/(|k|^2 + m^(2-2nu) lam^2)
    aug=np.hstack([KK@NN,-(Th/mm**(1-nu))[:,None]]); s2=np.linalg.svd(np.linalg.qr(aug,mode='r'),compute_uv=False)[-1]
    return s0[-1],s0[-2],s1,s2,4*nn,nTh/mm**(1-nu)
if __name__=='__main__':
    for nu in (-0.5,-0.1):
        for mm in (1e-2,1e-3,1e-4,1e-5):
            for (nel,p) in ((1,14),(1,20),(2,18)):
                s=run(mm,nu,nel,p,8)
                print(f'nu={nu} m={mm:.0e} nel={nel} p={p} dim={s[4]}: s0={s[0]:.4e} (1/s0={1/s[0]:.4e}, s0/m^2={s[0]/mm**2:.2f}), second={s[1]:.4f}; with lambda s1={s[2]:.5f} (1/s1={1/s[2]:.4f}); incl. m^(1-nu)|lambda|: 1/s2={1/s[3]:.4f}; |Theta|/m^(1-nu)={s[5]:.3f}',flush=True)
