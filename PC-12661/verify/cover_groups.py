"""(Module, written by an AI reviewer of Part II.)  Extended groups Gt = F_{r0} * (Z_2)^{*Ns}: inversions tau_i in half circles (mirrors = sigma_i) and
pairings h_k of half circles (handles / further boundary circles of the axis).  O = H/Gt.
Matrices of det +1 act by w->Mw, det -1 by w->M conj(w).  y(gw)=y/|cw+d|^2 in both cases."""
import os
os.environ.setdefault("OMP_NUM_THREADS","1")
import numpy as np
from numba import njit

def inversion(a,r): return np.array([[a,r*r-a*a],[1.0,-a]])/r
def pairing(a1,r1,a2,r2,twist=1.0):
    s=np.sqrt(r1*r2); P=np.array([[a2,-a2*a1-r1*r2],[1.0,-a1]])/s
    # twist: hyperbolic element preserving the circle |w-a1|=r1 (applied first), fixed points a1-r1,a1+r1
    if twist!=1.0:
        p,q=a1-r1,a1+r1; A=np.array([[1.0,-p],[1.0,-q]])/np.sqrt(abs(p-q))
        # A maps p->0,q->inf ; det = p-q <0 sign irrelevant (conjugation)
        D=np.diag([np.sqrt(twist),1/np.sqrt(twist)]); T=np.linalg.inv(A)@D@A; P=P@T
    return P

def enumerate_group(mirrors,pairs,eps,maxlen=60,cap=400000):
    gens=[];inv=[]
    for (a,r) in mirrors: gens.append(inversion(a,r)); inv.append(len(gens)-1)
    for (c1,c2,tw) in pairs:
        P=pairing(*c1,*c2,tw); i=len(gens); gens+= [P,np.linalg.inv(P)]; inv+=[i+1,i]
    gens=np.array(gens); inv=np.array(inv); n=len(gens)
    M=[np.eye(2)[None]]; W=[np.array([-1])]; tot=1; tail=0.0
    cur=np.eye(2)[None]; last=np.array([-1])
    for L in range(maxlen):
        nm=[];nl=[]
        for i in range(n):
            # new element = g_i * cur (left multiplication): then row (c,d) of product acts on w: y(g w)
            ok=(last!=inv[i])
            if ok.any(): nm.append(cur[ok]@gens[i]); nl.append(np.full(ok.sum(),i))
        if not nm: break
        cur=np.concatenate(nm); last=np.concatenate(nl)
        # we use e=g inf , kappa=1/c^2 for g in cur; store inverse action later (group closed under inverse)
        k=1/cur[:,1,0]**2; keep=k>eps; tail+=k[~keep].sum()
        cur=cur[keep]; last=last[keep]
        if len(cur)==0: break
        M.append(cur); tot+=len(cur)
        if tot>cap: print("cap reached",tot); break
    M=np.concatenate(M)
    e=np.where(np.abs(M[:,1,0])>0, M[:,0,0]/np.where(M[:,1,0]==0,1,M[:,1,0]), np.inf); 
    c=M[:,1,0]
    kap=np.where(c==0,np.inf,1/np.where(c==0,1,c)**2)
    return M,e[1:],kap[1:],tail   # first entry is the identity (e=inf)

@njit
def sums(e,k,w):
    """s = rhobar/y, zp = Zbar', A,B for the stable formula, dz = Zbar''"""
    n=w.shape[0]; s=np.ones(n); zp=np.ones(n,np.complex128); A=np.zeros(n); B=np.zeros(n); dz=np.zeros(n,np.complex128)
    for i in range(n):
        x=w[i].real;y=w[i].imag
        for m in range(e.shape[0]):
            u=w[i]-e[m]; a2=u.real*u.real+u.imag*u.imag; km=k[m]
            s[i]+=km/a2; iu2=1/(u*u); zp[i]+=km*iu2; dz[i]+=-2*km*iu2/u
            A[i]+=km/(a2*a2); B[i]+=km*u.real/(a2*a2)
    return s,zp,A,B,dz

class Surf:
    def __init__(S,mirrors,pairs,eps=1e-9):
        S.mirrors=mirrors; S.pairs=pairs
        S.M,S.e,S.k,S.tail=enumerate_group(mirrors,pairs,eps)
        S.discs=list(mirrors)+[c for p in pairs for c in p[:2]]
        S.Nstar=len(mirrors)+2*len(pairs); S.ctol=max(1e-6,3*S.tail)
    def all(S,w):
        w=np.asarray(w,complex); r=sums(S.e,S.k,w.ravel()); return [t.reshape(w.shape) for t in r]
    def rho(S,w): return w.imag*S.all(w)[0]
    def h(S,x):
        out=np.zeros_like(x)
        for a,r in S.discs: out=np.maximum(out,np.sqrt(np.maximum(r*r-(x-a)**2,0)))
        return out
    def inside(S,w,tol=1e-9):
        ok=np.ones(w.shape,bool)
        for a,r in S.discs: ok&=(abs(w-a)>=r-tol)
        return ok
    def quad(S,F,nx=30,ny=40,Lx=3.0,sub=1):
        """integral of F(w) over the fundamental domain Q"""
        gx,wx=np.polynomial.legendre.leggauss(nx); gy,wy=np.polynomial.legendre.leggauss(ny)
        holes=sorted(S.discs); xs=[];ws=[]
        def seg(a,b,m):
            # endpoints a,b touch discs: use sin map to resolve
            ed=np.linspace(-np.pi/2,np.pi/2,m+1)
            for u,v in zip(ed[:-1],ed[1:]):
                p=0.5*(u+v)+0.5*(v-u)*gx; xs.append(0.5*(a+b)+0.5*(b-a)*np.sin(p)); ws.append(0.5*(v-u)*wx*0.5*(b-a)*np.cos(p))
        for a,r in holes: seg(a-r,a+r,sub+1)
        for (a,r),(a2,r2) in zip(holes[:-1],holes[1:]): seg(a+r,a2-r2,sub)
        left=holes[0][0]-holes[0][1]; right=holes[-1][0]+holes[-1][1]
        # exterior: x = right + Lx*t^2/(1-t)
        t=0.5*(gx+1); wt=0.5*wx; g=Lx*t*t/(1-t); dg=Lx*(2*t*(1-t)+t*t)/(1-t)**2
        xs.append(right+g); ws.append(wt*dg); xs.append(left-g); ws.append(wt*dg)
        x=np.concatenate(xs); wX=np.concatenate(ws); h=S.h(x)
        xm=0.5*(left+right); sc=(0.5+0.5*np.abs(x-xm))[:,None]
        tau=0.5*(gy+1); wta=0.5*wy
        Y=h[:,None]+sc*(tau/(1-tau))[None,:]; WY=sc*(wta/(1-tau)**2)[None,:]
        return (wX[:,None]*WY*F(x[:,None]+1j*Y)).sum()
    def dens(S,w):
        s,zp,A,B,_=S.all(w); return w.imag/s*(2*A*(s+zp.real)-4*B*B)
    def crit(S,n=70,m=50):
        a=min(c-r for c,r in S.discs)-1.5; b=max(c+r for c,r in S.discs)+1.5
        X,Y=np.meshgrid(np.linspace(a,b,n),np.geomspace(0.01,3,m)); w=(X+1j*Y).ravel(); w=w[S.inside(w)]
        # add points on the circles
        for c,r in S.discs: w=np.concatenate([w,c+r*np.exp(1j*np.linspace(0.02,np.pi-0.02,60))*1.0001])
        for it in range(60):
            _,zp,_,_,dz=S.all(w); st=zp/dz; st=np.where(abs(st)>0.2,0.2*st/abs(st),st); w=w-st
            w=np.where(w.imag<1e-4,w.real+1e-4j,w)
        zp=S.all(w)[1]; good=(abs(zp)<1e-9)&S.inside(w,S.ctol)
        out=[]
        for z in w[good]:
            if all(abs(z-u)>1e-6 for u in out): out.append(z)
        return np.array(out)
    def classify(S,zs):
        """returns list (w, type) with type 'y' on a mirror, 'x' interior; removes duplicates on paired circles"""
        res=[]
        for z in zs:
            ty='x'
            for a,r in S.mirrors:
                if abs(abs(z-a)-r)<S.ctol: ty='y'
            res.append((z,ty))
        return res
    def J(S):
        r=np.sqrt(S.k); I=sorted(zip(S.e-r,S.e+r)); comp=[]
        for u,v in I:
            if comp and u<=comp[-1][1]+1e-13: comp[-1][1]=max(comp[-1][1],v)
            else: comp.append([u,v])
        return comp
    def upper_arcs(S):
        """arcs of the graph of u over J: list of indices of circles contributing, in order, and number of corners"""
        comp=S.J(); r=np.sqrt(S.k); o=np.argsort(-r); e=S.e[o]; rr=r[o]
        arcs=0; corners=0; lens=0
        for (a,b) in comp:
            x=a+1e-12*(1+abs(a)); 
            # walk: at current x find circle with maximal height just right of x, follow it to its next crossing
            cur=None; pos=a; cnt=0
            while True:
                # among circles with e-r<=pos+tiny and e+r>pos choose the maximal f=k-(x-e)^2 at pos+delta
                d=1e-10*(1+abs(pos)); f=rr**2-(pos+d-e)**2; j=int(np.argmax(f)); 
                if f[j]<=0: break
                cnt+=1
                # next crossing with others: k_j-(x-e_j)^2 = k_i-(x-e_i)^2 -> linear
                de=e-e[j]; num=(rr[j]**2-rr**2)+(e**2-e[j]**2)
                with np.errstate(divide='ignore',invalid='ignore'): xc=num/(2*de)
                cand=xc[(de>0)&(xc>pos+2*d)]   # circles centred to the right take over
                nx=min(cand.min() if len(cand) else np.inf, e[j]+rr[j])
                pos=nx
                if pos>=b-1e-9*(1+abs(b)): break
                if cnt>10000: raise RuntimeError
            arcs+=cnt; corners+=cnt-1
        return len(comp),arcs,corners
