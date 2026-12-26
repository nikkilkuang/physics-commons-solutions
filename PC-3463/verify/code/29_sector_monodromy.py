"""Numerical tests of Lemmas G1 and G2 in Section 9.13 (Theorem 7), double precision, scipy.   Usage: python3 29_sector_monodromy.py x_-/x_+
 1. tr T(n,+-) for a loop around the pair x_-,x_+ : for x_- -> x_+ comparison with -2cos(pi sqrt(D)), D=4n^2+5+-4sqrt(1+3n^2) (exponents of the limiting equation; test of the numerical monodromy);
    pairwise distinct at the given x_-/x_+, so the sectors with n<=7 are pairwise inequivalent there (Lemma G1(c))
 2. 8x8 monodromy matrices (loops around 0, x_-, x_+) of the coupled system (9.18),(9.23),(9.24), level n -> n+1: the off-diagonal blocks are NOT of the split form X T_n - T_{n+1} X;
    the obstruction vectors of the scalar mode (n*,p*,c*) and of the tensor mode (0,0,-2 tau*) are parallel with ratio 1/3 = (-4096 q^2)/(-12288 q^2), as predicted by the residues (9.27)"""
import numpy as np, sys, time
from fractions import Fraction
from scipy.integrate import solve_ivp
t0=time.time(); xp=1.0; xm=float(Fraction(sys.argv[1])); s=xp+xm; q2=xp*xm; q=np.sqrt(q2); allok=True
def report(name,ok):
    global allok; allok&=bool(ok); print('PASS' if ok else 'FAIL',name,flush=True)
def ode(f,path,F0,tol=1e-12):
    F=F0.astype(complex)
    for x,dx in path: F=solve_ivp(lambda t,y:(f(x(t),y.reshape(F0.shape))*dx(t)).ravel(),(0,1),F.ravel(),method='DOP853',rtol=tol,atol=tol*1e-2).y[:,-1].reshape(F0.shape)
    return F
line=lambda a,b:(lambda t:a+(b-a)*t,lambda t:b-a); circ=lambda c,a:(lambda t:c+(a-c)*np.exp(2j*np.pi*t),lambda t:2j*np.pi*(a-c)*np.exp(2j*np.pi*t))
sqD=lambda n,e: np.sqrt(4*n*n+5+4*e*np.sqrt(1+3*n*n))
def trace(xp,xm,n,e):
    s,q2=xp+xm,xp*xm; sig=-s+e*np.sqrt(s*s+3*(n*n-1)*q2); c=s/2; r=(xp-xm)/4+c/2
    def f(x,Y): return np.array([x*Y[1]/((x-xp)*(x-xm)),(n*n/x+sig/x**2+3*q2/x**3)*Y[0]])
    return np.trace(ode(f,[circ(c,c+r)],np.eye(2)))
S=[(n,e) for e in (1,-1) for n in range(1 if e==1 else 2,8)]
near=[trace(1,.9999,n,e) for n,e in S]; here=[trace(xp,xm,n,e) for n,e in S]
report('tr T(n,+-) at x_-/x_+=0.9999 equals -2cos(pi sqrt(D)) to %.1e (n<=7)'%max(abs(a+2*np.cos(np.pi*sqD(*k))) for a,k in zip(near,S)),max(abs(a+2*np.cos(np.pi*sqD(*k))) for a,k in zip(near,S))<1e-6)
print('   traces at x_-/x_+ = %s:'%sys.argv[1],' '.join('(%d,%s) %.6f'%(n,'+-'[e<0],t.real) for (n,e),t in zip(S,here)))
gap=min(abs(a-b) for i,a in enumerate(here) for b in here[:i]); report('at x_-/x_+=%s: traces real, different from 2, pairwise distinct (smallest distance %.1e)'%(sys.argv[1],gap),max(abs(t.imag) for t in here)<1e-8 and min(abs(t-2) for t in here)>1e-3 and gap>1e-3)
De=lambda x:(x-xp)*(x-xm)
def rhs(k1,k,mode):
    M=k-k1
    def f(x,Y):
        w1,wp1,b1,bp1,w,wp,b,bp=Y; D=De(x); D1=2*x-s; U=2*D/x; U1=2*(1-q2/x**2); V=2*D*D/x**3; V1=2*(2*D*D1/x**3-3*D*D/x**4); pr=q/(2*x*x); pr1=-q/x**3
        h1=bp1-pr*w1; h1p=(k1*k1*b1/(2*x)-U1*h1)/U; bpp1=h1p+pr*wp1+pr1*w1; wpp1=(k1*k1*D*w1/(2*x**3)+12*q*D*h1/x**3-V1*wp1)/V
        N,N1,p,p1,p2,c,c1=mode(x); t=(N-c/2)*h1-p1*w1; tp=(N1-c1/2)*h1+(N-c/2)*h1p-p2*w1-p1*wp1; hh=bp-pr*w+t
        bpp=((k/(2*x))*(k*b-M*p*w1+k1*(N+c/2)*b1)-U1*hh)/U-tp+pr*wp+pr1*w; T=(3*N-c/2)*wp1; Tp=(3*N1-c1/2)*wp1+(3*N-c/2)*wpp1
        wpp=((k*D/(2*x**3))*(k*w+k1*(3*N+c/2)*w1)+12*pr*U*hh+12*p1*U*h1-6*M*k1*p*b1/x-V1*(wp+T))/V-Tp
        return np.array([wp1,wpp1,bp1,bpp1,wp,wpp,bp,bpp])
    return f
K=32/(3*q)
def scalar(x): return -(32/(3*q2))*(2*x-s+2*q2/x),-(32/(3*q2))*(2-2*q2/x**2),K*De(x)/x**2,K*(s/x**2-2*q2/x**3),K*(-2*s/x**3+6*q2/x**4),-64*s/q2,0
def tensor(x): return 0,0,0,0,0,(64/q2)*(2*x-s),128/q2
def basis(n,x):
    D=De(x); out=[]
    for e in ((1,) if n==1 else (1,-1)):
        sig=-s+e*np.sqrt(s*s+3*(n*n-1)*q2); T=12*q2/(sig+2*s)
        for Y,Z in ((1,0),(0,1)): Yp=x*Z/D; Zp=(n*n/x+sig/x**2+3*q2/x**3)*Y; Ypp=(Z+x*Zp)/D-x*Z*(2*x-s)/D**2; out.append([T*(Y+x*Yp),T*(2*Yp+x*Ypp),2*q*Y,2*q*Yp])
    return np.array(out,complex).T
base=(xm+xp)/2+1j*0.8*xp; loops=[]
for c,r in ((0,xm/2),(xm,min(xm,xp-xm)/2),(xp,(xp-xm)/2)): a=c+1j*r; loops.append([line(base,a),circ(c,a),line(a,base)])
for n in (1,2,3):
    B1,B2=basis(n,base),basis(n+1,base); P1,P2=np.linalg.pinv(B1),np.linalg.inv(B2); vec={}
    for nm,mode,sg in (('s',scalar,1),('t',tensor,-1)):
        Ts=[ode(rhs(sg*2*n,2*n+2,mode),l,np.eye(8)) for l in loops]
        for i in range(B1.shape[1]//2):
            for j in (0,1):
                A=[];R=[]
                for T in Ts:
                    a=(P1@T[:4,:4]@B1)[2*i:2*i+2,2*i:2*i+2]; b=(P2@T[4:,4:]@B2)[2*j:2*j+2,2*j:2*j+2]; c=(P2@T[4:,:4]@B1)[2*j:2*j+2,2*i:2*i+2]; A.append(np.kron(np.eye(2),a.T)-np.kron(b,np.eye(2))); R.append(c.ravel())
                A,R=np.vstack(A),np.concatenate(R); vec[nm,i,j]=(R-A@np.linalg.lstsq(A,R,rcond=1e-10)[0],np.linalg.norm(R))
    for i in range(B1.shape[1]//2):
        for j in (0,1):
            (a,na),(b,nb)=vec['s',i,j],vec['t',i,j]; r=np.vdot(b,a)/np.vdot(b,b); par=np.linalg.norm(a-r*b)/np.linalg.norm(a)
            report('level %d%s -> %d%s: relative size of the obstruction %.1e; ratio scalar/tensor %.7f (parallel to %.0e)'%(n,'+-'[i],n+1,'+-'[j],np.linalg.norm(a)/na,r.real,par),abs(r-1/3)<1e-5 and par<1e-4)
print('ALL PASS' if allok else 'SOME FAIL','%.0f s'%(time.time()-t0))
