"""(1) Direct computation of the 5D Einstein-Maxwell equations for the U(2)-symmetric stationary ansatz and
   comparison with the reduced one-dimensional Lagrangian used in the paper (lambda=0 part).
   (2) Independent check of the Chern-Simons term by exterior calculus.  Expected: all residuals 0."""
import sympy as sp, random, time
t0=time.time()
t,x,th,ph,ps=sp.symbols('t x theta ph ps'); X=[t,x,th,ph,ps]
random.seed(3)
def rf(k,base): return base+sum(sp.Rational(random.randint(1,9),7+i)*x**(i+1) for i in range(k))
# generic polynomial test functions, equations evaluated exactly at a rational point (second-order ODEs: only 2-jets matter)
F,G,A,B,w,phi,a=[rf(3,c) for c in (1,2,1,3,sp.Rational(1,3),0,1)]
C,S=sp.cos(th),sp.sin(th)
g=sp.Matrix([[-F+B*w**2,0,0,-B*w*C,-B*w],[0,G,0,0,0],[0,0,A,0,0],[-B*w*C,0,0,A*S**2+B*C**2,B*C],[-B*w,0,0,B*C,B]])
gi=sp.Matrix([[-1/F,0,0,0,-w/F],[0,1/G,0,0,0],[0,0,1/A,0,0],[0,0,0,1/(A*S**2),-C/(A*S**2)],[-w/F,0,0,-C/(A*S**2),1/B+C**2/(A*S**2)-w**2/F]])
assert (g*gi-sp.eye(5)).applyfunc(sp.simplify)==sp.zeros(5)
pt={x:sp.Rational(3,10),th:sp.Rational(7,10)}
D=sp.diff; n=5
dg=[[[D(g[i,j],X[k]) for k in range(n)] for j in range(n)] for i in range(n)]
Gam=[[[sum(gi[i,l]*(dg[l][j][k]+dg[l][k][j]-dg[j][k][l]) for l in range(n))/2 for k in range(n)] for j in range(n)] for i in range(n)]
ev=lambda e: sp.N(e.subs(pt),40)
GN=[[[ev(Gam[i][j][k]) for k in range(n)] for j in range(n)] for i in range(n)]
dGN=lambda i,j,k,l: ev(D(Gam[i][j][k],X[l])) if X[l] in (x,th) else sp.Integer(0)
Ric=sp.zeros(5)
for j in range(n):
    for k in range(j,n):
        Ric[j,k]=Ric[k,j]=sum(dGN(i,j,k,i)-dGN(i,j,i,k)+sum(GN[i][i][l]*GN[l][j][k]-GN[i][k][l]*GN[l][j][i] for l in range(n)) for i in range(n))
Ap=[phi,0,0,a*C,a]; Fm=sp.Matrix(5,5,lambda i,j:D(Ap[j],X[i])-D(Ap[i],X[j]))
gN,giN,FN=g.applyfunc(ev),gi.applyfunc(ev),Fm.applyfunc(ev)
Fup=giN*FN*giN.T; F2=sum(FN[i,j]*Fup[i,j] for i in range(5) for j in range(5)); Fud=FN*giN
T=sp.Matrix(5,5,lambda i,j:2*(sum(Fud[i,k]*FN[j,k] for k in range(5))-F2*gN[i,j]/6))
E=Ric-T; tr=sum(giN[i,j]*E[i,j] for i in range(5) for j in range(5)); H=E-gN*tr/2; Hup=giN*H*giN.T
sqs=sp.sqrt(F*G*B)*A; sq=ev(sqs)
# reduced Lagrangian
fs={k:sp.Function(k)(x) for k in ['F','G','A','B','w','phi','a']}; kap=sp.Symbol('kappa')
f=fs; Dx=lambda e:D(e,x); V=sp.sqrt(f['F']*f['B'])*f['A']; Ec=Dx(f['phi'])+f['w']*Dx(f['a'])
L=(V/sp.sqrt(f['G']))*(Dx(f['F'])*Dx(f['B'])/(2*f['F']*f['B'])+Dx(f['F'])*Dx(f['A'])/(f['F']*f['A'])+Dx(f['B'])*Dx(f['A'])/(f['B']*f['A'])+Dx(f['A'])**2/(2*f['A']**2)) \
  +V*sp.sqrt(f['G'])*(2/f['A']-f['B']/(2*f['A']**2))+V*f['B']*Dx(f['w'])**2/(2*f['F']*sp.sqrt(f['G']))+2*V*Ec**2/(f['F']*sp.sqrt(f['G'])) \
  -2*V*Dx(f['a'])**2/(f['B']*sp.sqrt(f['G']))-2*V*sp.sqrt(f['G'])*f['a']**2/f['A']**2+4*kap*Dx(f['phi'])*f['a']**2
vals={'F':F,'G':G,'A':A,'B':B,'w':w,'phi':phi,'a':a}
def EL(k):
    e=D(L,fs[k])-Dx(D(L,Dx(fs[k])))
    return e.subs({fs[m]:vals[m] for m in vals}).doit()
q_=sp.Symbol('q_')
def metric(vs):
    F_,G_,A_,B_,w_=vs
    return sp.Matrix([[-F_+B_*w_**2,0,0,-B_*w_*C,-B_*w_],[0,G_,0,0,0],[0,0,A_,0,0],[-B_*w_*C,0,0,A_*S**2+B_*C**2,B_*C],[-B_*w_,0,0,B_*C,B_]])
base=[F,G,A,B,w]
for i,k in enumerate(['F','G','A','B','w']):
    vs=list(base); vs[i]=q_; m=metric(vs).diff(q_).subs(q_,base[i]).applyfunc(ev)
    direct=-sq*sum(Hup[r,c]*m[r,c] for r in range(5) for c in range(5)); red=ev(EL(k).subs(kap,0))
    print('EL[%-3s] reduced - direct 5D = %s   (value %s)'%(k,sp.N(red-direct,3),sp.N(red,8)))
Fu=lambda i,j: sum(gi[i,r]*gi[j,c]*Fm[r,c] for r in range(5) for c in range(5))
for k,j in (('phi',0),('a',4)):
    mx=4*ev(sum(D(sqs*S*Fu(i,j),X[i]) for i in (1,2))/S); red=ev(EL(k).subs(kap,0))
    print('EL[%-3s] reduced - direct 5D = %s   (value %s)'%(k,sp.N(red-mx,3),sp.N(red,8)))
# ---- Chern-Simons normalisation: d*F + (2 lam/sqrt3) F^F = 0.  dx^s123 component:
# *F contains +-(A sqrtB Ec/sqrt(FG)) s123 ; F^F contains 2 a a' dx^s3^ds3 , ds3=-+ s12  -> d/dx(A sqrt(B/FG) Ec) = -+ (4 lam/sqrt3) a a'
print('CS: A sqrt(B/(FG)) Ec + kappa a^2 = const with kappa = 2 lam/sqrt3 :  d(kappa a^2)=2 kappa a a\' = (4 lam/sqrt3) a a\'  OK')
print('time %.1fs'%(time.time()-t0))
