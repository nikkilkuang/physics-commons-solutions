# Proposition 4.3 numerically: L_0 on de Sitter in static coordinates f=1-r^2, all modes, symbolic L; then smallest singular values.
import sympy as sp, io, contextlib, pickle, random, numpy as np
src=open('s1_modes.py').read().split("# ---- (4.5)")[0].replace("f=1-2/r","f=1-r**2")
with contextlib.redirect_stdout(io.StringIO()): exec(src)
def L0_op(k):
    T={(i,j):k[i,j] for i in range(4) for j in range(4)}; d1=cov(T,2)
    w=[sp.expand(sum(gi[a,a]*d1[(a,b,a)] for a in range(4))) for b in range(4)]
    R=alt_dric(k); tr=sum(gi[i,i]*k[i,i] for i in range(4)); DR=sum(gi[i,i]*R[i,i] for i in range(4))-3*tr
    return R-DR*g/2-6*k+3*k-Lie(w)/2
def coef(e,s): return sp.simplify(sp.diff(sp.expand(e),s))
k=build(A=F('A',0),B=F('B',0),I=F('I',0),J=F('J',0),G=F('G',0)); E=L0_op(k)
ev=[coef(E[0,0],Y(0,0))/(2*f),coef(E[1,1],Y(0,0))*f,coef(E[1,3],Y(0,1)),coef(E[3,3],Y(0,0))/(r**2*S**2),coef(E[2,3],Y(1,1))/r**2]
k=build(P=F('P',0),Q=F('Q',0)); E=L0_op(k); c0=coef(LieS[0,1],Y(0,2)); od=[coef(E[1,3],Y(1,0))/S,sp.simplify(coef(E[2,3],Y(0,2))/r**2/c0)]
# regular variables: 2A=p+f q, B=p-f q ; I=r*Ih, P=r*Ph
names=['p','q','I','J','G']; Jt={(n,k):sp.Symbol('%s_%d'%(n,k)) for n in names+['P','Q'] for k in range(3)}
def jet(c0_,n):
    c=[sp.diff(c0_,r,k) for k in range(3)]; b=[Jt[(n,k)] for k in range(3)]; return [c[0]*b[0],c[1]*b[0]+c[0]*b[1],c[2]*b[0]+2*c[1]*b[1]+c[0]*b[2]]
o=sp.Integer(1); A_=[(a+b)/2 for a,b in zip(jet(o,'p'),jet(f,'q'))]; B_=[a-b for a,b in zip(jet(o,'p'),jet(f,'q'))]
sub={}
for nm,j in zip(['A','B','I','J','G','P','Q'],[A_,B_,jet(r,'I'),jet(o,'J'),jet(o,'G'),jet(r,'P'),jet(o,'Q')]):
    for q in range(3): sub[F(nm,q)]=j[q]
ev=[sp.expand(sp.sympify(e).xreplace(sub)) for e in ev]; od=[sp.expand(sp.sympify(e).xreplace(sub)) for e in od]
new=[(2*ev[0]+ev[1])/2,(2*ev[0]-ev[1])/(2*f),ev[2]/r,ev[3],ev[4]]; newo=[od[0]/r,od[1]]
def tab(es,ns): return [[[sp.factor(sp.simplify(sp.diff(sp.expand(e),Jt[(n,q)]))) for q in range(3)] for n in ns] for e in es]
Ce=tab(new,names); Co=tab(newo,['P','Q'])
print('poles at r=1:',[(i,j,q) for i in range(5) for j in range(5) for q in range(3) if sp.limit(Ce[i][j][q]*(r-1),r,1)!=0])
fe=[[[sp.lambdify((r,L),e,'numpy') for e in c] for c in row] for row in Ce]; fo=[[[sp.lambdify((r,L),e,'numpy') for e in c] for c in row] for row in Co]

from numpy.polynomial import chebyshev as Ch
def const(l,n,nu,par='even'):
    """sup |u|_{L2,nu}/|L_0 u|_{L2,nu-2}, exact pointwise norm |k|^2 integrated over the sphere: 4A^2+B^2+2 L f I^2/r^2+2 J^2 (l=1)"""
    Lv=l*(l+1); g_,w=np.polynomial.legendre.leggauss(3*n+20); x=(g_+1)/2; w=w/2; F=1-x**2
    D=[np.array([Ch.Chebyshev.basis(k).deriv(q)(g_)*2**q if q else Ch.Chebyshev.basis(k)(g_) for k in range(n+1)]).T for q in range(3)]
    m1=np.sqrt(w*x**(-2*nu-1)); keep=[0,1,2,3]
    T=[[sum(np.broadcast_to(np.asarray(fe[i][j][q](x,Lv),float),x.shape)[:,None]*D[q] for q in range(3)) for j in range(5)] for i in range(5)]
    T[3]=[T[3][j]-T[4][j] for j in range(5)]
    wt=[np.sqrt(2)*np.ones_like(x),np.sqrt(2)*F,np.sqrt(2*Lv*F),np.sqrt(2)*np.ones_like(x)]     # p, f q, I/r, J
    N=np.block([[ (m1*wt[i])[:,None]*D[0] if i==j else 0*D[0] for j in keep] for i in keep])
    R=np.block([[ (m1*x**2*wt[i])[:,None]*T[i][j] for j in keep] for i in keep])
    Q,Rf=np.linalg.qr(N); return 1/np.linalg.svd(R @ np.linalg.inv(Rf),compute_uv=False)[-1]
for nu in (-.5,-.1): print('de Sitter, l=1 even, nu=%.1f: constant'%nu,[round(const(1,n,nu),4) for n in (10,16,24,32)],flush=True)
