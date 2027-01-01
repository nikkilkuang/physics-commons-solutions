"""refine a crossing: for given n, K, xi-range from a stored continuation file, recompute H_n(xi) with resolution K2, find xi* where det L_j changes sign, and analyse the null vector:
linearised DeTurck vector (zero for a physical mode), part that is pure gauge (Lie derivative of the background)"""
import os,sys,time
os.environ.setdefault('OPENBLAS_NUM_THREADS','4')
import numpy as np, pickle
from kbreak import *
from refine import remap
def solve_bg(S,u,ref,xi,tol=1e-10,it=12):
    M=None;last=np.inf
    for k in range(it):
        r=res(S,u,ref,xi); nb=np.linalg.norm(r)
        if nb<tol: break
        if M is None or nb>.1*last: M=np.linalg.inv(fast_jac(S,S.jet(u),ref,xi))
        last=nb; d=-M@r; u=u+min(1,1/np.linalg.norm(d))*d
    return u,nb
def detvec(jb,ref,P,B=18):
    """d X^c / d jet components at the nodes"""
    N=jb.shape[2]; h=1e-30; out=np.empty((len(P),3,N))
    for s in range(0,len(P),B):
        ch=P[s:s+B]; jc=np.tile(jb[:,:,None,:],(1,1,len(ch),1)).astype(complex)
        for r,(i,k) in enumerate(ch): jc[i,k,r]+=1j*h
        rr=tuple(np.tile(x[...,None,:],(1,)*(x.ndim-1)+(len(ch),1)).reshape(x.shape[:-1]+(-1,)) for x in ref); g,dg,gi,det,U,dU=conn(jc.reshape(10,13,-1)); X=np.einsum('ab...,cab...->c...',gi,U-rr[0]); out[s:s+B]=np.moveaxis(X.imag.reshape(3,len(ch),N)/h,1,0)
    return out
def field_jets(S,v,off,T,P):
    """jets (len(P),N) complex of the real-frame components of the perturbation v"""
    J={}
    for i,rf in enumerate(REAL):
        a=0
        for b,co in COMB[rf]:
            c=dict(CF)[b]; a=a+co*np.einsum('kNi,i->kN',T[c],v[off[b][0]:off[b][1]])
        J[i]=a
    return np.array([J[i][k] for i,k in P]),J
def lie(S,jb,Y,dY):
    """Lie derivative of (Gam,g_ab,A_a) along the complex vector field Y^c (frame components, 3xN) with frame derivatives dY[a][c]=E_a Y^c; frame components"""
    g=sym(jb)[:,:,0]; dg=np.moveaxis(sym(jb)[:,:,1:4],2,0); es=np.einsum
    # (L_Y g)_ab = Y g_ab + g_cb [E_a Y^c - cs_{d a}^c... ] : L_Y E_a = [Y,E_a] = -E_a(Y^c)E_c + Y^d cs_da^c E_c ; (L_Y g)(a,b)=Y(g_ab)-g([Y,E_a],E_b)-g(E_a,[Y,E_b])
    M=dY-es('dN,dac->acN',Y,cs)                       # -[Y,E_a]^c = E_aY^c - Y^d cs_da^c
    Lg=es('cN,cabN->abN',Y,dg)+es('acN,cbN->abN',M,g)+es('bcN,acN->abN',M,g)
    A=jb[7:10,0]; dA=np.moveaxis(jb[7:10,1:4],1,0); LA=es('cN,caN->aN',Y,dA)+es('acN,cN->aN',M,A); LG=es('cN,cN->N',Y,jb[0,1:4]); return LG,Lg,LA
def analyse(S,jb,ref,xi,j,K):
    PE=pointwise(S,jb,ref,xi); T,M=tables(S,j,K); L,off=Lmat(S,PE,T); L=L.real; U,s,Vt=np.linalg.svd(L); v=Vt[-1]; P=PE[0]; jv,J=field_jets(S,v,off,T,P); dX=np.einsum('kcN,kN->cN',detvec(jb,ref,P),jv)
    w=np.sqrt(S.w); vec=lambda G,g,A:np.concatenate([w*G]+[w*g[a][b] for a in range(3) for b in range(3)]+[w*A[a] for a in range(3)])
    gv=[[J[{(0,0):1,(0,1):2,(0,2):3,(1,1):4,(1,2):5,(2,2):6}[(min(a,b),max(a,b))]][0] for b in range(3)] for a in range(3)]; V=vec(J[0][0],gv,[J[7+a][0] for a in range(3)])
    # pure gauge fit: Y = Y^3 E3 + (Y^W W + Y^B Wbar) with complex expansions in the classes 0, -1(…): use the classes of 1-forms: components Y_3 (0), Y_W (1), Y_B (-1) lowered with the round metric
    cols=[]
    for c,co in ((0,[(2,1)]),(1,[(0,.5),(1,.5j)]),(-1,[(0,.5),(1,-.5j)])):
        for i in range(T[c].shape[2]):
            Y=np.zeros((3,S.N),complex); dY=np.zeros((3,3,S.N),complex)
            for a,f in co: Y[a]=f*T[c][0][:,i]; dY[:,a]=f*T[c][1:4][:,:,i]
            LG,Lg,LA=lie(S,jb,Y,dY); cols.append(vec(LG,Lg,LA))
    C=np.array(cols).T; C=np.vstack([C.real,C.imag]); b=np.concatenate([V.real,V.imag]); x,*_=np.linalg.lstsq(C,b,rcond=1e-9); rem=np.linalg.norm(b-C@x)/np.linalg.norm(b)
    return s[-3:],np.linalg.norm(w*dX)/np.linalg.norm(V),rem,np.linalg.norm(w*J[0][0])/np.linalg.norm(V),v,off,M
if __name__=='__main__':
    n,K0,K2,j=map(int,sys.argv[1:5]); D=pickle.load(open('kb_n%d_K%d.pkl'%(n,K0),'rb')); R=D['rec']; S0=Sector(n,1,K0); t0=time.time()
    cr=[i for i in range(1,len(R)) if R[i][2][j][0]!=R[i-1][2][j][0]]; print('crossings (K=%d) j=%d between'%(K0,j),[(round(R[i-1][0],4),round(R[i][0],4)) for i in cr])
    S=Sector(n,1,K2); ref=refconn(S,S.project_fields(family_vals(S,D['a']**2,1/D['a']**2)))
    for i in cr:
        lo,hi=R[i-1],R[i]; ulo=remap(S0,lo[1],S); uhi=remap(S0,hi[1],S); xl,xh=lo[0],hi[0]; ulo,r1=solve_bg(S,ulo,ref,xl); uhi,r2=solve_bg(S,uhi,ref,xh); sl=sector(S,S.jet(ulo),ref,xl,[j],K2)[j]['sign']; sh=sector(S,S.jet(uhi),ref,xh,[j],K2)[j]['sign']
        print('K=%d residual %.1e %.1e signs at the ends %+d %+d  t=%.0f'%(K2,r1,r2,sl,sh,time.time()-t0)); sys.stdout.flush()
        if sl==sh:
            for x,u in ((xl,ulo),(xh,uhi)): a=analyse(S,S.jet(u),ref,x,j,K2); print('   xi=%.5f sv %s DeT %.2e non-gauge part %.3f Gam %.2f'%(x,np.round(a[0],5),a[1],a[2],a[3]))
            continue
        for it in range(9):
            xm=(xl+xh)/2; um,rm=solve_bg(S,(ulo+uhi)/2,ref,xm); s=sector(S,S.jet(um),ref,xm,[j],K2)[j]['sign']
            if s==sl: xl,ulo=xm,um
            else: xh,uhi=xm,um
        a=analyse(S,S.jet(um),ref,xm,j,K2); print('  j=%d xi*=%.6f  smallest sv %s  |DeTurck vector of the null vector|/|v| = %.2e  fraction not pure gauge %.4f  |dGam|/|v| %.3f  t=%.0f'%(j,xm,np.array2string(a[0],precision=6),a[1],a[2],a[3],time.time()-t0)); sys.stdout.flush()
