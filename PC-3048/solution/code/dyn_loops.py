"""Loops of critical ladders WITHOUT frozen insertion in the dynamics at lambda=1, one loop (Sec. 2.5).

Part 1 (exact integers). Background phi_ab with zero diagonal and zero row sums, W_phi psi = offdiag[phi psi + psi phi + 2 phi o psi] (o: elementwise).
  Tr (T W_phi)^m for m=2,3,4 as a combination of replica-symmetric invariants, polynomial in n, value at n=1.
Part 2 (numerical). The dynamics is the replica theory with sum_a f(a) -> f(0) + sum_i [f(P_i)-f(Q_i)] (n=1): times i=1..N, two classes with
  multiplicities +1 and -1; for i>j phi(i,P_j)=g(i-j), phi(i,Q_j)=g(i-j+1); phi=0 at equal times; g(1)=0. All row sums vanish exactly.
  Background g(j) = v H_(j-1) = v ln j + const (H: harmonic numbers). Propagator T chi (1-chi W)^(-1) T with source (c,0):
  Psi_xy = F_xy + delta_xc a_y + delta_yc a_x;  W:  a' = phi a + 2 phi_c (a-a_c),
  F' = phi F + F phi + 2 phi o F - phi o (F_xx+F_yy) + phi_c a + a phi_c.
  L = <sum_c psi_ac psi_c0 + psi_a0^2>/(T chi) = sum_m l_m (chi v)^m ;  one-loop term on the right-hand side of (E): -T int_q chi_q L.
  Decaying background v<0:  L = F(y) = int_0^inf ds exp(-s) L_B(-s y), y = chi |dg/dln t|, L_B(lambda) = sum_m l_m lambda^m/m! ,
  F(y) = 2 - 2 zeta(2) kappa(y) y^2, i.e. the coefficient of J is multiplied by 1 - 2 T int_q chi_q^3 kappa(chi_q |dg/dln t|).
The values of kappa printed here belong to the finite range ln t <= ln N; for an unlimited range see dyn_loops_series.py and dyn_loops_log.py.
python3 dyn_loops.py [N]        (default 48: about one minute; the stored output is for N=96)"""
import numpy as np, sympy as sp, sys
X=sp.symbols('n')
# ---------------------------------------------------------------- part 1
def pairs_T(n):
    P=np.array([(a,b) for a in range(n) for b in range(a+1,n)]); M=np.zeros((len(P),n),dtype=np.int64)
    for i,(a,b) in enumerate(P): M[i,a]=M[i,b]=1
    return P,n*(n-2)*np.eye(len(P),dtype=np.int64)-(n*(M@M.T)-4)          # n(n-2) T
def Wmat(f,P,lam=1):
    a,b=P[:,0],P[:,1]; I=np.eye(len(f),dtype=np.int64)
    return I[np.ix_(a,a)]*f[np.ix_(b,b)]+I[np.ix_(b,b)]*f[np.ix_(a,a)]+I[np.ix_(a,b)]*f[np.ix_(b,a)]+I[np.ix_(b,a)]*f[np.ix_(a,b)]+np.diag(2*lam*f[a,b])
def background(n,rng,k=14):
    f=np.zeros((n,n),dtype=np.int64)
    for _ in range(k):
        a,b,c,d=rng.permutation(n)[:4]; s=int(rng.integers(1,3))
        for i,j,g in ((a,b,s),(b,c,-s),(c,d,s),(d,a,-s)): f[i,j]+=g; f[j,i]+=g
    return f
tot=lambda A:int(A.sum())
INV={2:(['sum f^2'],lambda f:[tot(f*f)]),3:(['Tr f^3','sum f^3'],lambda f:[tot((f@f)*f),tot(f**3)]),
     4:(['Tr f^4','sum f_ab^2 (f.f)_ab','sum f_ab^4','sum_a d_a^2','(sum f^2)^2'],lambda f:[tot((f@f)**2),tot(f*f*(f@f)),tot(f**4),tot((f*f).sum(1)**2),tot(f*f)**2])}
def coefficients(m,n,rng):
    P,T=pairs_T(n); rows=[]; rhs=[]
    for _ in range(len(INV[m][0])+4):
        f=background(n,rng); A=T@Wmat(f,P); A2=A@A if m>2 else A; B=A if m<4 else A2; assert float(np.abs(A.astype(float)@A.astype(float)).max())<9e18
        rows.append(INV[m][1](f)); rhs.append(sum(int(v) for v in (A2.astype(object)*B.T.astype(object)).sum(1)))
    M=sp.Matrix(rows); piv=M.T.rref()[1]; c=sp.Matrix([rows[i] for i in piv]).LUsolve(sp.Matrix([rhs[i] for i in piv]))
    assert len(piv)==len(rows[0]) and all(sum(a*b for a,b in zip(c,r))==h for r,h in zip(rows,rhs)); return list(c)
def part1():
    rng=np.random.default_rng(1); print('Part 1: Tr (T W)^m, coefficients of the invariants (d_a = sum_b f_ab^2)')
    for m,ns in ((2,range(6,12)),(3,range(6,16)),(4,range(8,21))):
        ns=list(ns); C=[coefficients(m,n,rng) for n in ns]
        for k,name in enumerate(INV[m][0]):
            p=sp.factor(sp.expand(sp.interpolate([(n,C[i][k]) for i,n in enumerate(ns)],X))/(X*(X-2))**m); assert sp.degree(sp.numer(sp.together(p)),X)<len(ns)-1
            print(f'  m={m}  {name:20s} {str(p):10s}  n->1: {sp.limit(p,X,1)}',flush=True)
# ---------------------------------------------------------------- part 2
def setup(N,g):
    M=2*N+1; w=np.ones(M); t=np.zeros(M,int); cl=np.zeros(M,int)
    for i in range(1,N+1): t[2*i-1]=t[2*i]=i; w[2*i]=-1; cl[2*i]=1
    G=np.array([0.]+[g(j) for j in range(1,N+2)]); d=t[:,None]-t[None,:]; phi=np.where(d>0,G[np.maximum(d,0)+cl[None,:]],0.); phi=phi+phi.T
    assert abs(phi@w).max()<1e-9; return M,w,t,phi
def harmonic(N,v): H=np.concatenate([[0.],np.cumsum(1/np.arange(1,N+3))]); return lambda j:v*H[j-1]
def evolve(N,v,mode,K,h=.1,batch=24):
    """mode 'series': L_k(j), k=0..K ;  mode 'exp': L_B at |lambda|=0,h,..,K h (fourth-order Runge-Kutta)"""
    M,w,t,phi=setup(N,harmonic(N,v)); pw=phi*w[None,:]; e0=np.zeros(M); e0[0]=1; f=np.zeros((K+1,M,M)); own=np.zeros((K+1,M))
    for b in range(0,M,batch):
        cs=np.arange(b,min(M,b+batch)); m=len(cs); pc=phi[cs]; ii=np.arange(m); a=np.tile(e0+1,(m,1)); F=np.tile(e0[:,None]+e0[None,:]-4,(m,1,1))
        def W(a,F):
            Y=np.matmul(pw,F)+pc[:,:,None]*a[:,None,:]; d=np.einsum('cxx->cx',F)
            return a@pw.T+2*pc*(a-a[ii,cs][:,None]), Y+np.swapaxes(Y,1,2)+phi*(2*F-d[:,:,None]-d[:,None,:])
        for k in range(K+1):
            f[k,cs]=F[ii,:,cs]+a; own[k,cs]=F[ii,cs,0]+a[:,0]
            if k==K: break
            if mode=='series': a,F=W(a,F); continue
            k1=W(a,F); k2=W(a+h/2*k1[0],F+h/2*k1[1]); k3=W(a+h/2*k2[0],F+h/2*k2[1]); k4=W(a+h*k3[0],F+h*k3[1])
            a=a+h/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0]); F=F+h/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1])
    return (np.einsum('c,kcx->kx',w,f)-np.einsum('kxx->kx',f)-f[:,0,:]+own)[:,1::2]
def part2(N):
    z2,z3=np.pi**2/6,1.2020569031595942; ref=[2,0,-2*z2,0,np.pi**4/5,80*z2*z3,61/63*np.pi**6]; o=evolve(N,1.,'series',6); j=np.arange(1,N+1.); s=j>=N/12; Y=j[s]
    print(f'Part 2: coefficients l_m, time lattice N={N}, extrapolated in j (corrections ln^k j/j, ln^k j/j^2), and from the graphs (dyn_loops_graphs.py)')
    for k in range(7):
        A=np.array([np.ones_like(Y)]+[np.log(Y)**i/Y for i in range(4)]+[np.log(Y)**i/Y**2 for i in range(3)]).T; c=np.linalg.lstsq(A,o[k][s],rcond=None)[0]; print(f'  m={k}  {c[0]:10.3f}   {ref[k]:10.3f}')
    h=.1; K=80; lam=h*np.arange(K+1); Ns=[N//4,N//2,N]; L=evolve(N,-1.,'exp',K,h); half=evolve(N//4,-1.,'exp',2*K,h/2)
    print('  lattice N/4 with half the Runge-Kutta step: largest relative change of 2-L_B',f'{abs((L[1:,N//4-1]-half[2::2,N//4-1])/(2-half[2::2,N//4-1])).max():.1e}')
    long=evolve(12,-1.,'exp',320,h/2)[:,-1]; print('  growth of 2-L_B per unit |lambda| at time 12, |lambda|=6..8, 8..12, 12..16:',np.round([(long[a]-long[b])/(b-a)*2/h for a,b in ((120,160),(160,240),(240,320))],4))
    print('  [2-L_B(-|lambda|)]/(zeta(2) lambda^2) at times',Ns)
    for x in (.5,1,2,4,8): i=int(round(x/h)); print(f'   |lambda|={x:5.1f}',np.round((2-L[i,[n-1 for n in Ns]])/lam[i]**2/z2,3))
    print('  kappa(y) at times',Ns)
    for y in (.01,.25,.5,1,2,4,8):
        r=[]; S=np.linspace(0,40,16001); ds=S[1]-S[0]
        for n in Ns:
            u=2-L[:,n-1]; k=np.empty(K+1); k[1:]=u[1:]/lam[1:]**2; k[0]=2*k[1]-k[2]; x=S*y; b=(u[-1]-u[-11])/(lam[-1]-lam[-11])   # beyond |lambda|=8: linear growth of 2-L_B
            v=np.where(x<=lam[-1],np.interp(x,lam,k),(u[-1]+b*(x-lam[-1]))/np.maximum(x,lam[-1])**2)
            q=np.exp(-S)*S*S*v; r.append(np.sum((q[1:]+q[:-1])/2)*ds/(2*z2))
        print(f'   y={y:5.2f}',np.round(r,3))
if __name__=='__main__': part1(); part2(int(sys.argv[1]) if len(sys.argv)>1 else 48)
