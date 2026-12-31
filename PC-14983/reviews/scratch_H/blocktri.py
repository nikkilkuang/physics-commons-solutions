# 2.1: compare j([d_x,v0]), j([x d_y,v0]), j([d_y,v0]) with v0 = v*+(degree 4,5 terms) and with v*
import sympy as sp, itertools
x,y=sp.symbols('x y')
c=sp.symbols('c1:4'); l=sp.symbols('l1:4',positive=True)
f=[y-ci*x**2 for ci in c]
P=sum(l[i]*sp.prod([f[j] for j in range(3) if j!=i]) for i in range(3))
Q=2*x*sum(c[i]*l[i]*sp.prod([f[j] for j in range(3) if j!=i]) for i in range(3))
# general terms of degree 4 and 5: x^a y^b d_x has degree a+2b-1, x^a y^b d_y degree a+2b-2
hp=[];hq=[];syms=[]
for a in range(8):
    for b in range(5):
        if a+2*b-1 in (4,5): s=sp.Symbol(f'p_{a}_{b}'); syms.append(s); hp.append(s*x**a*y**b)
        if a+2*b-2 in (4,5): s=sp.Symbol(f'q_{a}_{b}'); syms.append(s); hq.append(s*x**a*y**b)
P0=P+sum(hp); Q0=Q+sum(hq)
def br(A,B): # [A,B]=DB*A-DA*B
    return [sp.expand(sp.diff(B[k],x)*A[0]+sp.diff(B[k],y)*A[1]-sp.diff(A[k],x)*B[0]-sp.diff(A[k],y)*B[1]) for k in (0,1)]
mons=[(0,a,b,a+2*b-1) for a in range(5) for b in range(3) if a+2*b-1<=2]+[(1,a,b,a+2*b-2) for a in range(5) for b in range(3) if a+2*b-2<=2]
print('number of monomial fields of degree<=2:',len(mons))
def j(F):
    pol=[sp.Poly(F[0],x,y),sp.Poly(F[1],x,y)]
    return [pol[k].coeff_monomial(x**a*y**b) for (k,a,b,dg) in mons]
G3=[(sp.Integer(1),sp.Integer(0)),(sp.Integer(0),x),(sp.Integer(0),sp.Integer(1))]
W0=[j(br(g,(P0,Q0))) for g in G3]; Ws=[j(br(g,(P,Q))) for g in G3]
for k,n in enumerate(['d_x','x d_y','d_y']):
    d0=sorted({mons[i][3] for i in range(15) if sp.simplify(W0[k][i])!=0}); ds=sorted({mons[i][3] for i in range(15) if sp.simplify(Ws[k][i])!=0})
    diff=sorted({mons[i][3] for i in range(15) if sp.simplify(W0[k][i]-Ws[k][i])!=0})
    print(n,'degrees present for v0:',d0,' for v*:',ds,' degrees where they differ:',diff)
i1=[i for i in range(15) if mons[i][3]==1]; i2=[i for i in range(15) if mons[i][3]==2]
print('monomials of degree 1:',[mons[i][:3] for i in i1]); print('monomials of degree 2:',[mons[i][:3] for i in i2])
allsame=True; nz=0
for a in i1:
    for b,e in itertools.combinations(i2,2):
        M0=sp.Matrix([[W0[k][m] for k in range(3)] for m in (a,b,e)]); Ms=sp.Matrix([[Ws[k][m] for k in range(3)] for m in (a,b,e)])
        d0=sp.factor(M0.det()); ds=sp.factor(Ms.det())
        if sp.simplify(d0-ds)!=0: allsame=False; print('differ',a,b,e)
        if ds!=0: nz+=1
        # block triangular: first two vectors have no degree 1 component
        assert M0[0,0]==0 and M0[0,1]==0
print('all 3x3 determinants (degree 1,2,2) agree for v0 and v*:',allsame,'; number not identically 0:',nz)
