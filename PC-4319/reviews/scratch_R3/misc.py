import sympy as sp, numpy as np
from fractions import Fraction as F
from lin import lin_einstein
# 1. l=0 mode equations by brute force
ta,r,th,ph=sp.symbols('tau r theta phi',positive=True)
f=1-2/r; fp=sp.diff(f,r); A,B,J,a=[sp.Function(n)(r) for n in 'ABJa']
g=sp.diag(f,1/f,r**2,r**2*sp.sin(th)**2)
k=sp.diag(2*A*f,B/f,r**2*J,r**2*J*sp.sin(th)**2)
_,_,_,_,dE=lin_einstein(g,k,[ta,r,th,ph])
D=lambda e,n=1: sp.diff(e,r,n)
Ett=f*D(J,2)+(3*f/r+fp/2)*D(J)+J/r**2-f/r*D(B)-(f/r**2+fp/r)*B
Err=2*f/r*D(A)+(f/r+fp/2)*D(J)+J/r**2-(f/r**2+fp/r)*B
EO=f*D(A,2)+(f/r+3*fp/2)*D(A)-(f/(2*r)+fp/4)*D(B)-(f/r**2+fp/r-1/r**2)*B+f/2*D(J,2)+(f/r+fp/2)*D(J)
print('l=0:',[sp.simplify(e) for e in (dE[0,0]-Ett*f,dE[1,1]-Err/f,dE[2,2]-r**2*EO,dE[3,3]-r**2*EO*sp.sin(th)**2,dE[0,1],dE[1,2],dE[2,3])])
# 2. symbol eigenvalues on 4d symmetric tensors, xi unit
rng=np.random.default_rng(0); xi=rng.normal(size=4); xi/=np.linalg.norm(xi)
bas=[]
for i in range(4):
    for j in range(i,4):
        e=np.zeros((4,4)); e[i,j]=e[j,i]=1 if i==j else 2**-.5; bas.append(e)
def sig(k): return .5*k+.5*np.outer(xi,xi)*np.trace(k)-.5*(np.trace(k)-xi@k@xi)*np.eye(4)
M=np.array([[np.sum(b*sig(c)) for c in bas] for b in bas])
print('symbol: symmetric',np.allclose(M,M.T),' eigenvalues',np.round(np.linalg.eigvalsh(M),12))
# 3. exponents  (powers of m)
nu=F(-1,10); D_=F(1,3); r1=F(1,2); an=-nu
eps=D_+r1*(1-nu); print('eps_m exponent',eps,'= 5/6+|nu|/2:',F(5,6)+an/2)
print('E inside r1: r1^(2-nu):',r1*(2-nu),'>=eps',r1*(2-nu)>=eps,'; outside ~m: 1>=eps',1>=eps)
print('contraction m^-|nu| eps:',eps-an,' eps/m^|nu|:',eps-an)
main=1+D_; J3=2*eps-2*an; J2a=2*eps-2*an; J2b=eps+1+D_*(nu-1); 
J2_1=eps+1+D_*(1+nu); J2_2=eps+1+D_+r1*nu; J1out=2+D_-r1; J1ann=1+r1
print('main',main,' J3',J3,' J2(Z)',J2a,' J2 terms',J2_1,J2_2,J2b,'=3/2+|nu|/6:',F(3,2)+an/6,' J1 outer',J1out,' J1 annulus O(1) terms',J1ann,' mD*(m/r1):',1+D_+1-r1,' mD*D*r1:',1+2*D_+r1)
print('all errors >= 3/2:',all(x>=F(3,2) for x in (J3,J2a,J2_1,J2_2,J2b,J1out,J1ann,1+D_+1-r1,1+2*D_+r1)),'  3/2 > main:',F(3,2)>main, ' relative error exponent',F(3,2)-main)
print('Dr1*m/r1=mD <= r1^2:',1+D_>=1,'; m^3D^-2/r1 vs r1^2:',3-2*D_-r1>=1)
print('step2: m^(1-nu) r1^(nu-1):',(1-nu)-r1*(1-nu),' m^(1-nu) r1^(1+nu):',(1-nu)+r1*(1+nu))
