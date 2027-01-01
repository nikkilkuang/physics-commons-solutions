"""Data (Y,z,A) of an approximate horizon as polynomials on S^3: Y=g^{-1/2} (symmetric matrix in the frame E_a), z=1/Gamma, A (components in the frame E_a); pointwise geometry on a grid."""
from s3 import *
import ops; from ops import BT,eps,cs,OR,r2,es
from nonlin import einstein
from u1solver import conn
# typed parts of a symmetric tensor S=sum_k s_k BT[k]: s0: q=0 ; s1: q=0 ; (s2,s3)=(Re F,-Im F) q=2 ; (s4,s5)=(Re F,-Im F) q=1 ; vector (A1,A2)=(Re F,-Im F) q=1, A3 q=0
SYM=[(0,(0,)),(0,(1,)),(2,(2,3)),(1,(4,5))]; VEC=[(1,(0,1)),(0,(2,))]
def put(out,cs_,F):
    out[cs_[0]]+=F.real
    if len(cs_)==2: out[cs_[1]]-=F.imag
def get(vals,cs_): return vals[cs_[0]]+0j if len(cs_)==1 else vals[cs_[0]]-1j*vals[cs_[1]]
class Field:
    """list of (type, components, im) with coefficients"""
    def __init__(s,parts,p,n,ncomp,im=0,v=None):
        s.parts,s.p,s.n,s.nc,s.im=parts,p,n,ncomp,im; s.T=[Typ(q,p,n) for q,c in parts]; s.v=v if v is not None else [np.zeros((T.nc,T.J)) for T in s.T]
    def fit(s,G,vals,add=False):
        """projection of the node values (ncomp,)+G.shape"""
        for k,(q,c) in enumerate(s.parts): s.v[k]=G.ana(s.T[k],get(vals,c),s.im,s.v[k] if add else None)
        return s
    def jets(s,G,order=2):
        """values (nc,...), first derivatives (3,nc,...), second (3,3,nc,...) : E_a, E_a E_b in the rotated frame"""
        o0=np.zeros((s.nc,)+G.shape); o1=np.zeros((3,s.nc)+G.shape); o2=np.zeros((3,3,s.nc)+G.shape) if order>1 else None
        for (q,c),T,v in zip(s.parts,s.T,s.v):
            put(o0,c,G.syn(T,v,s.im))
            if order<1: continue
            D={'W':dW(T,v),'B':dB(T,v),'3':d3(T,v)}; V={k:G.syn(U,u,1)*(1j if s.im else 1) for k,(U,u) in D.items()}
            comb=lambda V:(.5*(V['W']+V['B']),.5j*(V['W']-V['B']),V['3'])
            for a,F in enumerate(comb(V)): put(o1[a],c,F)
            if order>1:
                VV={}
                for k,(U,u) in D.items():
                    for h,f in (('W',dW),('B',dB),('3',d3)): X,x=f(U,u); VV[h,k]=-G.syn(X,x,0)*(1j if s.im else 1)
                rows=[comb({h:VV[h,k] for h in 'WB3'}) for k in 'WB3']          # rows[k][a]=E_a(k f)
                for a in range(3):
                    for b,F in enumerate(comb({k:rows[i][a] for i,k in enumerate('WB3')})): put(o2[a,b],c,F)
        return o0,o1,o2
    def emb(s,n):
        o=Field(s.parts,s.p,n,s.nc,s.im); o.v=[embed(T,v,n)[1] for T,v in zip(s.T,s.v)]; return o
    def spec(s,step=4): return ' '.join('%.0e'%np.sqrt(sum((v[(T.deg>=l)&(T.deg<l+step)&T.mask]**2).sum() for T,v in zip(s.T,s.v))) for l in range(0,s.n+1,step))
    def norm(s): return np.sqrt(sum((v**2).sum() for v in s.v))
def mat(c): return np.tensordot(np.moveaxis(BT,0,2),c,axes=(2,0))       # (6,...) -> (3,3,...)
def vecs(M): return np.tensordot(BT,M,axes=((1,2),(0,1)))
class Data:
    def __init__(s,n): s.n=n; s.Y=Field(SYM,0,n,6); s.z=Field([(0,(0,))],0,n,1); s.A=Field(VEC,1,n,3)
    def fit(s,G,Y,z,A): s.Y.fit(G,vecs(Y)); s.z.fit(G,z[None]); s.A.fit(G,A); return s
    def save(s,f,**k): np.savez(f,n=s.n,**{'%s%d'%(nm,i):v for nm in 'YzA' for i,v in enumerate(getattr(s,nm).v)},**k)
    @staticmethod
    def load(f):
        d=np.load(f); s=Data(int(d['n']))
        for nm in 'YzA': F=getattr(s,nm); F.v=[d['%s%d'%(nm,i)] for i in range(len(F.v))]
        return s
    def emb(s,n):
        o=Data(n); o.Y,o.z,o.A=s.Y.emb(n),s.z.emb(n),s.A.emb(n); return o
    def spec(s): return 'Y: %s\n z: %s\n A: %s'%(s.Y.spec(),s.z.spec(),s.A.spec())
class G2:
    """pointwise geometry (same attributes as ops.Geo) from the data; arrays flattened to (...,P)"""
    def __init__(s,D,G,second=True):
        P=G.P; y,dy,ddy=D.Y.jets(G,2 if second else 1); z,dz,ddz=D.z.jets(G,2); A,dA,_=D.A.jets(G,1); f=lambda a: a.reshape(a.shape[:-3]+(P,))
        Y=f(mat(y)); s.Y=Y; s.dY=np.array([f(mat(dy[a])) for a in range(3)]); z=f(z)[0]; dz=f(dz)[:,0]; ddz=f(ddz)[:,:,0]; s.z=z; s.dz=dz; s.ddz=ddz; s.Aa=f(A); s.dAa=f(dA)
        R=np.moveaxis(np.linalg.inv(np.moveaxis(Y,2,0)),0,2); s.R=R; s.dR=-es('abN,cbdN,deN->caeN',R,s.dY,R); s.gi=es('abN,bcN->acN',Y,Y); g=es('abN,bcN->acN',R,R); s.g=g; dg=es('caeN,ebN->cabN',s.dR,R); dg=dg+np.swapaxes(dg,1,2); s.dg=dg
        s.sg=np.linalg.det(np.moveaxis(R,2,0)); s.phi=-np.log(z); s.dph=-dz/z; hph=-ddz/z+dz[:,None]*dz[None]/z**2; s.hph=hph
        S=es('abd,dcN->abcN',cs,g); low=.5*(dg+np.swapaxes(dg,0,1)-np.moveaxis(dg,0,2)+S-es('bcaN->abcN',S)-es('acbN->abcN',S)); Gam=es('abcN,cdN->abdN',low,s.gi); s.low=low
        s.om=es('aibN,bjN->aijN',s.dY,R)+es('ibN,jcN,abcN->aijN',Y,Y,low); s.om=.5*(s.om-np.swapaxes(s.om,1,2))
        s.H=es('iaN,jbN,abN->ijN',Y,Y,hph-es('abdN,dN->abN',Gam,s.dph)); s.H=(s.H+np.swapaxes(s.H,0,1))/2; s.dp=es('iaN,aN->iN',Y,s.dph); s.A=es('iaN,aN->iN',Y,s.Aa); s.DA=es('iaN,jbN,abN->ijN',Y,Y,s.dAa-es('abdN,dN->abN',Gam,s.Aa)); s.dlsg=.5*es('abN,cabN->cN',s.gi,dg)
        s.w=None
        if second:
            ddY=np.array([[f(mat(ddy[a,b])) for b in range(3)] for a in range(3)]); dN=es('cabN,bdN->cadN',s.dY,Y); dN=dN+np.swapaxes(dN,1,2); ddN=es('ceabN,bdN->ceadN',ddY,Y)+es('cabN,ebdN->ceadN',s.dY,s.dY); ddN=ddN+np.swapaxes(ddN,2,3)
            t=es('abN,cbdN->cadN',g,dN); ddg=-es('ceadN,dbN->ceabN',es('abN,cebdN->ceadN',g,ddN),g)+es('cadN,edbN->ceabN',t,es('eadN,dbN->eabN',t,g))+es('eadN,cdbN->ceabN',t,es('cadN,dbN->cabN',t,g)); s.ddg=ddg
    def jets(s):
        P=s.sg.size; jg=np.empty((6,13,P)); 
        for i,(a,b) in enumerate(((0,0),(0,1),(0,2),(1,1),(1,2),(2,2))): jg[i,0]=s.g[a,b]; jg[i,1:4]=s.dg[:,a,b]; jg[i,4:]=s.ddg[:,:,a,b].reshape(9,P)
        jp=np.empty((13,P)); jp[0]=s.phi; jp[1:4]=s.dph; jp[4:]=s.hph.reshape(9,P); jA=np.empty((3,4,P)); jA[:,0]=s.Aa; jA[:,1:4]=np.moveaxis(s.dAa,0,1); return jg,jp,jA
    def residual(s):
        """E_ij (orthonormal frame), E_phi, E_i, E_q of the Einstein-frame system with own reference metric"""
        jg,jp,jA=s.jets(); P=s.sg.size; ref=conn(np.concatenate([0*jg[:1],jg,0*jg[:3]]))[4:6]; E,Ep,EA,Eq=einstein(jg,jp,jA,np.zeros((4,P)),ref); return es('iaN,jbN,abN->ijN',s.Y,s.Y,E),Ep,es('iaN,aN->iN',s.Y,EA),Eq
def rows(q,R,s1,sphi,t0):
    """weighted residual (11,P), with s2=s1^2, tau=t0/(z sqrt s1)"""
    E,Ep,EA,Eq=R; sh=np.sqrt(s1**2/q.sg); sa=np.sqrt(s1/q.sg); tau=t0/(q.z*np.sqrt(s1)); o=np.empty((11,q.sg.size)); o[:6]=sh*q.sg*es('mij,ijN->mN',BT,E); o[6]=sh*q.sg*sphi*Ep; o[7:10]=sa*q.sg/tau*EA; o[10]=sa*q.sg/tau*Eq; return o
