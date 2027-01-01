# Remark 6(i)-(ii): numerical DEC test of a folded graph in -dt^2+g_t with prescribed second t-derivative, from the spacetime Einstein tensor
# g_t = g0 + 2tK + t^2/2 g2, one point, random spatial 2-jets; G from a finite-difference-free symbolic-numeric Ricci
import numpy as np
rng=np.random.default_rng(3)
def ricci(G,dG,ddG):
    n=4; Gi=np.linalg.inv(G)
    # dG[a,b,c]=d_c G_ab ; ddG[a,b,c,d]=d_c d_d G_ab
    Gam_l=0.5*(np.einsum('abc->abc',dG)+np.einsum('acb->abc',dG)-np.einsum('bca->abc',dG))  # Gam_{a,bc}
    Gam=np.einsum('ad,dbc->abc',Gi,Gam_l)
    dGam_l=0.5*(np.einsum('abcd->abcd',ddG)+np.einsum('acbd->abcd',ddG)-np.einsum('bcad->abcd',ddG)) # d_d Gam_{a,bc}
    dGi=-np.einsum('ae,efd,fb->abd',Gi,dG,Gi)
    dGam=np.einsum('aed,ebc->abcd',dGi,Gam_l)+np.einsum('ae,ebcd->abcd',Gi,dGam_l)
    R=np.einsum('abca->bc',dGam)-np.einsum('abac->bc',dGam)+np.einsum('aad,dbc->bc',Gam,Gam)-np.einsum('acd,dba->bc',Gam,Gam)
    return R
def sym(a): return (a+a.swapaxes(0,1))/2
bad=0; mn=9; used=0
for trial in range(300):
    A=rng.normal(size=(3,3))*0.2; g0=np.eye(3)+sym(A)*0.3
    dg=sym(rng.normal(size=(3,3,3)))*0.3; ddg=sym(rng.normal(size=(3,3,3,3)))*0.3; ddg=(ddg+ddg.transpose(0,1,3,2))/2
    K=sym(rng.normal(size=(3,3)))*0.3; dK=sym(rng.normal(size=(3,3,3)))*0.1
    def build(g2):
        G=np.zeros((4,4)); G[0,0]=-1; G[1:,1:]=g0
        dG=np.zeros((4,4,4)); dG[1:,1:,1:]=dg; dG[1:,1:,0]=2*K
        dd=np.zeros((4,4,4,4)); dd[1:,1:,1:,1:]=ddg; dd[1:,1:,0,0]=g2; dd[1:,1:,0,1:]=2*dK; dd[1:,1:,1:,0]=2*dK
        R=ricci(G,dG,dd); S=np.einsum('ab,ab',np.linalg.inv(G),R); return G,R-0.5*S*G
    G,E0=build(np.zeros((3,3))); mu=E0[0,0]; J=E0[0,1:]; gi=np.linalg.inv(g0)
    if mu<=1.05*np.sqrt(J@gi@J):   # shift mu by adding a curvature term: add to ddg a conformal piece
        s=1.5*np.sqrt(J@gi@J)+0.3-mu; c=np.zeros((3,3,3,3))
        for i in range(3):
            for j in range(3): c[:,:,i,j]=-(s/ (2.0))*g0*(1/3.)*g0[i,j]   # R changes by -2*Lap(conf) 
        ddg=ddg+c; G,E0=build(np.zeros((3,3))); mu=E0[0,0]; J=E0[0,1:]
    if mu<=1.02*np.sqrt(J@gi@J): continue
    used+=1; target=np.outer(J,J)/mu; M=2*(target-E0[1:,1:])   # M = g2-(tr g2)g0
    trM=np.einsum('ij,ij',gi,M); g2=M-0.5*trM*g0      # tr M=-2 tr g2
    G,E=build(g2); w=np.concatenate([[mu],J]); res=np.abs(E-np.outer(w,w)/mu).max()
    L=np.linalg.cholesky(gi)
    for _ in range(50):
        u=rng.normal(size=3); u/=np.linalg.norm(u); v=np.concatenate([[1],L@u*rng.uniform(0,1)])
        q=-np.linalg.inv(G)@(E@v); nrm=q@G@q; mn=min(mn,q[0])
        if nrm>=0 or q[0]<=0: bad+=1
    if res>1e-9: bad+=1; print("residual",res)
print("accepted jets:",used,"of 300; violations of the strict DEC at t=0:",bad)
