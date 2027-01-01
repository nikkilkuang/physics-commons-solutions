"""CHECK 3.  U(1)^2 reduction (section 3 of solution.md), exact jets in sigma.
gam = d sigma^2/tau + lam_ij dx^i dx^j, tau=det lam, Q=Gam tau, '=Q d/dsigma, A=psi_i dx^i, eps=[[0,1],[-1,0]].
(a) covariant equations (1.4)-(1.6)  <=>  psi'=2 xi e lam eps psi ;
      (lam^-1 lam')' = -3 lam^-1 psi' psi'^T-(e^2 tau - psi'^T lam^-1 psi') 1 ;  (Q Gam_s/Gam)' = Q(-2C^2+2e^2/Gam)+psi'^T lam^-1 psi' ;
(b) consequences: Q_ss=-2C^2 ; K=lam^-1 lam' - (1/2)(ln tau)' 1 + 3 xi e eps psi psi^T is constant and traceless;
      lam K - K^T lam = 3 xi e tau u eps ; constraint (sigma sigma equation)
      -2 kappa^2 + (3/2)p^2 + 6e^2 tau(1+4 xi^2 u) + tr K^2 - 6 xi e psi^T K eps psi = 0,  kappa^2=Q_s^2+4C^2Q.
(c) e=0 (magnetic) system: psi'=lam eps c, c constant.
(d) free T^2 orbits, b=b_s d sigma+b_i dx^i arbitrary:  Q_ss = -2C^2 - 3 Gam b_n^2 is a combination of the Gam equation and the torus trace of the Ricci equation."""
from jets import *
import time
t0=time.time()
def mm(A,B): return [[sum((A[i][k]*B[k][j] for k in range(len(B))),A[0][0]*0) for j in range(len(B[0]))] for i in range(len(A))]
def T(A): return [list(r) for r in zip(*A)]
def add(A,B,s=1): return [[A[i][j]+B[i][j]*s for j in range(len(A[0]))] for i in range(len(A))]
def scal(A,f): return [[a*f for a in r] for r in A]
def run(seed,C2=Fr(5,2)):
    """random jets in ONE variable sigma (degree 3), embedded in 3 variables for the covariant side."""
    rng=random.Random(seed); d=3; e,xi=Fr(rng.randint(1,7),3),Fr(rng.randint(1,7),4)
    f=lambda c0=None: rnd_jet(rng,3,d,c0=c0,vars_=[0])
    l11,l22,l12,G=f(rng.randint(3,5)),f(rng.randint(3,5)),f(Fr(rng.randint(-3,3),2)),f(rng.randint(1,4)); psi=[[f()],[f()]]
    lam=[[l11,l12],[l12,l22]]; tau=l11*l22-l12*l12; Q=G*tau; one=J.const(3,d,1); Z=J.const(3,d,0); I=[[one,Z],[Z,one]]
    pr=lambda F: Q*F.D(0)
    P=lambda A: [[pr(a) for a in r] for r in A]
    g=Geo([[1/tau,Z,Z],[Z,l11,l12],[Z,l12,l22]]); A=[Z,psi[0][0],psi[1][0]]; R3=range(3)
    Ric=g.ricci(); Hs=g.hess(G); u=g.dot(A,A)
    ER=[[Ric[i][j]-(Hs[i][j]/G-G.D(i)*G.D(j)/(G*G*2)+(1+8*xi*xi*u)*e*e/(G*G*2)*g.g[i][j]-6*xi*xi*e*e*A[i]*A[j]/(G*G)) for j in R3] for i in R3]
    EG=g.tr(Hs)+2*C2-(1+2*xi*xi*u)*2*e*e/G
    lin=matinv(lam); eps=[[Z,one],[-one,Z]]
    # Maxwell with sqrt(det gam)=1:  (dA)_{si}=psi_i,s ;  (2 xi e/G)(*A)_{sj}: *A = d sigma^(A^2 dx1 - A^1 dx2)
    up=mm(lin,psi); starA=[up[1][0],-up[0][0]]
    EM=[psi[i][0].D(0)-(J.const(3,d,2*xi*e)/G)*starA[i] for i in range(2)]
    rm=add(P(psi),scal(mm(mm(lam,eps),psi),2*xi*e),-1)
    a1=all((rm[i][0]-Q*EM[i]).v()==0 for i in range(2))
    # matrix equation: use psi'=2 xi e lam eps psi as a DEFINITION of the source terms (they are algebraic in psi)
    dpsi=scal(mm(mm(lam,eps),psi),2*xi*e)
    src=add(scal(mm(lin,mm(dpsi,T(dpsi))),3),scal(I,e*e*tau-mm(mm(T(dpsi),lin),dpsi)[0][0]))
    ML=add(P(mm(lin,P(lam))),src)
    cov=mm(lin,[[ER[1+i][1+j] for j in range(2)] for i in range(2)])
    a2=all((ML[i][j]+cov[i][j]*2*Q*G).v()==0 for i in range(2) for j in range(2))
    gg=Q*G.D(0)/G
    rG=pr(gg)-(Q*(J.const(3,d,-2*C2)+J.const(3,d,2*e*e)/G)+mm(mm(T(dpsi),lin),dpsi)[0][0]); a3=(rG-Q*EG).v()==0
    # (b) as identities modulo residuals
    trM=ML[0][0]+ML[1][1]
    b0=(pr(Q.D(0))-(trM+rG)+2*C2*Q).v()          # Q*(Q_ss+2C^2) = tr(ML)+rG
    p=pr(tau)/tau
    # K' computed with psi' replaced: d(eps psi psi^T)= eps(dpsi psi^T + psi dpsi^T)
    Kp=add(P(mm(lin,P(lam))),scal(I,-pr(p)/2)); Kp=add(Kp,scal(mm(eps,add(mm(dpsi,T(psi)),mm(psi,T(dpsi)))),3*xi*e))
    # expected: K' = ML - (1/2) tr(ML) 1
    b1=all((Kp[i][j]-ML[i][j]+(trM/2 if i==j else Z)).v()==0 for i in range(2) for j in range(2))
    K=add(add(mm(lin,P(lam)),scal(I,-p/2)),scal(mm(eps,mm(psi,T(psi))),3*xi*e))
    b2=(K[0][0]+K[1][1]).v()
    tu=tau*u; sk=add(add(mm(lam,K),T(mm(lam,K)),-1),scal(eps,3*xi*e*tu),-1)
    # lam' is symmetric; psi' in lam K comes from 3 xi e lam eps psi psi^T=(3/2) dpsi psi^T : identity holds identically
    b3=all(sk[i][j].v()==0 for i in range(2) for j in range(2))
    k2=Q.D(0)*Q.D(0)+4*C2*Q; K2=mm(K,K); 
    cons=-2*k2+p*p*Fr(3,2)+6*e*e*tau*(1+4*xi*xi*u)+(K2[0][0]+K2[1][1])-6*xi*e*mm(T(psi),mm(mm(K,eps),psi))[0][0]
    # sigma-sigma equation: -4Q^2*tau^{-1}... : cons = -4 Q^2 (ER_ss)/... + multiples of rG and of Q_ss+2C^2
    lhs=(ER[0][0]*(-4)*Q*Q+2*Q*(Q.D(0).D(0)*(-1)-2*C2)*(-1)*(-1)+0).v()
    Qr=Q.D(0).D(0)+2*C2
    comb=(cons-(ER[0][0]*(-4)*Q*Q)).v(); 
    return a1,a2,a3,b0,b1,b2,b3,comb,rG.v(),(Q*Qr).v()
rows=[run(s) for s in range(1,7)]
V_=[r[k] for r in rows for k in (0,1,2,4,6)]+[r[k]==0 for r in rows for k in (3,5)]; print('(a) Maxwell, ij, Gamma equations equivalent (exact):',all(r[0] and r[1] and r[2] for r in rows))
print('(b) Q_ss+2C^2 identity residual:',[str(r[3]) for r in rows],' K\'=ML-tr(ML)/2 :',all(r[4] for r in rows),' tr K=0:',all(r[5]==0 for r in rows),' lamK antisymmetric part:',all(r[6] for r in rows))
# comb must be a fixed linear combination a*rG + b*Q(Q_ss+2C^2): solve from two rows, test on the others
(x1,y1,z1),(x2,y2,z2)=[(r[8],r[9],r[7]) for r in rows[:2]]
D=x1*y2-x2*y1; al=(z1*y2-z2*y1)/D; be=(x1*z2-x2*z1)/D
V_+=[r[7]==al*r[8]+be*r[9] for r in rows]; print('    constraint - (-4Q^2 * sigma-sigma equation) = %s*(Gamma eq) + %s*Q(Q_ss+2C^2); holds on all seeds:'%(al,be),all(r[7]==al*r[8]+be*r[9] for r in rows))
def magnetic(seed):
    """(c) e=0: F-hat=(sqrt3/2) dA locally, Gam *F-hat closed: psi'=lam eps c; source terms lam^-1 psi' psi'^T, psi'^T lam^-1 psi'."""
    rng=random.Random(seed); d=3
    f=lambda c0=None: rnd_jet(rng,3,d,c0=c0,vars_=[0]); C2=Fr(3,2)
    l11,l22,l12,G=f(4),f(5),f(1),f(2); lam=[[l11,l12],[l12,l22]]; tau=l11*l22-l12*l12; Q=G*tau; Z=J.const(3,d,0)
    c=[Fr(2,3),Fr(-5,4)]; g=Geo([[1/tau,Z,Z],[Z,l11,l12],[Z,l12,l22]]); R3=range(3)
    # b=(2/sqrt3)*F-hat = zeta/Gam, zeta=c_i dx^i closed; Ric rhs = Hess G/G - dGdG/2G^2 + |b|^2 g -(3/2) b b
    zt=[Z,J.const(3,d,c[0]),J.const(3,d,c[1])]; b=[q/G for q in zt]; b2=g.dot(b,b); Hs=g.hess(G); Ric=g.ricci()
    ER=[[Ric[i][j]-(Hs[i][j]/G-G.D(i)*G.D(j)/(G*G*2)+b2*g.g[i][j]-b[i]*b[j]*Fr(3,2)) for j in R3] for i in R3]
    pr=lambda F: Q*F.D(0); lin=matinv(lam)
    ec=[c[1],-c[0]]  # eps c
    dpsi=[[l11*ec[0]+l12*ec[1]],[l12*ec[0]+l22*ec[1]]]
    X=mm(mm(T(dpsi),lin),dpsi)[0][0]
    ML=add(add([[pr(a) for a in r] for r in mm(lin,[[pr(a) for a in r] for r in lam])],scal(mm(lin,mm(dpsi,T(dpsi))),3)),[[-X,Z],[Z,-X]])
    cov=mm(lin,[[ER[1+i][1+j] for j in range(2)] for i in range(2)])
    ok=all((ML[i][j]+cov[i][j]*2*Q*G).v()==0 for i in range(2) for j in range(2))
    ok2=(b2*G*Q-X).v()==0
    return ok,ok2
v=[magnetic(s) for s in (1,2,3)]; V_+=[t for w in v for t in w]; print('(c) magnetic ij equation:',v)
def torus(seed):
    rng=random.Random(seed); d=3; f=lambda c0=None: rnd_jet(rng,3,d,c0=c0,vars_=[0]); C2=Fr(rng.randint(1,9),4); e=Fr(rng.randint(0,5),3)
    l11,l22,l12,G=f(4),f(5),f(1),f(2); tau=l11*l22-l12*l12; Q=G*tau; Z=J.const(3,d,0); R3=range(3)
    g=Geo([[1/tau,Z,Z],[Z,l11,l12],[Z,l12,l22]]); b=[f(),f(),f()]; b2=g.dot(b,b); Hs=g.hess(G); Ric=g.ricci()
    ER=[[Ric[i][j]-(Hs[i][j]/G-G.D(i)*G.D(j)/(G*G*2)+(b2+e*e/(G*G*2))*g.g[i][j]-b[i]*b[j]*Fr(3,2)) for j in R3] for i in R3]
    EG=g.tr(Hs)+2*C2-2*e*e/G-G*b2; lin=matinv([[l11,l12],[l12,l22]])
    tr=lin[0][0]*ER[1][1]+lin[0][1]*ER[1][2]*2+lin[1][1]*ER[2][2]
    return (Q.D(0).D(0)+2*C2+3*G*b[0]*b[0]*tau-(EG-2*G*tr)).v()==0
v=[torus(s) for s in range(1,6)]; V_+=v; print('(d) Q_ss+2C^2+3 Gam b_n^2 = (Gam eq) - 2 Gam tr(Ricci eq), identically:',v)
print('time %.1fs'%(time.time()-t0))
V_=[bool(v) for v in V_]; print('ALL OK (%d conditions)'%len(V_) if V_ and all(V_) else 'FAILED'); raise SystemExit(0 if V_ and all(V_) else 1)
