"""End-to-end tests of the linear part, in double precision:
 1. v^T T u (matrix T of galerkin.assemble with the certified coefficient polynomials) against int <v, DF(U^)u> dmu, where DF(U^)u is the derivative (complex step) of the exact nonlinear map of exact_map.py; random polynomial u, v of degree <= n;
 2. the form b of (15.25) in the same way against the defining integral;
 3. the weighted residual |F(0)| against the certified bounds.
The coefficients of L in the text contain S and 2z^2A instead of Ric(ghat) and *dA; the difference is of the size of the residual (1e-7).
usage: test_linear.py outdir [n]"""
from exact_map import *; import json; from galerkin import assemble,MAIN,KILL; from pointwise import loadF; from bilinear import Clist; from gauge_killing import ClistB,fieldsB; import pickle
out=sys.argv[1]; n=int(sys.argv[2]) if len(sys.argv)>2 else 5; D=load(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','data.npz')); rng=np.random.default_rng(1)
X=loadF(out+'/bilinear52.pkl'); B=UB(MAIN,n,11); T=assemble(B,B,X,Clist()); print('matrix',T.shape); m=6; U=rng.standard_normal((m,B.N))/np.sqrt(B.N); V=rng.standard_normal((m,B.N))/np.sqrt(B.N); M1=V@T@U.T
Xk=loadF(out+'/gk_fields.pkl'); Bk=[UB(KILL[i],n,3) for i in (0,1)]; Tk=[assemble(b,b,Xk,ClistB()) for b in Bk]; Uk=[rng.standard_normal((m,b.N))/np.sqrt(b.N) for b in Bk]
def vec(b,x,im): F=FB('V',0,(im+1)%2,b.n); fill(b,x,dict(X=(F,0),X3=(F,1))); return F
G=CGrid.quad(190,nmax=D['Y'].n); I=np.zeros((m,m)); Ik=[np.zeros((m,m)) for _ in (0,1)]; r=np.zeros(4); fu=[random_fields(B,x) for x in U]; fv=[random_fields(B,x) for x in V]; fk=[[vec(b,x,im) for x in uk] for im,(b,uk) in enumerate(zip(Bk,Uk))]
for ix in chunks(G,3):
    p=Point(D,G,ix); w=np.repeat(G.w[ix],G.n1*G.N2)/(G.n1*G.N2); z0=p.zero; H0=J(*[np.zeros(x.shape) for x in (p.g.f,p.g.d,p.g.dd)]); a0=J(*[np.zeros(x.shape) for x in (p.A.f,p.A.d,p.A.dd)]); R=p.rows(H0,z0,a0,z0); r+=[(w*x.reshape(-1,x.shape[-1])**2).sum() for x in R]
    Lu=[p.derivative([jet(F,G,ix) for F in f]) for f in fu]; vv=[[jet(F,G,ix).f for F in f] for f in fv]
    for i in range(m):
        for j in range(m): I[i,j]+=sum((w*(a*b).reshape(-1,a.shape[-1])).sum() for a,b in zip(vv[i],Lu[j]))
    Gh=p.bg['conn'][0]; gi=p.bg['conn'][2].f; dv=w/p.d.f; z=p.z.f; dph=p.ph.d; AA=p.A.f
    for im in (0,1):
        K=[]
        for F in fk[im]: W=mul('ia,i->a',p.Y,scal(p.sh,jet(F,G,ix))); K.append((W.f,W.d+es('cadN,dN->acN',Gh,W.f)))      # vector field X=sigma_h X~_i e_i, components in E_a
        for i in range(m):
            for j in range(m): (x,nx),(y,ny)=K[i],K[j]; Ik[im][i,j]+=(dv*.5*(es('abN,cdN,acN,bdN->N',gi,p.g.f,nx,ny)+1.5*(x*dph).sum(0)*(y*dph).sum(0)-(2*z**3-1.5*z**4)*es('abN,aN,bN->N',p.g.f,x,y)+6*z*z*(x*AA).sum(0)*(y*AA).sum(0))).sum()
print('1. bilinear form of L: size %.3e, largest difference %.2e'%(abs(M1).max(),abs(M1-I).max()))
for im in (0,1): Mk=Uk[im]@Tk[im]@Uk[im].T; print('2. form b, sector %d: size %.3e, largest difference %.2e'%(im,abs(Mk).max(),abs(Mk-Ik[im]).max()))
r=np.sqrt(r); print('3. weighted residual: second-order rows %.4e, first-order rows %.4e'%(np.hypot(r[0],r[1]),np.hypot(r[2],r[3])))
f=out+'/final.json'
if os.path.exists(f): F=json.load(open(f)); print('   certified bounds: %.4e , %.4e'%(F['eta2'],F['eta1']))
