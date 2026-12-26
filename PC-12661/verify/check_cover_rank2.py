"""Test of Proposition 12.2(a) in the form LHS=RHS below, of the counting lemma 12.3 and of the number of critical points for surfaces whose
fundamental group is free of rank 2 (pair of pants, one-holed torus), realized by Schottky groups.
rho_bar = sum over the group of the Poisson kernels of two ends (inf and e_star).
Prints LHS = int_H y |grad l|^2 dA,  RHS = 2 pi sum over lifts of critical points of y,  and
the numbers N_J, N_J* of intervals of J seen from each of the two ends.  The Euler characteristic count of
Lemma 12.3 gives N_J + N_J* <= 2(2-chi) = 6 here (these examples have no reflection that exchanges the ends;
with such a reflection N_J = N_J* <= 2-chi)."""
import numpy as np, sys
from numba import njit
from multiprocessing import Pool

@njit(fastmath=False)
def _parts(M,e,k,w):
    n=w.shape[0]; rho=np.zeros(n); Zp=np.zeros(n,np.complex128)
    for i in range(n):
        wi=w[i]; r=0.0; z=0j
        for m in range(M.shape[0]):
            q=M[m,1,0]*wi+M[m,1,1]; g=(M[m,0,0]*wi+M[m,0,1])/q; gp=1.0/(q*q)
            y=wi.imag/(q.real*q.real+q.imag*q.imag); u=g-e
            r+=y*(1.0+k/(u.real*u.real+u.imag*u.imag)); z+=gp*(1.0+k/(u*u))
        rho[i]=r; Zp[i]=z
    return rho,Zp

@njit(fastmath=False)
def _dens(M,rho,Zp,w):
    n=w.shape[0]; Q=np.zeros(n)
    for i in range(n):
        wi=w[i]; r=Zp[i]/rho[i]; s=0.0
        for m in range(M.shape[0]):
            q=M[m,1,0]*wi+M[m,1,1]; K=wi.imag/(q.real*q.real+q.imag*q.imag)
            t=r-1.0/(q*q*K); s+=K*(t.real*t.real+t.imag*t.imag)
        Q[i]=s
    return Q

def pair(a1,r1,a2,r2):
    # w -> a2 - r1 r2/(w-a1), maps exterior of D1 to interior of D2 ; det = r1 r2
    s=np.sqrt(r1*r2)
    return np.array([[a2,-a2*a1-r1*r2],[1.0,-a1]])/s

def group(gens,maxlen):
    G=[g for g in gens]+[np.linalg.inv(g) for g in gens]; n=len(gens)
    inv=[(i+n)%(2*n) for i in range(2*n)]
    els=[(np.eye(2),-1)]; layers=[els]
    for k in range(maxlen):
        new=[]
        for (m,last) in layers[-1]:
            for i in range(2*n):
                if last>=0 and i==inv[last]: continue
                new.append((m@G[i],i))
        layers.append(new)
    return [np.array([m for m,_ in L]) for L in layers]

class Surf:
    def __init__(s,discs,pairing,estar,kst,maxlen):
        s.d=discs; s.e=estar; s.k=kst
        gens=[pair(*discs[i],*discs[j]) for i,j in pairing]
        s.lay=group(gens,maxlen); s.M=np.concatenate(s.lay)
    def parts(s,w):
        """rho and Z'"""
        w=np.asarray(w,complex); r,z=_parts(s.M,s.e,s.k,w.ravel()); return r.reshape(w.shape),z.reshape(w.shape)
    def dens(s,w):
        """sum of K |grad l|^2 over the orbit of inf"""
        w=np.asarray(w,complex); r,z=_parts(s.M,s.e,s.k,w.ravel())
        return _dens(s.M,r,z,w.ravel()).reshape(w.shape)
    def h(s,x):
        out=np.zeros_like(x)
        for a,r in s.d: out=np.maximum(out,np.sqrt(np.maximum(r*r-(x-a)**2,0)))
        return out

def quadrature(S,rho0,nx,ny,Lx):
    gx,wx=np.polynomial.legendre.leggauss(nx); gy,wy=np.polynomial.legendre.leggauss(ny)
    tot=0.0
    # half disc around e_star (polar)
    rr=0.5*rho0*(gx+1); wr=0.5*rho0*wx; th=0.5*np.pi*(gy+1); wt=0.5*np.pi*wy
    R,T=np.meshgrid(rr,th,indexing='ij'); W=np.outer(wr*rr,wt)
    tot+=(W*S.dens(S.e+R*np.exp(1j*T))).sum()
    # columns
    holes=sorted([(a,r,1) for a,r in S.d]+[(S.e,rho0,1)])
    xs=[];wsx=[]
    def seg(a,b,m):   # plain GL on m pieces
        ed=np.linspace(a,b,m+1)
        for u,v in zip(ed[:-1],ed[1:]):
            xs.append(0.5*(u+v)+0.5*(v-u)*gx); wsx.append(0.5*(v-u)*wx)
    left=holes[0][0]-holes[0][1]; right=holes[-1][0]+holes[-1][1]
    for (a,r,_) in holes:
        ph=0.5*np.pi*gx; xs.append(a+r*np.sin(ph)); wsx.append(0.5*np.pi*wx*r*np.cos(ph))
    for (a,r,_),(a2,r2,_) in zip(holes[:-1],holes[1:]): seg(a+r,a2-r2,1)
    # exterior, x = right + t/(1-t)
    t=0.5*(gx+1); wtt=0.5*wx
    xs.append(right+Lx*t/(1-t)); wsx.append(Lx*wtt/(1-t)**2)
    xs.append(left-Lx*t/(1-t)); wsx.append(Lx*wtt/(1-t)**2)
    x=np.concatenate(xs); wX=np.concatenate(wsx)
    h=np.maximum(S.h(x),np.sqrt(np.maximum(rho0**2-(x-S.e)**2,0)))
    # y = h + scale*(1+|x-xm|)*tau/(1-tau), tau in (0,1)
    xm=0.5*(left+right); sc=(0.7+0.5*np.abs(x-xm))[:,None]
    tau=0.5*(gy+1); wta=0.5*wy
    Y=h[:,None]+sc*(tau/(1-tau))[None,:]; WY=sc*(wta/(1-tau)**2)[None,:]
    tot+=(wX[:,None]*WY*S.dens(x[:,None]+1j*Y)).sum()
    return tot

def critical(S):
    """zeros of Z' in the fundamental domain by Newton from a grid"""
    a=min(c-r for c,r in S.d)-2; b=max(c+r for c,r in S.d)+2
    X,Y=np.meshgrid(np.linspace(a,b,60),np.linspace(0.02,3,40)); w=(X+1j*Y).ravel()
    ok=w.imag>S.h(w.real); w=w[ok]
    for it in range(40):
        eps=1e-5; f=S.parts(w)[1]; fp=(S.parts(w+eps)[1]-S.parts(w-eps)[1])/(2*eps)
        st=f/fp; st=np.where(abs(st)>0.3,0.3*st/abs(st),st); w=w-st
        w=np.where(w.imag<1e-3,w.real+1e-3j,w)
    f=abs(S.parts(w)[1]); good=(f<1e-9)&(w.imag>S.h(w.real)-1e-9)
    out=[]
    for z in w[good]:
        if all(abs(z-u)>1e-6 for u in out): out.append(z)
    return np.array(out)

def countJ(S,end=0):
    """components of J, seen from the end inf (end=0) or e_star (end=1)"""
    sk=np.sqrt(S.k); iv=[]
    P=np.array([[0.0,-S.k],[1.0,-S.e]])/sk            # w -> -k/(w-e*), Im = kernel of e*
    B=np.eye(2) if end==0 else np.linalg.inv(P)
    for m in S.M:
        for K in (m@B, P@m@B):                        # kernels Im(m w), Im(P m w) in the coordinate of the end
            c,d=K[1]
            if abs(c)>1e-9: iv.append((-d/c,1/abs(c)))
    I=sorted((e-r,e+r) for e,r in iv); n=0; stop=-np.inf; L=0
    for u,v in I:
        if u>stop+1e-12: n+=1; L+=v-u; stop=v
        elif v>stop: L+=v-stop; stop=v
    return n,L

cases=[("pair of pants",[(-3.0,0.7),(-1.2,0.6),(1.4,0.65),(3.1,0.6)],[(0,1),(2,3)],0.1,0.8),
       ("pair of pants, ends on different circles",[(-3.0,0.7),(-1.0,0.6),(1.4,0.65),(3.1,0.6)],[(0,1),(2,3)],-2.0,0.05),
       ("one-holed torus",[(-3.0,0.7),(-1.2,0.6),(1.4,0.65),(3.1,0.6)],[(0,2),(1,3)],0.1,0.8),
       ("one-holed torus, small kappa",[(-3.0,0.8),(-1.2,0.8),(1.4,0.9),(3.4,0.7)],[(0,2),(1,3)],0.1,0.03)]

def run(i):
    name,discs,pairing,e,k=cases[i]
    ln=6 if i!=3 else 7
    S=Surf(discs,pairing,e,k,ln)
    dist=min(abs(e-a)-r for a,r in discs); rho0=0.8*dist
    L1=quadrature(S,rho0,36,36,3.0)
    L2=quadrature(S,rho0,48,48,3.0) if i==0 else None
    zc=critical(S)
    rhs=0.0
    for (a,b),(c,d) in S.M: rhs+=(zc.imag/abs(c*zc+d)**2).sum()
    rhs*=2*np.pi
    tail=(1/abs(S.lay[-1][:,1,0])**2).sum()
    nJ=(countJ(S,0),countJ(S,1))
    return name,len(zc),L1,L2,rhs,tail,nJ

if __name__=="__main__":
    ok=True
    with Pool(4) as p:
        for name,nc,L1,L2,rhs,tail,nJ in p.imap(run,range(len(cases))):
            best=L2 if L2 is not None else L1
            rel=abs(best-rhs)/rhs
            good=(nc==3) and rel<1e-4 and nJ[0][0]+nJ[1][0]<=6
            ok&=good
            print(f"{name}: critical points {nc} (expected 2-chi=3), LHS={L1:.8f}"+(f" / {L2:.8f}" if L2 else "")+
                  f", RHS={rhs:.8f}, rel.diff={rel:.1e}, tail of group sum {tail:.1e}, N_J={nJ[0][0]}, N_J*={nJ[1][0]} (sum <= 6)")
    print("PASS" if ok else "FAIL")
