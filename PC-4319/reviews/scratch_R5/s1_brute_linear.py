"""Referee R5, script 1.
Brute-force linearised Ricci/Einstein tensor at Schwarzschild (Euclidean, M=1) by differentiating
the full nonlinear Ricci tensor (Christoffel symbols) of g+eps*k with respect to eps.
Tensor k: ansatz (4.3) with ALL functions A,B,I,J,G,P,Q, real harmonics Y_{l,m} incl. non-axisymmetric ones.
Compared with (4.6),(4.7) (I=G=Q=0) and with (4.5) for Lie derivatives.
"""
import sympy as sp, sys, time
tau,r,th,ph,eps=sp.symbols('tau r theta phi epsilon',real=True)
X=[tau,r,th,ph]
f=1-2/r
c,s=sp.cos(th),sp.sin(th)
def ricci_linear(k):
    """linearised Ricci via formula with background Christoffels, no covariant formula from the text:
       use DGamma^c_{ab} = 1/2 g^{cd}(nab_a k_{bd}+nab_b k_{ad}-nab_d k_{ab}); DRic_ab = nab_c DGamma^c_ab - nab_a DGamma^c_cb"""
    g=sp.diag(f,1/f,r**2,r**2*s**2); gi=g.inv()
    Gam=[[[sum(gi[c_,d]*(sp.diff(g[b,d],X[a])+sp.diff(g[a,d],X[b])-sp.diff(g[a,b],X[d])) for d in range(4))/2 for b in range(4)] for a in range(4)] for c_ in range(4)]
    def cov2(T):
        # nabla_a T_bc -> [a][b][c]
        return [[[sp.diff(T[b,c_],X[a])-sum(Gam[d][a][b]*T[d,c_]+Gam[d][a][c_]*T[b,d] for d in range(4)) for c_ in range(4)] for b in range(4)] for a in range(4)]
    Dk=cov2(k)
    C=[[[sum(gi[c_,d]*(Dk[a][b][d]+Dk[b][a][d]-Dk[d][a][b]) for d in range(4))/2 for b in range(4)] for a in range(4)] for c_ in range(4)] # C^c_ab
    # nabla_e C^c_ab
    def nabC(e,c_,a,b):
        return sp.diff(C[c_][a][b],X[e])+sum(Gam[c_][e][d]*C[d][a][b]-Gam[d][e][a]*C[c_][d][b]-Gam[d][e][b]*C[c_][a][d] for d in range(4))
    R=sp.zeros(4,4)
    for a in range(4):
        for b in range(a,4):
            R[a,b]=sum(nabC(c_,c_,a,b)-nabC(a,c_,c_,b) for c_ in range(4)); R[b,a]=R[a,b]
    return R,g,gi
fun=lambda n: sp.Function(n)(r)
A,B,I,J,G,P,Q=[fun(n) for n in 'A B I J G P Q'.split()]
a_,b_,p_=[fun(n) for n in ['a','b','p']]
# real harmonics as homogeneous harmonic polynomials restricted to the sphere (unnormalised)
x,y,z=s*sp.cos(ph),s*sp.sin(ph),c
harm={(0,0):sp.Integer(1),(1,0):z,(1,1):x,(1,-1):y,(2,0):3*z**2-1,(2,1):x*z,(2,2):x**2-y**2,(2,-2):x*y,
      (3,0):5*z**3-3*z,(3,2):z*(x**2-y**2),(3,1):x*(5*z**2-1),(3,3):x**3-3*x*y**2,(4,3):z*(x**3-3*x*y**2),(5,2):(x**2-y**2)*(3*z**3-z)}
def sphere_ops(Y):
    dY=[sp.diff(Y,th),sp.diff(Y,ph)]
    # Hess on unit sphere
    H=sp.zeros(2,2)
    H[0,0]=sp.diff(Y,th,2)
    H[0,1]=H[1,0]=sp.diff(Y,th,ph)-c/s*sp.diff(Y,ph)
    H[1,1]=sp.diff(Y,ph,2)+s*c*sp.diff(Y,th)
    # star dY: (star w)_theta = -w_phi/sin , (star w)_phi = sin w_theta  (some orientation)
    st=[-dY[1]/s, s*dY[0]]
    # Lie_{st} Omega = D_a st_b + D_b st_a with Christoffels G^th_phph=-s c, G^ph_thph=c/s
    L=sp.zeros(2,2)
    L[0,0]=2*sp.diff(st[0],th)
    L[1,1]=2*(sp.diff(st[1],ph)+s*c*st[0])
    L[0,1]=L[1,0]=sp.diff(st[0],ph)+sp.diff(st[1],th)-2*c/s*st[1]
    return dY,H,st,L
Om=sp.diag(1,s**2)
def tensor(Y,A,B,I,J,G,P,Q):
    dY,H,st,L=sphere_ops(Y)
    k=sp.zeros(4,4)
    k[0,0]=2*A*Y*f; k[1,1]=B*Y/f
    for i in range(2):
        k[1,2+i]=k[2+i,1]=I*dY[i]+P*st[i]
        for j in range(2):
            k[2+i,2+j]=r**2*(J*Y*Om[i,j]+G*H[i,j]+Q*L[i,j])
    return k
def simp(e): return sp.simplify(sp.expand_trig(sp.expand(e)))
def is0(e):
    e=sp.expand(e)
    if e==0: return True
    e=sp.simplify(e)
    if e==0: return True
    e=sp.simplify(sp.expand(sp.expand_trig(e).rewrite(sp.exp)))
    return e==0
def test(l,m):
    t0=time.time()
    Y=harm[(l,m)]; L=l*(l+1)
    lap=sp.diff(Y,th,2)+c/s*sp.diff(Y,th)+sp.diff(Y,ph,2)/s**2
    assert is0(lap+L*Y)
    dY,H,st,Lst=sphere_ops(Y)
    fp=sp.diff(f,r)
    # --- (4.6)
    k=tensor(Y,A,B,0,J,0,0,0)
    R,g,gi=ricci_linear(k)
    trR=sum(gi[i,i]*R[i,i] for i in range(4))   # background Ricci flat => DR = g^{ab} DRic_ab
    E=R-trR*g/2
    Ett=f*sp.diff(J,r,2)+(3*f/r+fp/2)*sp.diff(J,r)-(L-2)*J/(2*r**2)-f/r*sp.diff(B,r)-(f/r**2+fp/r+sp.Integer(L)/(2*r**2))*B
    Err=2*f/r*sp.diff(A,r)-L*A/r**2+(f/r+fp/2)*sp.diff(J,r)-(L-2)*J/(2*r**2)-(f/r**2+fp/r)*B
    Ert=-sp.diff(A,r)+(1/r-fp/(2*f))*A+(1/(2*r)+fp/(4*f))*B-sp.diff(J,r)/2
    Etf=-(A+B/2)/r**2
    Htf=H+sp.Rational(L,2)*Y*Om
    res={}
    res['46_tt']=is0(E[0,0]-Ett*f*Y)
    res['46_rr']=is0(E[1,1]-Err*Y/f)
    res['46_rA']=all(is0(E[1,2+i]-Ert*dY[i]) for i in range(2))
    S=sp.Matrix(2,2,lambda i,j:E[2+i,2+j]); tr=S[0,0]+S[1,1]/s**2
    Stf=S-tr*Om/2
    res['46_tf']=all(is0(Stf[i,j]-r**2*Etf*Htf[i,j]) for i in range(2) for j in range(i,2))
    res['46_mixed_tau']=all(is0(E[0,i]) for i in range(1,4))
    # --- (4.7)
    if l>=1:
        k=tensor(Y,0,0,0,0,0,P,0)
        R,g,gi=ricci_linear(k)
        trR=sum(gi[i,i]*R[i,i] for i in range(4)); E=R-trR*g/2
        res['47_rA']=all(is0(E[1,2+i]-sp.Rational(L-2,2)/r**2*P*st[i]) for i in range(2))
    # --- (4.5): Lie derivative of g along xi = a Y dr + b dY + p r^2 *dY, computed as nabla_i xi_j+nabla_j xi_i
    xi=[0,a_*Y,b_*dY[0]+p_*r**2*st[0],b_*dY[1]+p_*r**2*st[1]]
    g=sp.diag(f,1/f,r**2,r**2*s**2); gi=g.inv()
    Gam=[[[sum(gi[c_,d]*(sp.diff(g[b,d],X[a])+sp.diff(g[a,d],X[b])-sp.diff(g[a,b],X[d])) for d in range(4))/2 for b in range(4)] for a in range(4)] for c_ in range(4)]
    Lie=sp.Matrix(4,4,lambda i,j: sp.diff(xi[j],X[i])+sp.diff(xi[i],X[j])-2*sum(Gam[d][i][j]*xi[d] for d in range(4)))
    dA=fp*a_/2; dB=2*f*sp.diff(a_,r)+fp*a_; dI=a_+sp.diff(b_,r)-2*b_/r; dJ=2*f/r*a_; dG=2*b_/r**2; dP=r**2*sp.diff(p_,r); dQ=p_
    kk=tensor(Y,dA,dB,dI,dJ,dG,dP,dQ)
    res['45']=all(is0(Lie[i,j]-kk[i,j]) for i in range(4) for j in range(i,4))
    # l=1: absorbed form
    if l==1:
        kk=tensor(Y,dA,dB,dI,dJ-2*b_/r**2,0,dP,0)
        res['45_l1']=all(is0(Lie[i,j]-kk[i,j]) for i in range(4) for j in range(i,4))
    print((l,m),res,'ALL' if all(res.values()) else 'FAIL','%.0fs'%(time.time()-t0),flush=True)
if __name__=='__main__':
    l,m=int(sys.argv[1]),int(sys.argv[2]); test(l,m)
