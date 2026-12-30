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
def system(par,l,n):
    Lv=l*(l+1); g_,w=np.polynomial.legendre.leggauss(2*n+10); x=(g_+1)/2; w=w/2; ms=np.sqrt(w)*x
    D=[np.array([Ch.Chebyshev.basis(k).deriv(q)(g_)*2**q if q else Ch.Chebyshev.basis(k)(g_) for k in range(n+1)]).T for q in range(3)]
    fn=fe if par=='even' else fo; N=len(fn)
    T=[[(x**2)[:,None]*sum(np.broadcast_to(np.asarray(fn[i][j][q](x,Lv),float),x.shape)[:,None]*D[q] for q in range(3)) for j in range(N)] for i in range(N)]
    keep=list(range(N))
    if par=='even' and l==1: T[3]=[T[3][j]-T[4][j] for j in keep]; keep=[0,1,2,3]
    if par=='even' and l==0: keep=[0,1,3]
    if par=='odd' and l==1: keep=[0]
    sc=[1,1,1/np.sqrt(max(Lv,1)),1,1/max(Lv,1)] if par=='even' else [1/np.sqrt(Lv),1/Lv]
    TT=np.block([[ms[:,None]*T[i][j]*sc[j]/sc[i] for j in keep] for i in keep]); Q,Rf=np.linalg.qr(ms[:,None]*D[0]); return TT @ np.kron(np.eye(len(keep)),np.linalg.inv(Rf))
for par in ('even','odd'):
    for l in list(range(0,9))+[15,30]:
        if par=='odd' and l==0: continue
        print(par,'l=%2d'%l,' | '.join(' '.join('%.3e'%v for v in np.linalg.svd(system(par,l,n),compute_uv=False)[::-1][:2]) for n in (16,32,64)),flush=True)
