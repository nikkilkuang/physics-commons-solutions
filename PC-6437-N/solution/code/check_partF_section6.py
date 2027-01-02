# Part F, Section 6 (Lambda_1 <= C sqrt(m)): checks of the exact formulas used in the proof.
# T1: the divergence identity behind (6.1), for arbitrary u, omega, S, V on a graph, without assuming the constraints N.(1.1), N.(1.2)
# T2: (6.15), d_a d_b(p n_a n_b) = J^{-1} d_s^2 (J p), in Cartesian coordinates for the parallel surfaces of a torus
# T3: the boundary terms of the tensor psi of 6.5 (unit sphere, explicit alpha, beta, tau), i.e. (6.16) before the static equation is used
# T4: the kernel k^{ab} of 6.4: d_a d_b k^{ab} = delta
# T5: powers of kappa in (6.12)
import os
os.environ.setdefault('OMP_NUM_THREADS','2')
import sympy as sp, mpmath as mp, numpy as np, time
from fractions import Fraction as Q
t0=time.time(); ok=True
def report(name,err,tol):
    global ok
    good=abs(err)<=tol; ok=ok and good
    print(f"{name}: error {float(abs(err)):.2e} (tolerance {tol:.0e}) {'ok' if good else 'FAILED'}")

# ---------- T1
x,y=sp.symbols('x y',real=True)
h=sp.Rational(1,2)*x**2+sp.Rational(1,3)*y**2+x*y/5+x**3/7-y**3/9
F=sp.Matrix([x,y,h]); X=[x,y]
Fi=[F.diff(v) for v in X]
W=sp.sqrt(1+h.diff(x)**2+h.diff(y)**2)
n=sp.Matrix([-h.diff(x),-h.diff(y),1])/W
g=sp.Matrix(2,2,lambda i,j:Fi[i].dot(Fi[j])); gi=g.inv(); sg=W
A=sp.Matrix(2,2,lambda i,j:n.diff(X[i]).dot(Fi[j]))
V=sp.Matrix([1+x*y,x-y**2/2,2+x**2/3+y])
u=1+x/3+y**2/4+x*y/6; om=x**2/2-y/3+sp.Rational(1,5)
B=sp.Matrix([[x+1,y-x],[y-x,x*y]])
trB=sum(gi[i,j]*B[i,j] for i in range(2) for j in range(2))
S=B-trB*g/2
phi=V.dot(n)
Z=gi*sp.Matrix([V.dot(Fi[0]),V.dot(Fi[1])])
Vs=sp.Matrix(2,2,lambda i,j:V.diff(X[i]).dot(Fi[j])); Nn=[V.diff(v).dot(n) for v in X]
du=[u.diff(v) for v in X]; gu=gi*sp.Matrix(du)
def inner(P,R): return sum(gi[i,k]*gi[j,l]*P[i,j]*R[k,l] for i in range(2) for j in range(2) for k in range(2) for l in range(2))
T=u*S; Tm=gi*T     # T^i_k
H=sum(gi[i,j]*A[i,j] for i in range(2) for j in range(2))
W1=Tm*Z-om*Z+phi*gu
divW=sum(sp.diff(sg*W1[i],X[i]) for i in range(2))/sg
Tup=gi*T*gi
divT=[sum(sp.diff(sg*Tm[i,k],X[i]) for i in range(2))/sg-sum(Tup[i,j]*g[i,j].diff(X[k]) for i in range(2) for j in range(2))/2 for k in range(2)]
lapu=sum(sp.diff(sg*gu[i],X[i]) for i in range(2))/sg
KK=inner(S,S)/2+inner(S,A)
c1=[divT[k]-om.diff(X[k])+sum(A[k,i]*gu[i] for i in range(2)) for k in range(2)]      # N.(1.1): zero for static data
c2=lapu+H*om-u*KK                                                                       # N.(1.2): zero for static data
trV=sum(gi[i,j]*Vs[i,j] for i in range(2) for j in range(2))
rhs=u*inner(S,Vs)-om*trV+sum(Nn[i]*gu[i] for i in range(2))+phi*u*inner(S,S)/2+sum(c1[k]*Z[k] for k in range(2))+phi*c2
f=sp.lambdify((x,y),[divW,rhs],'mpmath',cse=True)
mp.mp.dps=30; e=0
for a,b in [(0.3,-0.2),(-0.7,0.4),(0.11,0.93),(1.2,-1.1)]:
    L,R=f(mp.mpf(a),mp.mpf(b)); e=max(e,abs(L-R)/(1+abs(L)))
report('T1 identity (6.1), pointwise form',e,1e-20)

# ---------- T2
X1,X2,X3=sp.symbols('X1 X2 X3',real=True); XX=[X1,X2,X3]
rho=sp.sqrt(X1**2+X2**2); D=sp.sqrt((rho-3)**2+X3**2)        # distance to a circle of radius 3
nn=[D.diff(v) for v in XX]; p=1+X1*X3/4+X2**2/5-X3
dd=sum(sp.diff(p*nn[a]*nn[b],XX[a],XX[b]) for a in range(3) for b in range(3))
ds=lambda q: sum(nn[a]*q.diff(XX[a]) for a in range(3))
J=D*rho
f2=sp.lambdify(XX,[dd,ds(ds(J*p))/J],'mpmath',cse=True); e=0
for P in [(2.1,0.7,0.5),(3.3,-1.2,0.4),(-2.5,1.9,-0.6)]:
    L,R=f2(*map(mp.mpf,P)); e=max(e,abs(L-R)/(1+abs(L)))
report('T2 formula (6.15) on parallel tori',e,1e-20)

# ---------- T3
r=sp.sqrt(X1**2+X2**2+X3**2); th=[v/r for v in XX]
M=sp.Matrix([[1,sp.Rational(1,2),0],[sp.Rational(1,2),-2,sp.Rational(1,3)],[0,sp.Rational(1,3),sp.Rational(1,2)]])
Pm=sp.Matrix(3,3,lambda a,b:(1 if a==b else 0)-th[a]*th[b]); tau=Pm*M*Pm
al=1+th[0]/2-th[1]*th[2]; be=th[2]+th[0]*th[1]/3-sp.Rational(1,4)
Tth=r**2*sum(sp.diff(tau[a,b],XX[a],XX[b]) for a in range(3) for b in range(3))   # homogeneous of degree 0
s=r-1; trt=sum(tau[a,a] for a in range(3))                                        # <tau,A_F>, A_F = metric of the sphere
Jp=al+s*(-be+trt)-s**2*Tth/2                                                       # J = r^2, d_s^2(Jp) = -J dd(tau)
pp=Jp/r**2
base=sp.Matrix(3,3,lambda a,b:pp*th[a]*th[b]+tau[a,b])
bf=sp.lambdify(XX,[base[a,b] for a in range(3) for b in range(3)],'numpy',cse=True)
# (i) dd(base) = 0 : finite differences in high precision at a few points
bm=sp.lambdify(XX,[[base[a,b] for b in range(3)] for a in range(3)],'mpmath',cse=True)
mp.mp.dps=40; e=0
for P in [(1.1,0.2,-0.4),(-0.3,1.2,0.6),(0.5,-0.9,0.9)]:
    P=[mp.mpf(q) for q in P]; hh=mp.mpf(10)**-10; val=mp.mpf(0)
    for a in range(3):
        for b in range(3):
            def ff(i,j):
                Qp=list(P); Qp[a]+=i*hh; Qp[b]+=j*hh; return bm(*Qp)[a][b]
            val+=(ff(1,1)-ff(1,-1)-ff(-1,1)+ff(-1,-1))/(4*hh*hh) if a!=b else (ff(1,0)-2*ff(0,0)+ff(-1,0))/(hh*hh)
    e=max(e,abs(val))
report('T3 double divergence of p nn + tau vanishes',e,1e-12)
# (ii) Green formula: int_E w dd(psi) - int_E psi:D^2 w = int_S (alpha omega + beta w), psi = k0(s)*base, k0 = (1-s^3)^3, any smooth w
w=sp.exp(-X1/2)*(1+X2*X3)+X3**2/r
gw=[w.diff(v) for v in XX]; Hw=[[w.diff(va,vb) for vb in XX] for va in XX]
k0=(1-s**3)**3
dk=[k0.diff(v) for v in XX]; ddk=[[k0.diff(va,vb) for vb in XX] for va in XX]
dbase=[sum(base[a,b].diff(XX[a]) for a in range(3)) for b in range(3)]
ddpsi=sum(ddk[a][b]*base[a,b] for a in range(3) for b in range(3))+2*sum(dk[b]*dbase[b] for b in range(3))    # + k0*dd(base) = 0
integrand=w*ddpsi-k0*sum(base[a,b]*Hw[a][b] for a in range(3) for b in range(3))
fi=sp.lambdify(XX,integrand,'numpy',cse=True)
fb=sp.lambdify(XX,al*sum(th[a]*gw[a] for a in range(3))+be*w,'numpy',cse=True)
nr,nt,nf=24,24,48
gr,wr=np.polynomial.legendre.leggauss(nr); gt,wt=np.polynomial.legendre.leggauss(nt); ph=2*np.pi*(np.arange(nf)+0.37)/nf
def pts(R,T,Fh):
    st=np.sqrt(1-T**2); return R*st*np.cos(Fh),R*st*np.sin(Fh),R*T
R3,T3_,F3=np.meshgrid(1.5+0.5*gr,gt,ph,indexing='ij'); wgt=(0.5*wr)[:,None,None]*wt[None,:,None]*(2*np.pi/nf)*R3**2
I1=float(np.sum(wgt*fi(*pts(R3,T3_,F3))))
T2_,F2=np.meshgrid(gt,ph,indexing='ij'); I2=float(np.sum(wt[:,None]*(2*np.pi/nf)*fb(*pts(1.0,T2_,F2))))
report('T3 boundary terms alpha*omega + beta*w (values %.10f, %.10f)'%(I1,I2),I1-I2,1e-8)

# ---------- T4
e1=np.array([0.3,-0.4,np.sqrt(0.75)])
c=np.array([0.2,0.5,-0.3])
gL,wL=np.polynomial.legendre.leggauss(60)
tt=0.75+0.25*gL; wtt=0.25*wL                                   # <theta,e> in (1/2,1)
prof=(tt-0.5)**4; norm=2*np.pi*np.sum(wtt*prof)
b1=np.cross(e1,[1,0,0]); b1/=np.linalg.norm(b1); b2=np.cross(e1,b1)
rr=6*(gL+1)/1.0; wrr=6*wL; fa=2*np.pi*np.arange(40)/40; val=0.0
for ti,wi,pi_ in zip(tt,wtt,prof):
    for a in fa:
        o=ti*e1+np.sqrt(1-ti**2)*(np.cos(a)*b1+np.sin(a)*b2)
        v=rr[:,None]*o[None,:]-c; gv=np.exp(-np.sum(v*v,axis=1))
        hess=4*(v@o)**2*gv-2*gv                                 # o_a o_b d_a d_b g for g = exp(-|v-c|^2), |o| = 1
        val+=wi*pi_/norm*(2*np.pi/40)*np.sum(wrr*rr*hess)
report('T4 kernel: int k^{ab} d_a d_b g = g(0)',val-np.exp(-c@c),1e-8)

# ---------- T5
vol=Q(3)
terms={'chi P dphi grad w X':Q(-1)+vol*Q(1,3),'phi grad w grad X':Q(0),'dphi w div X':Q(-1)+vol*Q(1,3),'P ddphi w':Q(-2)+vol*Q(2,3),'Ricci term':Q(-1)+vol*Q(1,2)}
print('T5 powers of kappa:',{k:str(v) for k,v in terms.items()}); ok=ok and max(terms.values())==Q(1,2)
# sum over the dyadic pieces in 6.4: amplitude 2^{-i}, factor kappa^{1/2} = 2^{i/2}
print('   sum_i 2^{-i} 2^{i/2} converges:',Q(-1)+Q(1,2)<0)
print('ALL OK' if ok else 'FAILED',' time %.1f s'%(time.time()-t0))
raise SystemExit(0 if ok else 1)
