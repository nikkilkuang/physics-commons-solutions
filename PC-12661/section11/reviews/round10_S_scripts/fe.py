# Reviewer S: direct Q1-FE computation of rho_bar on a genus-1 surface (one Sigma): half plane minus {r<b}, arcs of r=b glued a b a^-1 b^-1, rest of r=b is sigma (Neumann).
# q flat for r>b, f = T*f_n as in Prop. B.6 (N=1). Looks for zeros of dZbar/dZ in r>=R.
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla, sys, time
def solve(T,n,Nth,b=1.0,R0=1.02,ratio=4.1,arcs=(4,4,4),Ns1=6,Ns2=150,Ns3=60,Rout=12.0,deg=0):
    R=ratio*R0
    # theta grid with Nth cells; arcs proportions (S0,A,B,A',B',S1): need |A|=|A'|, |B|=|B'|
    unit=Nth//24
    j0=arcs[0]*unit; LA=arcs[1]*unit; LB=arcs[2]*unit
    jA=(j0,j0+LA); jB=(jA[1],jA[1]+LB); jA2=(jB[1],jB[1]+LA); jB2=(jA2[1],jA2[1]+LB)
    th=np.linspace(0,np.pi,Nth+1)
    s=np.concatenate([np.linspace(np.log(b),np.log(R0),Ns1+1)[:-1],np.linspace(np.log(R0),np.log(R),Ns2+1)[:-1],np.linspace(np.log(R),np.log(Rout*R),Ns3+1)])
    iR=Ns1+Ns2; Ms=len(s)
    idx=lambda i,j:i*(Nth+1)+j
    # dof map
    N=Ms*(Nth+1); par=np.arange(N)
    def find(a):
        while par[a]!=a: a=par[a]
        return a
    def glue(p,q):
        a,c=find(p),find(q)
        if a!=c: par[max(a,c)]=min(a,c)
    for k in range(LA+1): glue(idx(0,jA[0]+k),idx(0,jA2[1]-k))
    for k in range(LB+1): glue(idx(0,jB[0]+k),idx(0,jB2[1]-k))
    for j in range(Nth+1): par[j]=find(j)
    # f_n and derivatives at quadrature points
    def bump(x): 
        x=np.clip(x,0,1); return x*x*x*(10-15*x+6*x*x)
    def dbump(x):
        x=np.clip(x,0,1); return 30*x*x*(1-x)**2
    w=0.12
    x=lambda r:(r-R0)/(R-R0)
    ps=lambda r:1-bump((x(r)-(1-w))/w); dps=lambda r:-dbump((x(r)-(1-w))/w)/w/(R-R0)
    ss=lambda r:bump(x(r)/w); dss=lambda r:dbump(x(r)/w)/w/(R-R0)
    def fd(r,t):
        c=1-np.cos(2*n*t); ins=(r>R0)&(r<R)
        fr=dps(r)*(1-.5*ss(r)*c)-ps(r)*.5*dss(r)*c; ft=-ps(r)*ss(r)*n*np.sin(2*n*t)
        return T*np.where(ins,r*fr,0),T*np.where(ins,ft,0)
    I,J=np.meshgrid(np.arange(Ms-1),np.arange(Nth),indexing='ij'); I=I.ravel();J=J.ravel()
    hs=s[I+1]-s[I]; ht=np.pi/Nth
    g=np.array([-1,1])/np.sqrt(3)*.5+.5
    Ke=np.zeros((len(I),4,4))
    for a in g:
        for c in g:
            S=s[I]+a*hs; r=np.exp(S); t=(J+c)*ht
            fs,ft=fd(r,t); fs=fs/r; ft=ft/r
            D=np.sqrt(1+fs**2+ft**2)
            Ass=(1+ft**2)/D; Att=(1+fs**2)/D; Ast=-fs*ft/D
            dNs=np.array([-(1-c),(1-c),-c,c])[:,None]/hs; dNt=np.array([-(1-a),-a,(1-a),a])[:,None]*np.ones_like(hs)/ht
            wq=.25*hs*ht
            for p in range(4):
                for q in range(4):
                    Ke[:,p,q]+=wq*(Ass*dNs[p]*dNs[q]+Att*dNt[p]*dNt[q]+Ast*(dNs[p]*dNt[q]+dNt[p]*dNs[q]))
    nod=np.stack([idx(I,J),idx(I+1,J),idx(I,J+1),idx(I+1,J+1)],1)
    nod=par[nod]
    A=sp.coo_matrix((Ke.ravel(),(np.repeat(nod,4,1).ravel(),np.tile(nod,(1,4)).ravel())),shape=(N,N)).tocsr()
    # Robin at the outer end: d_s rho = 2 r sin - rho
    F=np.zeros(N); j=np.arange(1,Nth); o=idx(Ms-1,j)
    A=A+sp.coo_matrix((np.full(len(j),ht),(o,o)),shape=(N,N)).tocsr(); F[o]+=2*np.exp(s[-1])*np.sin(th[j])*ht
    free=np.ones(N,bool); free[par!=np.arange(N)]=False
    free[idx(np.arange(Ms),0)]=False; free[idx(np.arange(Ms),Nth)]=False
    fr=np.where(free)[0]
    u=np.zeros(N); u[fr]=sla.spsolve(A[fr][:,fr].tocsc(),F[fr]); u=u[par]
    v=u[idx(iR,np.arange(Nth+1))]/R-np.sin(th)
    M=60; c=np.array([2/np.pi*np.sum(v*np.sin(m*th))*ht for m in range(1,M+1)])   # b_m R^{-m-1}
    pol=np.zeros(M+2); pol[0]=1; pol[2:]=np.arange(1,M+1)*c
    z=np.roots(pol[::-1]); z=z[(abs(z)<1.0)]
    zr=sorted((1/abs(z)).tolist(),reverse=True)
    near=np.roots(pol[::-1]); near=near[np.argsort(abs(near))][:4]
    return R,u,v,c,zr,1/abs(near),np.sum(np.arange(1,M+1)*c**2),v.max()+0
if __name__=="__main__":
    t0=time.time()
    # f=0 with small R to locate the critical points outside r=b
    R,u,v,c,zr,near,en,_=solve(0.0,1,960,ratio=1.02,Ns2=6)
    print("f=0: critical points with r>R=%.4f (r/R0):"%R,[round(x*R/1.02,4) for x in zr],"sum n b_n^2 R^-2n-2 = %.4f (<=1)"%en,"%.1fs"%(time.time()-t0))
