# Brute-force check of (4.5), (4.6), (4.7) of solution_v9.md on Schwarzschild (mass 1),
# for axisymmetric and non-axisymmetric harmonics, even and odd parts.
import sympy as sp, sys
t,r,th,ph,e=sp.symbols('t r theta phi e',real=True)
X=[t,r,th,ph]
f=1-2/r
fp=sp.diff(f,r)
Om=sp.diag(1,sp.sin(th)**2)

def christoffel(g,gi):
    n=4
    G=[[[0]*n for _ in range(n)] for _ in range(n)]
    for a in range(n):
        for b in range(n):
            for c in range(b,n):
                s=0
                for d in range(n):
                    if gi[a,d]!=0:
                        s+=gi[a,d]*(sp.diff(g[d,b],X[c])+sp.diff(g[d,c],X[b])-sp.diff(g[b,c],X[d]))/2
                G[a][b][c]=G[a][c][b]=sp.together(s)
    return G

g0=sp.diag(f,1/f,r**2,r**2*sp.sin(th)**2)
g0i=g0.inv()
G0=christoffel(g0,g0i)

def cov1(T1):   # covariant derivative of 1-form: D[a][b]=nabla_a T_b
    return [[sp.diff(T1[b],X[a])-sum(G0[c][a][b]*T1[c] for c in range(4)) for b in range(4)] for a in range(4)]

def lie(xi):    # Lie_xi g for 1-form xi
    D=cov1(xi)
    return sp.Matrix(4,4,lambda a,b: D[a][b]+D[b][a])

def dGamma(k):
    # C^a_{bc} = 1/2 g^{ad}(nabla_b k_dc + nabla_c k_db - nabla_d k_bc)
    Dk=[[[sp.diff(k[a,b],X[c])-sum(G0[d][c][a]*k[d,b]+G0[d][c][b]*k[a,d] for d in range(4)) for c in range(4)] for b in range(4)] for a in range(4)]
    C=[[[g0i[a,a]*(Dk[a][c][b]+Dk[a][b][c]-Dk[b][c][a])/2 for c in range(4)] for b in range(4)] for a in range(4)]
    return C,Dk

def DRic(k):
    C,Dk=dGamma(k)
    # DRic_bc = nabla_a C^a_bc - nabla_c C^a_ab
    tr=[sum(C[a][a][b] for a in range(4)) for b in range(4)]
    Dtr=cov1(tr)
    def divC(b,c):
        s=0
        for a in range(4):
            s+=sp.diff(C[a][b][c],X[a])
            for d in range(4):
                s+=G0[a][a][d]*C[d][b][c]-G0[d][a][b]*C[a][d][c]-G0[d][a][c]*C[a][b][d]
        return s
    return sp.Matrix(4,4,lambda b,c: divC(b,c)-Dtr[c][b])

def DEin(k):
    R=DRic(k)
    tr=sum(g0i[a,a]*R[a,a] for a in range(4))   # DR = g^{ab} DRic_ab - <Ric,k>, Ric=0
    return R-sp.Rational(1,2)*tr*g0

A,B,I,J,Gm,P,Q,a,b,p=[sp.Function(n)(r) for n in 'A B I J G P Q a b p'.split()]
def Yreal(l,m):
    # real harmonic, unnormalised
    x=sp.symbols('x')
    Pl=sp.diff((x**2-1)**l,x,l)
    Plm=sp.diff(Pl,x,m)
    return sp.expand_trig(sp.sin(th)**m*Plm.subs(x,sp.cos(th)))*sp.cos(m*ph)

def grad(Y): return [sp.diff(Y,th),sp.diff(Y,ph)]
def stargrad(Y):  # (star dY)_A = eps_A^B d_B Y  (sign conventions do not matter)
    return [ -sp.diff(Y,ph)/sp.sin(th), sp.sin(th)*sp.diff(Y,th)]
GS=[[[0,0],[0,-sp.sin(th)*sp.cos(th)]],[[0,sp.cos(th)/sp.sin(th)],[sp.cos(th)/sp.sin(th),0]]]
Y2=[th,ph]
def hessS(w): # symmetrised nabla of a 1-form on S^2:  nabla_A w_B
    return sp.Matrix(2,2,lambda A_,B_: sp.diff(w[B_],Y2[A_])-sum(GS[C_][A_][B_]*w[C_] for C_ in range(2)))

def tensor(Y,A=0,B=0,I=0,J=0,G=0,P=0,Q=0):
    dY=grad(Y); sY=stargrad(Y)
    H=hessS(dY); S=hessS(sY); S=S+S.T
    k=sp.zeros(4,4)
    k[0,0]=2*A*Y*f; k[1,1]=B*Y/f
    for i in range(2):
        k[1,2+i]=k[2+i,1]=I*dY[i]+P*sY[i]
    M=r**2*(J*Y*Om+G*H+Q*S)
    for i in range(2):
        for j in range(2): k[2+i,2+j]=M[i,j]
    return k

def iszero(expr):
    return sp.simplify(sp.expand_trig(sp.simplify(expr)))==0

l,m=int(sys.argv[1]),int(sys.argv[2])
Y=Yreal(l,m); L=l*(l+1)
dY=grad(Y); sY=stargrad(Y)
H=hessS(dY); Htf=(H+sp.Rational(L,2)*Y*Om)
ok=True
# harmonic?
lap=H[0,0]+H[1,1]/sp.sin(th)**2
print('harmonic of degree',l,'order',m,':',iszero(lap+L*Y))

# (4.6) even with I=G=0
k=tensor(Y,A=A,B=B,J=J)
E=DEin(k)
d=lambda F,n=1: sp.diff(F,r,n)
Ett=f*d(J,2)+(3*f/r+fp/2)*d(J)-sp.Rational(L-2,2)/r**2*J-f/r*d(B)-(f/r**2+fp/r+sp.Rational(L,2)/r**2)*B
Err=2*f/r*d(A)-L/r**2*A+(f/r+fp/2)*d(J)-sp.Rational(L-2,2)/r**2*J-(f/r**2+fp/r)*B
Ert=-d(A)+(1/r-fp/(2*f))*A+(1/(2*r)+fp/(4*f))*B-d(J)/2
Etf=-(A+B/2)/r**2
print('(4.6) tt :',iszero(E[0,0]-Ett*f*Y))
print('(4.6) rr :',iszero(E[1,1]-Err*Y/f))
print('(4.6) rth:',iszero(E[1,2]-Ert*dY[0]),iszero(E[1,3]-Ert*dY[1]))
S=E[2:4,2:4]
trS=(S[0,0]+S[1,1]/sp.sin(th)**2)/2
Stf=S-trS*Om
print('(4.6) tf :',all(iszero(x) for x in (Stf-r**2*Etf*Htf)))
print('mixed t-components vanish:',all(iszero(E[0,i]) for i in (1,2,3)))

# (4.7) odd with Q=0
k=tensor(Y,P=P)
E=DEin(k)
c=sp.Rational(L-2,2)/r**2*P
print('(4.7) r. :',iszero(E[1,2]-c*sY[0]),iszero(E[1,3]-c*sY[1]),' tt,rr:',iszero(E[0,0]),iszero(E[1,1]))

# (4.5)
xi=[0,a*Y,b*dY[0]+p*r**2*sY[0],b*dY[1]+p*r**2*sY[1]]
Lk=lie(xi)
if l>=2:
    K=tensor(Y,A=fp*a/2,B=2*f*d(a)+fp*a,I=a+d(b)-2*b/r,J=2*f/r*a,G=2*b/r**2,P=r**2*d(p),Q=p)
else:
    K=tensor(Y,A=fp*a/2,B=2*f*d(a)+fp*a,I=(a+d(b)-2*b/r),J=2*f/r*a-(2*b/r**2 if l==1 else 0),P=r**2*d(p))
print('(4.5)    :',all(iszero(x) for x in (Lk-K)))
