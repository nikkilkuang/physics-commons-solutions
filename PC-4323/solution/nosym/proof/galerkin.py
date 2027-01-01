"""Assembly of the Galerkin matrices T[v,u] = int sum_{k',k} (E_k' v)^T X[k',k] (E_k u)  (k=0: no derivative) for polynomial coefficient functions X (typed radial tables, exact Gauss quadrature in x, exact selection rules in the angles).
Basis: real fields Re(kap fac F), F=i^im T_{c,j}(x) e^{i c t}, orthonormal in L^2(S^3) (measure of mass 1)."""
import time; from fballs import *; import numba as nb
r2=np.sqrt(2.0)
MAIN=[('h33',0,(0,),0,0),('hs',0,(1,),0,0),('phi',0,(6,),0,0),('a3',0,(9,),1,0),('q',0,(10,),1,1),('h3',1,(4,5),0,0),('hW',2,(2,3),0,0),('a',1,(7,8),1,0)]
KILL={0:[('X3',0,(2,),0,0),('X',1,(0,1),0,0)],1:[('X3',0,(2,),0,1),('X',1,(0,1),0,1)]}      # vector fields: im=0 / im=1
class UB:
    """basis of polynomial fields of degree <= n"""
    def __init__(s,types,n,nc):
        s.types,s.n,s.nc=types,n,nc; s.blk=[]; k=0; lv=[]; ty=[]; s.T=[]
        for it,(nm,q,cs,p,im) in enumerate(types):
            T=Typ(q,p,n); s.T.append(T); B=[]
            for i in range(T.nc):
                c=(int(T.al[i]),int(T.be[i]))
                if q==0 and (c<(0,0) or (c==(0,0) and im==1)): continue
                nl=int(T.nl[i]); B.append((i,c[0],c[1],nl,k,r2 if (q==0 and c!=(0,0)) else 1.0)); k+=nl; lv+=[int(T.L0[i])+2*j for j in range(nl)]; ty+=[it]*nl
            s.blk.append(B)
        s.N=k; s.lv=np.array(lv); s.ty=np.array(ty)
    def kap(s,it):
        cs=s.types[it][2]; v=np.zeros(s.nc,complex); v[cs[0]]=1
        if len(cs)==2: v[cs[1]]=1j
        return v
    def tables(s,G,it):
        """(blocks, 4 slots, Nx, Jmax): radial functions of F, WF, BF, E3F (the last three belong to im+1), including fac"""
        T=s.T[it]; B=s.blk[it]; J=max([b[3] for b in B]+[1]); G.tables(s.n); o=np.zeros((len(B),4,G.Nx,J))
        for r,(i,al,be,nl,k,fac) in enumerate(B):
            m,n=int(T.m[i]),int(T.nn[i]); o[r,0,:,:nl]=fac*G.T[abs(m),abs(n)][:nl].T; o[r,3,:,:nl]=(m+n)*o[r,0,:,:nl]; L=T.deg[i,:nl].astype(float); kk=(m+n)/2
            for slot,dq,sg,f in ((1,1,-1. if m>0 else 1.,(L/2+kk)*(L/2-kk+1)),(2,-1,-1. if m>=0 else 1.,(L/2-kk)*(L/2+kk+1))):
                q=T.q+dq; mm,nn=2*al-q,2*be-al-q; d=(abs(mm)+abs(nn)-int(T.L0[i]))//2; f=2*sg*np.sqrt(np.maximum(f,0)); tab=G.T.get((abs(mm),abs(nn)))
                for j in range(nl):
                    if j-d>=0 and f[j]!=0: o[r,slot,:,j]=fac*f[j]*tab[j-d]
                    else: assert f[j]==0
        return o
Zs=np.zeros((4,4),complex); Zs[0,0]=1; Zs[1,1]=.5; Zs[1,2]=.5j; Zs[2,1]=.5; Zs[2,2]=-.5j; Zs[3,3]=1       # slot -> derivative index
@nb.njit(parallel=True,cache=True,fastmath=False)
def _blocks(Tv,cv,nv,kv,Tu,cu,nu,ku,w,ent,val,RX,A0,B0,out,n1v,n1u,frob):
    """ent[e]=(slot v, slot u, sign, field, conj); val[e]; RX[field, al+A0, be+B0, N]. If out has size 0: only the weighted square sum (frob)"""
    nb_=Tu.shape[0]; Nx=Tu.shape[2]; na=RX.shape[1]; nbe=RX.shape[2]; store=out.shape[0]>0
    for b in nb.prange(nb_):
        L=nu[b]; g=np.empty((4,4,Nx)); has=np.zeros((4,4),np.bool_); A=np.empty((Nx,L)); s2=0.0
        for r in range(Tv.shape[0]):
            has[:]=False; anyh=False
            for e in range(ent.shape[0]):
                sg=ent[e,2]; a=cv[r,0]+sg*cu[b,0]; c=cv[r,1]+sg*cu[b,1]
                if ent[e,4]==0: a=-a; c=-c
                i=a+A0; j=c+B0
                if i<0 or j<0 or i>=na or j>=nbe: continue
                R=RX[ent[e,3],i,j]; s,t=ent[e,0],ent[e,1]
                if not has[s,t]:
                    has[s,t]=True; anyh=True
                    for N in range(Nx): g[s,t,N]=0.
                x=val[e]
                for N in range(Nx): g[s,t,N]+=x*R[N]
            if not anyh: continue
            P=np.zeros((nv[r],L))
            for s in range(4):
                h=False
                for t in range(4):
                    if has[s,t]:
                        if not h: A[:]=0.; h=True
                        for N in range(Nx):
                            x=g[s,t,N]
                            if x!=0.:
                                for l in range(L): A[N,l]+=x*Tu[b,t,N,l]
                if h:
                    for N in range(Nx):
                        for lp in range(nv[r]):
                            x=w[N]*Tv[r,s,N,lp]
                            for l in range(L): P[lp,l]+=x*A[N,l]
            if store:
                for lp in range(nv[r]):
                    for l in range(L): out[kv[r]+lp,ku[b]+l]+=P[lp,l]
            else:
                for lp in range(nv[r]):
                    for l in range(L): s2+=(P[lp,l]*n1v[kv[r]+lp]*n1u[ku[b]+l])**2
        frob[b]+=s2
def assemble(Bv,Bu,X,C,say=lambda *a:None,absolute=False):
    """X: dict name -> FB (polynomial parts are used), C: dict name -> list of matrices (4 nc x 4 nc) for every component.
    absolute=True: returns the Frobenius norm of the matrix of absolute sums divided by the H^1 weights sqrt(l(l+2)+1) of v and u."""
    DX=max(F.n for F in X.values()); G=CGrid.quad(Bv.n+Bu.n+DX); G=CGrid(G.Nx,1,1,gauss=True,nmax=max(Bv.n,Bu.n,DX)); parts=[]; A0=B0=0
    for nm,F in X.items():
        for (q,cs,im),T,v in zip(F.parts,F.T,F.v): parts.append((nm,F,q,cs,im,T,v)); A0=max(A0,abs(T.al).max()); B0=max(B0,abs(T.be).max())
    RX=np.zeros((len(parts),2*A0+1,2*B0+1,G.Nx)); supR=0.
    for r,(nm,F,q,cs,im,T,v) in enumerate(parts):
        for c in range(T.nc):
            nl=T.nl[c]; t=G.T[abs(int(T.m[c])),abs(int(T.nn[c]))][:nl]; RX[r,T.al[c]+A0,T.be[c]+B0]=(np.abs(v[c,:nl])@np.abs(t)) if absolute else v[c,:nl]@t
    nmv,nmu=[1/np.sqrt(B.lv*(B.lv+2.)+1) for B in (Bv,Bu)]; out=np.zeros((0,0)) if absolute else np.zeros((Bv.N,Bu.N)); fr=0.; nent=0
    tv=[Bv.tables(G,i) for i in range(len(Bv.types))]; tu=tv if Bu is Bv else [Bu.tables(G,i) for i in range(len(Bu.types))]; f=np.abs if absolute else (lambda x:x); say('tables',G.Nx,'x-nodes; fields',len(parts))
    for i in range(len(Bv.types)):
        bv=Bv.blk[i]; zv=np.einsum('sk,c->skc',Zs,Bv.kap(i)).reshape(4,-1); imv=np.array([Bv.types[i][4]]+[Bv.types[i][4]+1]*3)
        for k in range(len(Bu.types)):
            bu=Bu.blk[k]; zu=np.einsum('sk,c->skc',Zs,Bu.kap(k)).reshape(4,-1); imu=np.array([Bu.types[k][4]]+[Bu.types[k][4]+1]*3); ent=[]; val=[]
            for r,(nm,F,q,cs,im,T,v) in enumerate(parts):
                c1=C[nm][cs[0]]; opts=[(0,c1,im)] if len(cs)==1 else [(0,.5*(c1+1j*C[nm][cs[1]]),im),(1,.5*(c1-1j*C[nm][cs[1]]),-im)]
                for conj,cm,ip in opts:
                    for sg in (1,-1):
                        M=zv@cm@(zu if sg==1 else np.conj(zu)).T; Ma=np.abs(zv)@np.abs(cm)@np.abs(zu).T
                        for s in range(4):
                            for t in range(4):
                                if Ma[s,t]<1e-14: continue      # exact zeros (computed values < 1e-16; the smallest non-zero entry is 0.06)
                                x=.5*M[s,t]*(1j)**((imv[s]+sg*imu[t]+ip)%4)
                                if absolute: ent.append((s,t,sg,r,conj)); val.append(.5*Ma[s,t])
                                elif abs(x.real)>1e-14: ent.append((s,t,sg,r,conj)); val.append(x.real)
            if not ent: continue
            nent=max(nent,len(ent)); fb_=np.zeros(len(bu)); _blocks(f(tv[i]),np.array([(b[1],b[2]) for b in bv]),np.array([b[3] for b in bv]),np.array([b[4] for b in bv]),f(tu[k]),np.array([(b[1],b[2]) for b in bu]),np.array([b[3] for b in bu]),np.array([b[4] for b in bu]),G.w,np.array(ent),np.array(val),RX,A0,B0,out,nmv,nmu,fb_); fr+=fb_.sum()
    say('assembled',(Bv.N,Bu.N),'max number of terms',nent); info=dict(Nx=G.Nx,terms=nent,J=DX//2+1)
    return (fr**.5,info) if absolute else out
if __name__=='__main__':
    B=UB(MAIN,36,11); print(B.N); B=UB(MAIN,60,11); print(B.N)
