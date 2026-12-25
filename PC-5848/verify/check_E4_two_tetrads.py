#!/usr/bin/env python3
"""Check E4: Lemma 9.4.  Two nearby null tetrads with Psi_1 = 0 have Psi_0(T2) = (1+F) Psi_0(T1), F = O(|L-1|).
 (a) symbolic: null rotation about l (parameter a), then about n (parameter b) with b the small root of Psi_1 = 0:
     b = -a p0/(3 p2) + ...,   Psi_0(T2)/Psi_0(T1) = 1 - (2/3) a^2 p0/p2 + O(a^3)     (a stands for the complex conjugate of a_1)
 (b) on actual Weyl tensors: random trace-free symmetric E,B; a tetrad T1 with Psi_1=0 is found by Newton's method, T1 is transformed by a random
     Lorentz transformation of size eps, Psi_1=0 is restored by a null rotation about n.  All components are computed from the tensor R(l,m,l,m) etc.
     |ratio-1|/eps must stay bounded, also when Psi_0 itself is scaled down (relative, not absolute, error)."""
import sys, random, sympy as sp, mpmath as mp
ok=True
def report(n,b):
    global ok; ok=ok and bool(b); print("  [%s] %s"%("ok" if b else "FAIL",n))
def aboutn(p,b): p0,p1,p2,p3,p4=p; return (p0+4*b*p1+6*b**2*p2+4*b**3*p3+b**4*p4,p1+3*b*p2+3*b**2*p3+b**3*p4,p2+2*b*p3+b**2*p4,p3+b*p4,p4)
def aboutl(p,c): return tuple(aboutn(p[::-1],c)[::-1])
# (a)
p0,p2,p3,p4,a,x,y,z=sp.symbols('p0 p2 p3 p4 a x y z'); q=aboutl((p0,0,p2,p3,p4),a); b=a*x+a**2*y+a**3*z
eq=sp.expand(aboutn(q,b)[1]); sol={}
for k,v in ((1,x),(2,y),(3,z)):
    c=sp.expand(eq).coeff(a,k).subs(sol); sol[v]=sp.simplify(sp.solve(c,v)[0])
report("b = -a p0/(3 p2) + O(a^2)",sp.simplify(sol[x]+p0/(3*p2))==0)
r=sp.expand(aboutn(q,b)[0]/p0); r=[sp.simplify(r.coeff(a,k).subs(sol)) for k in range(4)]
report("ratio = 1 - (2/3) a^2 p0/p2 + O(a^3);  every coefficient is polynomial in p0 (no 1/p0)",r[0]==1 and r[1]==0 and sp.simplify(r[2]+sp.Rational(2,3)*p0/p2)==0 and all(sp.denom(sp.together(c)).subs(p0,0)!=0 for c in r))
# (b)
mp.mp.dps=50; random.seed(5); g=mp.diag([-1,1,1,1]); u=lambda s=1: s*mp.mpf(random.uniform(-1,1))
def lc(i,j,k): return (i-j)*(j-k)*(k-i)//2
def riem(E,B):      # vacuum curvature with R_titj=E, R_tikl = eps_klj B_ij, R_ijkl = -eps_ijp eps_klq E_pq
    R={}
    for i in range(3):
        for j in range(3):
            v=E[i,j]; R[0,i+1,0,j+1]=v; R[i+1,0,j+1,0]=v; R[0,i+1,j+1,0]=-v; R[i+1,0,0,j+1]=-v
            for k in range(3):
                w=sum(lc(j,k,l)*B[i,l] for l in range(3))
                R[0,i+1,j+1,k+1]=w; R[i+1,0,j+1,k+1]=-w; R[j+1,k+1,0,i+1]=w; R[j+1,k+1,i+1,0]=-w
                for l in range(3): R[i+1,j+1,k+1,l+1]=-sum(lc(i,j,p)*lc(k,l,q)*E[p,q] for p in range(3) for q in range(3))
    return R
def ev(R,X,Y,Z,W): return sum(v*X[i]*Y[j]*Z[k]*W[l] for (i,j,k,l),v in R.items() if v!=0)
def scal(R,T):
    l,n,m=T; mb=[mp.conj(c) for c in m]; return (ev(R,l,m,l,m),ev(R,l,n,l,m),ev(R,l,m,mb,n),ev(R,l,n,mb,n),ev(R,n,mb,n,mb))
def rotn(T,b): # (1.6)
    l,n,m=T; bb=mp.conj(b); return ([l[i]+bb*m[i]+b*mp.conj(m[i])+abs(b)**2*n[i] for i in range(4)],n,[m[i]+b*n[i] for i in range(4)])
def fix(R,T):  # small null rotation about n with Psi_1=0
    b=mp.mpf(0)
    for _ in range(60):
        s=scal(R,rotn(T,b)); d=-s[1]/(3*s[2]); b+=d
        if abs(d)<mp.mpf(10)**-46: break
    return rotn(T,b)
def lorentz(eps):
    A=mp.zeros(4)
    for i in range(1,4): A[0,i]=A[i,0]=u(eps)
    for i in range(1,4):
        for j in range(i+1,4): A[i,j]=u(eps); A[j,i]=-A[i,j]
    return mp.expm(A)
def act(L,v): return [sum(L[i,j]*v[j] for j in range(4)) for i in range(4)]
s2=mp.sqrt(2); T0=([1,1,0,0],[mp.mpf(1)/2,-mp.mpf(1)/2,0,0],[0,0,1/s2,1j/s2])
worst=mp.mpf(0); P1=mp.mpf(0)
for trial in range(12):
    small=mp.mpf(10)**(-(trial%4)*2)       # size of the non-type-D part
    E=mp.zeros(3); B=mp.zeros(3); D=[-2,1,1]; ce,cb=1+u(.3),u(1)
    for i in range(3): E[i,i]=ce*D[i]; B[i,i]=cb*D[i]
    for M in (E,B):
        X=mp.matrix(3,3)
        for i in range(3):
            for j in range(i,3): X[i,j]=X[j,i]=u(small)
        tr=(X[0,0]+X[1,1]+X[2,2])/3
        for i in range(3): X[i,i]-=tr
        for i in range(3):
            for j in range(3): M[i,j]+=X[i,j]
    R=riem(E,B); T1=fix(R,T0); s1=scal(R,T1); P1=max(P1,abs(s1[1]))
    for eps in (mp.mpf('1e-2'),mp.mpf('1e-4'),mp.mpf('1e-6')):
        L=lorentz(eps); T2=fix(R,tuple(act(L,v) for v in T1)); s2_=scal(R,T2); P1=max(P1,abs(s2_[1]))
        q=abs(s2_[0]/s1[0]-1)/eps; worst=max(worst,q)
        if trial<4: print("    |Psi_0(T1)|=%s eps=%s  |ratio-1|/eps=%s"%(mp.nstr(abs(s1[0]),3),mp.nstr(eps,2),mp.nstr(q,4)))
report("Psi_1 vanishes in all tetrads used (max %s)"%mp.nstr(P1,2),P1<mp.mpf(10)**-40)
report("|ratio-1| <= 6 eps in all cases (max %s eps), uniformly for |Psi_0| down to 1e-6"%mp.nstr(worst,3),worst<6)
print("ALL OK" if ok else "FAILED"); sys.exit(0 if ok else 1)
