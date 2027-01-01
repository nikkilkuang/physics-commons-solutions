"""Independent implementation (no code shared with the certification programs except the evaluation of polynomials) of the nonlinear map (15.6) with the weights (15.9), in the left-invariant frame E_a, [E_a,E_b]=-2 eps_abc E_c.
Jets: a tensor with components f (…,P) carries f, E_a f (3,…,P), E_a E_b f (3,3,…,P)."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
import numpy as np
from fballs import FB,CGrid,chunks,tens
from coef_fields import load
from galerkin import UB
es=lambda s,*a: np.einsum(s,*a,optimize=True); eps=np.zeros((3,3,3))
for a,b,c in ((0,1,2),(1,2,0),(2,0,1)): eps[a,b,c]=1; eps[b,a,c]=-1
SC=-2*eps; OR=-1; I3=np.eye(3)
class J:
    """jet of order 2 (or 1: dd=None)"""
    def __init__(s,f,d,dd=None): s.f,s.d,s.dd=f,d,dd
    def __add__(s,o): return J(s.f+o.f,s.d+o.d,s.dd+o.dd) if isinstance(o,J) else J(s.f+o,s.d,s.dd)
    __radd__=__add__
    def __neg__(s): return J(-s.f,-s.d,-s.dd)
    def __sub__(s,o): return s+(-o) if isinstance(o,J) else s+(-o)
    def __mul__(s,o):
        if isinstance(o,J): return mul('...,...->...',s,o)
        return J(s.f*o,s.d*o,s.dd*o)
    __rmul__=__mul__
def mul(sub,a,b):
    """bilinear contraction of two jets, sub like 'ij,jk->ik' (the point index is appended)"""
    if '...' in sub: f=lambda x,y,p,q: es(p+'...,'+q+'...->'+p+q+'...',x,y); g=es('a...,b...->ab...',b.d,a.d); return J(a.f*b.f,a.d*b.f[None]+a.f[None]*b.d,a.dd*b.f[None,None]+es('a...,b...->ab...',a.d,b.d)+es('b...,a...->ab...',a.d,b.d)+a.f[None,None]*b.dd)
    l,r=sub.split('->'); u,v=l.split(','); e=lambda p,q,x,y,o: es(p+u+'N,'+q+v+'N->'+o+r+'N',x,y)
    return J(e('','',a.f,b.f,''),e('y','',a.d,b.f,'y')+e('','y',a.f,b.d,'y'),e('yz','',a.dd,b.f,'yz')+e('y','z',a.d,b.d,'yz')+e('z','y',a.d,b.d,'yz')+e('','yz',a.f,b.dd,'yz'))
def fun(a,f0,f1,f2):
    """function of a scalar jet: values of f, f', f'' """
    return J(f0,f1*a.d,f2*a.d[:,None]*a.d[None]+f1*a.dd)
def tr(a,sub): return J(es(sub.replace('->','N->')+'N',a.f),es('y'+sub.replace('->','N->y')+'N',a.d),es('yz'+sub.replace('->','N->yz')+'N',a.dd))
def det3(Y): c=cof(Y); return tr(mul('ij,ij->ij',Y,c),'ij->')*(1/3.)
def cof(Y): c=mul('ia,jb->iajb',Y,Y); f=lambda x,p: .5*es('ijk,abc,'+p+'jbkcN->'+p+'iaN',eps,eps,x); return J(f(c.f,''),f(c.d,'y'),f(c.dd,'yz'))
def inv(Y): d=det3(Y); c=cof(Y); i=fun(d,1/d.f,-1/d.f**2,2/d.f**3); return mul('...,...->...',J(np.broadcast_to(i.f,c.f.shape),np.broadcast_to(i.d[:,None,None],c.d.shape),np.broadcast_to(i.dd[:,:,None,None],c.dd.shape)),J(np.swapaxes(c.f,0,1),np.swapaxes(c.d,1,2),np.swapaxes(c.dd,2,3))),d
def scal(s,a):
    """scalar jet times tensor jet"""
    k=a.f.ndim-1; e=lambda x,n: x.reshape(x.shape[:n]+(1,)*k+x.shape[n:]); return mul('...,...->...',J(np.broadcast_to(e(s.f,0),a.f.shape),np.broadcast_to(e(s.d,1),a.d.shape),np.broadcast_to(e(s.dd,2),a.dd.shape)),a)
def jet(F,G,ix,n=None):
    V,_=F.vals(G,ix,2); t=[tens(F.kind,np.moveaxis(v,j,0)) for j,v in enumerate(V)]; t=[x.reshape(x.shape[:-3]+(-1,)) for x in t]
    if F.kind=='S': return J(*t)
    k={'V':1,'V6':1}.get(F.kind,2); return J(t[0],np.moveaxis(t[1],k,0),np.moveaxis(t[2],(k,k+1),(0,1)))
def connection(g):
    """Gamma^c_ab (first index c) with first derivatives, inverse metric, determinant"""
    gi,dt=inv(g); T=lambda dg,g0,p: .5*(es(p+'abcN->'+p+'cabN',dg)+es(p+'bacN->'+p+'cabN',dg)-es(p+'cabN->'+p+'cabN',dg)+es('abd,'+p+'dcN->'+p+'cabN',SC,g0)-es('bcd,'+p+'daN->'+p+'cabN',SC,g0)+es('cad,'+p+'dbN->'+p+'cabN',SC,g0))
    L=T(g.d,g.f,''); dL=T(g.dd,g.d,'y'); return es('cdN,dabN->cabN',gi.f,L),es('ycdN,dabN->ycabN',gi.d,L)+es('cdN,ydabN->ycabN',gi.f,dL),gi,dt
def nonlinear(g,ph,A,q,bg):
    """E1 (E_a,E_b), E2, E3 (E_a), E4 of (15.6) for jets g_ab, phi, A_a, q; bg: jets of ghat, phihat"""
    G,dG,gi,dt=connection(g); Gh,dGh,gih,_=bg['conn']; z=np.exp(-ph.f); z2=z*z
    Ric=es('aabdN->bdN',dG)-es('baadN->bdN',dG)+es('aaeN,ebdN->bdN',G,G)-es('abeN,eadN->bdN',G,G)-es('abe,aedN->bdN',SC,G)
    C=G-Gh; dC=dG-dGh; f=ph.f-bg['ph'].f; df=ph.d-bg['ph'].d; pd,pdd=bg['ph'].d,bg['ph'].dd
    V=es('abN,cabN->cN',gi.f,C)-3*f*es('cdN,dN->cN',gih.f,pd); dV=es('yabN,cabN->ycN',gi.d,C)+es('abN,ycabN->ycN',gi.f,dC)-3*(df[:,None]*es('cdN,dN->cN',gih.f,pd)[None]+f*(es('ycdN,dN->ycN',gih.d,pd)+es('cdN,ydN->ycN',gih.f,pdd)))
    nV=dV+es('cadN,dN->acN',G,V); nl=es('acN,cbN->abN',nV,g.f); A2=es('abN,aN,bN->N',gi.f,A.f,A.f); V1=2*z**3-1.5*z**4
    E1=Ric-.5*(nl+np.swapaxes(nl,0,1))-(1.5*ph.d[:,None]*ph.d[None]+V1*g.f-6*z2*A.f[:,None]*A.f[None])
    hs=ph.dd-es('cabN,cN->abN',G,ph.d); E2=-.5*(es('abN,abN->N',gi.f,hs)+es('cN,cN->N',V,ph.d)-(-2*z**3+2*z**4+4*z2*A2))
    F=A.d-np.swapaxes(A.d,0,1)-es('abc,cN->abN',SC,A.f); E3=OR*es('cdN,dN->cN',g.f,.5*es('dab,abN->dN',eps,F))/np.sqrt(dt.f)-2*z2*A.f+q.d
    nA=A.d-es('cabN,cN->abN',G,A.f); E4=-(es('abN,abN->N',gi.f,nA)-2*es('abN,aN,bN->N',gi.f,ph.d,A.f)); return E1,E2,E3,E4
class Point:
    """approximate solution at the nodes ix of a grid: jets, weights, frame"""
    def __init__(s,D,G,ix):
        s.Y=jet(D['Y'],G,ix); s.z=jet(D['z'],G,ix); s.A=jet(D['A'],G,ix); s.s=jet(D['s'],G,ix); s.R,s.d=inv(s.Y); s.g=mul('ia,ib->ab',s.R,s.R); z=s.z; s.ph=fun(z,-np.log(z.f),-1/z.f,1/z.f**2); s.bg=dict(conn=connection(s.g),ph=s.ph)
        r=np.sqrt(s.d.f); s.rd=fun(s.d,r,.5/r,-.25/r**3); s.sh=s.s*s.rd; w=fun(z,z.f**-3,-3*z.f**-4,12*z.f**-5); si=fun(s.s,1/s.s.f,-1/s.s.f**2,2/s.s.f**3); s.s1=8*(w*si*s.rd); s.w2=s.s.f/r; s.r1=s.s.f**2*z.f**3/r/8; P=s.z.f.shape; s.zero=J(np.zeros(P),np.zeros((3,)+P),np.zeros((3,3)+P))
    def fields(s,u):
        """h_ab, f, a_a, q in the frame E_a from the weighted unknown u=(h~ (ij), f~, a~ (i), q~) (jets)"""
        h=mul('ia,ib->ab',s.R,mul('ij,jb->ib',scal(s.sh,u[0]),s.R)); return h,.25*(s.sh*u[1]),mul('ia,i->a',s.R,scal(s.s1,u[2])),s.s1*u[3]
    def rows(s,h,f,a,q):
        """weighted rows (w2 E1 (ij), 4 w2 E2, rho1 E3 (i), rho1 E4), components in the frame e_i"""
        E1,E2,E3,E4=nonlinear(s.g+h,s.ph+f,s.A+a,q,s.bg); Y=s.Y.f; return s.w2*es('iaN,abN,jbN->ijN',Y,E1,Y),4*s.w2*E2,s.r1*es('iaN,aN->iN',Y,E3),s.r1*E4
    def derivative(s,u,k=1e-30):
        c=lambda x: J(1j*k*x.f,1j*k*x.d,1j*k*x.dd); return [r.imag/k for r in s.rows(*map(c,s.fields(u)))]
def random_fields(B,x):
    """vector in the basis UB(MAIN) -> polynomial fields (h~,f~,a~,q~)"""
    n=B.n; H,f,a,q=FB('M6',0,0,n),FB('S',0,0,n),FB('V',1,1,n),FB('S',1,1,n); where=dict(h33=(H,0),hs=(H,1),hW=(H,2),h3=(H,3),phi=(f,0),a=(a,0),a3=(a,1),q=(q,0))
    fill(B,x,where); return H,f,a,q
def fill(B,x,where):
    for it,(nm,qq,cs,p,im) in enumerate(B.types):
        F,part=where[nm]; T=F.T[part]; v=F.v[part]; assert T.q==qq and F.parts[part][2]==im
        for (i,al,be,nl,k,fac) in B.blk[it]:
            if qq==0 and (al,be)!=(0,0): j=T.idx[-al,-be]; v[i,:nl]+=fac/2*x[k:k+nl]; v[j,:nl]+=(-1)**im*fac/2*x[k:k+nl]
            else: v[i,:nl]+=x[k:k+nl]
