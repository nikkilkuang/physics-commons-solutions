# item 2: residuals of (S1)-(S3) for a computed solution, assembled with own code (7-point quadrature, metric inverse, exact b and mu)
import sys, numpy as np
sys.path.insert(0,'/workspace/section11/checks/coupled_system'); sys.dont_write_bytecode=True
import geom as G
from scipy.integrate import quad
mesh,sol,T=sys.argv[1],sys.argv[2],float(sys.argv[3])
d=np.load(mesh); p,t=d['p'],d['t']; s=np.load(sol); f,rho,logN=s['f'],s['rho'],s['logN']; Ep=float(s['Ep'])
dl,M,ja,ga,eps1=0.25,3.0,1.0,55.0,0.2; c=1+1/ga; kap=eps1/(2*T); l1=np.log(2*M/dl)+1; E1=1000.0
chi0=lambda u: G.smooth(np.asarray(u,float)-1)
# table of log G_gamma
ct=lambda y: np.where(y<=M,y,np.where(y>=2*M,1.5*M,y-(y-M)**2/(2*M)))
ys=np.linspace(M,3*M,6001); I=np.array([0.0]+list(np.cumsum((lambda h,ym: ga*np.exp((ga-1)*np.log(ct(ym)/M))*h)(ys[1]-ys[0],(ys[1:]+ys[:-1])/2))))/M
def logG(Y): return np.where(Y<=M,ga*np.log(np.maximum(Y,1e-300)),ga*np.log(M)+np.log1p(np.interp(Y,ys,I)))
def Nfun(x,b,Y,e):
    lam=l1*(chi0(-np.log(b)/ja)+chi0(1+2.0*np.log(np.hypot(x[...,0],x[...,1])/3.2))+chi0(np.array([e/E1]))[0])
    lg=-ga*np.log(dl)-ga*lam+logG(Y); g=np.exp(np.minimum(lg,300)); w=g-1; vp=np.where(w<=0,0,np.where(w>=1,w-.5,w*w/2))
    N=dl*np.exp(np.log1p(vp)/ga); far=(b<0.5*np.exp(-2*ja))|(np.hypot(x[...,0],x[...,1])>G.R/2); return np.where(far,dl,N)
# 7 point rule (degree 5)
a1,b1,a2,b2=0.059715871789770,0.470142064105115,0.797426985353087,0.101286507323456
L=np.array([[1/3]*3,[a1,b1,b1],[b1,a1,b1],[b1,b1,a1],[a2,b2,b2],[b2,a2,b2],[b2,b2,a2]]); wq=np.array([0.225]+[0.132394152788506]*3+[0.125939180544827]*3)
X=p[t]; E1v=X[:,1]-X[:,0]; E2v=X[:,2]-X[:,0]; det=E1v[:,0]*E2v[:,1]-E1v[:,1]*E2v[:,0]; ar=det/2; assert ar.min()>0
# gradients of the barycentric coordinates by rotation of the opposite edges
def rot(v): return np.c_[-v[:,1],v[:,0]]
B=np.stack([rot(X[:,2]-X[:,1]),rot(X[:,0]-X[:,2]),rot(X[:,1]-X[:,0])],axis=1)/det[:,None,None]
gf=np.einsum('eij,ei->ej',B,f[t]); gr=np.einsum('eij,ei->ej',B,rho[t]); inside=G.rr(X.mean(1))<G.R
n=len(p); r1=np.zeros(n); g1=np.zeros(n); r2=np.zeros(n); g2=np.zeros(n); EP=0; EPs=0; area=0
nodeN=np.exp(logN)
for k in range(7):
    x=np.einsum('i,eij->ej',L[k],X); w=wq[k]*ar; b=np.maximum(G.b(x),1e-12); m2=np.exp(2*G.mu(x)); rh=rho[t]@L[k]; fv=f[t]@L[k]
    N=np.where(inside,Nfun(x,b,rh/b,Ep),dl); ff=np.where(inside[:,None],gf,0)
    q=np.einsum('ei,ej->eij',ff,ff)*(N**2)[:,None,None]; q[:,0,0]+=m2; q[:,1,1]+=m2; qi=np.linalg.inv(q); sd=np.sqrt(np.linalg.det(q))
    Fl=sd[:,None]*np.einsum('eij,ej->ei',qi,gr)                              # sqrt(det) qbar^{-1} d rho
    for i in range(3):
        v=(B[:,i]*Fl).sum(1)*w; np.add.at(r1,t[:,i],v); np.add.at(g1,t[:,i],np.abs(v))
    S2=N**2*(ff**2).sum(1)/m2; C=np.sqrt(1+S2); W=np.sqrt(1+S2/c); kk=c/(c+S2)
    # K_eps(e1,e1)
    K=np.zeros(len(x)); nf=np.hypot(*ff.T)+1e-300
    for z,a in ((2.0,0.8),(-1.6,0.6)):
        vv=x-np.array([0,z]); rr=np.hypot(*vv.T); K+=(1/a+eps1/2)*(1-G.smooth((rr-a-0.1)/0.4))*(3*((ff*vv).sum(1)/nf/rr)**2-1)
    gl=np.einsum('eij,ei->ej',B,np.log(Nfun(p,np.maximum(G.b(p),1e-12),rho/np.maximum(G.b(p),1e-12),Ep))[t])
    src=b*m2*(C/W)*((1-kk)*K-kap*fv)+b*N/W*kk*(gl*ff).sum(1)
    for i in range(3):
        v1=-(b*N/W*(B[:,i]*ff).sum(1))*w*inside; v2=src*L[k][i]*w*inside; np.add.at(r2,t[:,i],v1+v2); np.add.at(g2,t[:,i],np.abs(v1)+np.abs(v2))
    # E' with exact d log b
    h=1e-6; gb=np.stack([(G.b(x+[h,0])-G.b(x-[h,0]))/(2*h),(G.b(x+[0,h])-G.b(x-[0,h]))/(2*h)],axis=1); dU=gr/np.maximum(rh,1e-12)[:,None]-gb/b[:,None]
    ok=(b>=0.5*np.exp(-2*ja))&(np.hypot(*x.T)<G.R/2)&(rh/b>dl/2); EP+=2*np.pi*(rh*sd*np.einsum('ei,eij,ej->e',dU,qi,dU)*w)[ok].sum()
    ok2=(b>=np.exp(-2*ja))&(np.hypot(*x.T)<G.R/4)&(rh/b>dl); EPs+=2*np.pi*(rh*sd*np.einsum('ei,eij,ej->e',dU,qi,dU)*w)[ok2].sum()
gam=(p[:,0]<1e-7)|(np.abs(G.dc(p))<1e-7); sig=(np.abs(G.d1(p))<1e-7)|(np.abs(G.d2(p))<1e-7); outb=G.rr(p)>G.ROUT-1e-6
fr1=~gam&~outb; fr2=(G.rr(p)<G.R-1e-6)&~sig
print('nodes',n,' residual of (S2) relative to the sum of |element terms|: median %.1e, 99%% %.1e, max %.1e (free nodes, sigma included)'%(np.median(np.abs(r1[fr1])/g1[fr1]),np.quantile(np.abs(r1[fr1])/g1[fr1],.99),(np.abs(r1[fr1])/g1[fr1]).max()))
print('   residual of (S1), i.e. (3.6): median %.1e, 99%% %.1e, max %.1e (axis included)'%(np.median(np.abs(r2[fr2])/g2[fr2]),np.quantile(np.abs(r2[fr2])/g2[fr2],.99),(np.abs(r2[fr2])/g2[fr2]).max()))
Nn=Nfun(p,np.maximum(G.b(p),1e-12),rho/np.maximum(G.b(p),1e-12),Ep); k=(G.b(p)>1e-9)
print('   N at the nodes: max rel. difference %.1e'%np.abs(Nn[k]/nodeN[k]-1).max(),'  f=T on sigma:',np.abs(f[sig]-T).max(),' f outside:',np.abs(f[G.rr(p)>=G.R-1e-6]).max(),' rho on Gamma:',np.abs(rho[gam]).max())
print("   E' program = %.2f ;  with exact d log b and 7-point rule, sharp cut-offs {b>=e^-2ja/2, r<R/2, Y>delta/2}: %.2f ;  smallest possible zeta_a chi_1, {b>=e^-2ja, r<R/4, Y>delta}: %.2f"%(Ep,EP,EPs))
