"""matrix-free application of the weighted linearised operator, conversions between the unknown vector (ops.Basis order) and typed coefficient arrays, weights."""
from data3 import *
from ops import Basis,TY,operator,add,assemble
import ops
UPARTS=[('h33',0,(0,),0,0),('hs',0,(1,),0,0),('phi',0,(6,),0,0),('a3',0,(9,),1,0),('q',0,(10,),1,1),('h3',1,(4,5),0,0),('hW',2,(2,3),0,0),('a',1,(7,8),1,0)]     # name,q,components,parity,im
WHERE={'h33':0,'hs':1,'phi':2,'a3':3,'q':4,'h3W':5,'h3B':5,'hWW':6,'hBB':6,'aW':7,'aB':7}
class Unk:
    """vector <-> typed arrays for degree n"""
    def __init__(s,n):
        s.B=Basis(n); s.n=n; s.N=s.B.n; s.T=[Typ(q,p,n) for _,q,_,p,_ in UPARTS]; B=s.B; I=[[] for _ in UPARTS]
        for it,c,(m,nn),k,nl,fac in B.blk:
            nm=TY[it][0]; w=WHERE[nm]; T=s.T[w]; bar=nm in('h3B','hBB','aB'); cc=(-c[0],-c[1]) if bar else c; r=T.idx[cc]; assert T.nl[r]==nl
            if UPARTS[w][1]==0 and c!=(0,0): I[w].append((r,k,nl,1/r2)); I[w].append((T.idx[(-c[0],-c[1])],k,nl,-1/r2 if UPARTS[w][4] else 1/r2))
            else: I[w].append((r,k,nl,1.0))
        s.I=[]
        for w in range(len(UPARTS)):
            R=[];J=[];K=[];F=[]
            for r,k,nl,f in I[w]: R+=[r]*nl; J+=range(nl); K+=range(k,k+nl); F+=[f]*nl
            s.I.append((np.array(R),np.array(J),np.array(K),np.array(F)))
    def typed(s,u):
        o=[]
        for T,(R,J,K,F) in zip(s.T,s.I): v=np.zeros((T.nc,T.J)); v[R,J]=u[K]*F; o.append(v)
        return o
    def vec(s,vs):
        u=np.zeros(s.N)
        for v,(R,J,K,F) in zip(vs,s.I): np.add.at(u,K,v[R,J]*F)        # adjoint of typed(): inner products with the orthonormal basis functions
        return u
    def values(s,G,u,deriv=True):
        """(4,11,P) values and E_a derivatives (or (1,11,P))"""
        out=np.zeros((4 if deriv else 1,11)+G.shape)
        for (nm,q,c,p,im),T,v in zip(UPARTS,s.T,s.typed(u)):
            put(out[0],c,G.syn(T,v,im))
            if deriv:
                D={'W':dW(T,v),'B':dB(T,v),'3':d3(T,v)}; V={k:G.syn(U,x,1)*(1j if im else 1) for k,(U,x) in D.items()}
                for a,F in enumerate((.5*(V['W']+V['B']),.5j*(V['W']-V['B']),V['3'])): put(out[1+a],c,F)
        return out.reshape(out.shape[0],11,-1)
    def project(s,G,Z):
        """Z (4,11,P): sum_k int (E_k t) Z[k] for all basis functions t of degree <= n"""
        Z=Z.reshape(Z.shape[0],11,*G.shape); o=[]
        for (nm,q,c,p,im),T in zip(UPARTS,s.T):
            r=G.ana(T,get(Z[0],c),im)
            if len(Z)>1:
                V=[get(Z[1+a],c)*(-1j if im else 1) for a in range(3)]; TW,TB=Typ(q+1,p,s.n),Typ(q-1,p,s.n); zW=G.ana(TW,V[0]-1j*V[1],1); zB=G.ana(TB,V[0]+1j*V[1],1); z3=G.ana(T,V[2],1)
                r=r+.5*(dW(TB,zB)[1]+dB(TW,zW)[1])+d3(T,z3)[1]
            o.append(r)
        return s.vec(o)
def weights(D,G,ds,mult=1.0):
    """polynomial s1 of degree ds with s1 Y >= 1: projection of (tr g^4)^{1/8}, scaled"""
    g=G2(D,G,second=False); s=es('abN,bcN,cdN,daN->N',g.g,g.g,g.g,g.g)**.125; F=Field([(0,(0,))],0,ds,1).fit(G,s.reshape((1,)+G.shape)); v=F.jets(G,0)[0].ravel(); ymin=np.linalg.eigvalsh(np.moveaxis(g.Y,2,0))[:,0]; f=(1/(ymin*v)).max()*mult; F.v=[f*F.v[0]]; return F,f,(v*f*ymin).max(),v*f
def coefs(q,S1,G,sphi,t0,lam):
    """S1: Field of s1; operator matrices of ops.operator with s2=s1^2, tau=t0/(z sqrt s1)"""
    s,ds,_=S1.jets(G,1); s1=s.reshape(-1); ds1=ds[:,0].reshape(3,-1); s2=s1**2; tau=t0/(q.z*np.sqrt(s1)); dlt=q.dph-.5*ds1/s1; return operator(q,s2,2*s1*ds1,s1,ds1,sphi,tau,lam,dlt=dlt)+(s1,tau)
def apply(U,G,X,u):
    v=U.values(G,u); Z=np.zeros_like(v)
    for (kp,k),x in X.items(): Z[kp]+=es('giN,iN->gN',x,v[k])
    return U.project(G,Z)
