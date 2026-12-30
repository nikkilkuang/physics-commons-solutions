# Own brute-force check of (4.5)-(4.7), (A.7) and the eliminations.
# Y is a general eigenfunction: Delta_Omega Y = -L Y with symbolic L. Jets are used, so the check is exact.
import sympy as sp
from functools import lru_cache
r,th,ph,L,t=sp.symbols('r theta phi L t')
S,C=sp.sin(th),sp.cos(th)
f=1-2/r
# jets of Y: Y[i,j]=d_th^i d_ph^j Y, i in {0,1}; Y_2j eliminated
Ys={}
def Y(i,j):
    if i>=2: raise ValueError
    if (i,j) not in Ys: Ys[(i,j)]=sp.Symbol('Y_%d_%d'%(i,j))
    return Ys[(i,j)]
fn_names=['A','B','I','J','G','P','Q','a','b','p']
Fs={}
def F(n,k):
    if (n,k) not in Fs: Fs[(n,k)]=sp.Symbol('%s_%d'%(n,k))
    return Fs[(n,k)]
for i in range(2):
    for j in range(10): Y(i,j)
for n in fn_names:
    for k in range(7): F(n,k)
def dY_th(i,j):
    if i==0: return Y(1,j)
    return -(C/S*Y(1,j)+Y(0,j+2)/S**2+L*Y(0,j))
def D(e,x):
    e=sp.sympify(e)
    if x is t: return sp.Integer(0)
    out=sp.diff(e,x)
    fs=e.free_symbols
    if x is r:
        for (n,k),s in list(Fs.items()):
            if s in fs: out+=sp.diff(e,s)*F(n,k+1)
    elif x is th:
        for (i,j),s in list(Ys.items()):
            if s in fs: out+=sp.diff(e,s)*dY_th(i,j)
    elif x is ph:
        for (i,j),s in list(Ys.items()):
            if s in fs: out+=sp.diff(e,s)*Y(i,j+1)
    return out
X=[t,r,th,ph]
g=sp.diag(f,1/f,r**2,r**2*S**2); gi=g.inv()
def simp(e):
    e=sp.together(sp.expand(e))
    e=sp.expand(sp.numer(e))/sp.factor(sp.denom(e))
    e=sp.expand(sp.numer(e).subs(C**2,1-S**2)) if False else sp.simplify(e)
    return e
Gam=[[[sum(gi[a,d]*(D(g[d,b],X[c])+D(g[d,c],X[b])-D(g[b,c],X[d])) for d in range(4))/2 for c in range(4)] for b in range(4)] for a in range(4)]
Gam=[[[sp.simplify(Gam[a][b][c]) for c in range(4)] for b in range(4)] for a in range(4)]
def cov(T,rank):
    # T: dict multiindex-> expr (all lower); returns dict with last index derivative
    import itertools
    out={}
    for idx in itertools.product(range(4),repeat=rank):
        for c in range(4):
            e=D(T[idx],X[c])
            for pos in range(rank):
                for d in range(4):
                    if Gam[d][idx[pos]][c]!=0:
                        j=list(idx); j[pos]=d
                        e-=Gam[d][idx[pos]][c]*T[tuple(j)]
            out[idx+(c,)]=sp.expand(e)
    return out
def dric_dein(k):
    # returns DRic, DR, DEin at Ricci-flat metric using the printed formula in Section 3 (which I verified by hand)
    T={(i,j):k[i,j] for i in range(4) for j in range(4)}
    d1=cov(T,2); d2=cov(d1,3)     # d2[i,j,c,e]= nabla_e nabla_c k_ij
    tr=sum(gi[i,i]*k[i,i] for i in range(4))
    ttr=sp.expand(tr)
    dtr={(i,):D(ttr,X[i]) for i in range(4)}
    ddtr=cov(dtr,1)
    R=sp.zeros(4)
    for i in range(4):
        for j in range(4):
            e=0
            for l in range(4):
                e+=gi[l,l]*(-d2[(i,j,l,l)]+d2[(j,l,i,l)]+d2[(i,l,j,l)])
            e-=ddtr[(i,j)]
            R[i,j]=e/2
    DR=sum(gi[i,i]*R[i,i] for i in range(4))
    return R,DR,(R-DR*g/2)
def alt_dric(k):
    # independent: linearise the Ricci tensor through the variation of the Christoffel symbols of g+eps k
    # dGamma^a_bc = 1/2 g^ad (nabla_b k_dc + nabla_c k_db - nabla_d k_bc)
    T={(i,j):k[i,j] for i in range(4) for j in range(4)}
    d1=cov(T,2)
    dG={}
    for a in range(4):
        for b in range(4):
            for c in range(4):
                dG[(a,b,c)]=sp.Rational(1,2)*g[a,a]*0+sp.Rational(1,2)*(d1[(a,c,b)]+d1[(a,b,c)]-d1[(b,c,a)]) # lowered first index
    dd=cov(dG,3)
    R=sp.zeros(4)
    for b in range(4):
        for c in range(4):
            R[b,c]=sum(gi[a,a]*(dd[(a,b,c,a)]-dd[(a,a,b,c)]) for a in range(4))
    return R
# covector dY = (Y_th, Y_ph); rotated gradient *dY: (star w)_th = -w_ph/S , (star w)_ph = S w_th  (one orientation)
Y0=Y(0,0)
dYv=[Y(1,0),Y(0,1)]
sdY=[-Y(0,1)/S, S*Y(1,0)]
Om=sp.diag(1,S**2)
def sphere_cov(w):
    # nabla_b w_a on round sphere
    G=[[[0,0],[0,-S*C]],[[0,C/S],[C/S,0]]]
    x=[th,ph]
    M=sp.zeros(2)
    for a in range(2):
        for b in range(2):
            M[a,b]=D(w[a],x[b])-sum(G[d][a][b]*w[d] for d in range(2))
    return M
HessY=sphere_cov(dYv); HessY=sp.simplify(HessY)
LS=sphere_cov(sdY); LieS=sp.simplify(LS+LS.T)
print('Hess symmetric:',sp.simplify(HessY-HessY.T)==sp.zeros(2),' trace Hess=-LY:',sp.simplify(HessY[0,0]+HessY[1,1]/S**2+L*Y0)==0, ' trace LieS=0:',sp.simplify(LieS[0,0]+LieS[1,1]/S**2)==0)
def build(A=0,B=0,I=0,J=0,G=0,P=0,Q=0):
    k=sp.zeros(4)
    k[0,0]=2*A*Y0*f; k[1,1]=B*Y0/f
    for a in range(2):
        k[1,2+a]=I*dYv[a]+P*sdY[a]; k[2+a,1]=k[1,2+a]
        for b in range(2):
            k[2+a,2+b]=r**2*(J*Y0*Om[a,b]+G*HessY[a,b]+Q*LieS[a,b])
    return k
def Lie(xi):
    T={(i,):xi[i] for i in range(4)}
    d=cov(T,1)
    M=sp.zeros(4)
    for i in range(4):
        for j in range(4): M[i,j]=d[(i,j)]+d[(j,i)]
    return M
# ---- (4.5)
a_,b_,p_=F('a',0),F('b',0),F('p',0)
xi=[0,a_*Y0,b_*dYv[0]+p_*r**2*sdY[0],b_*dYv[1]+p_*r**2*sdY[1]]
lhs=Lie(xi)
fp=2/r**2
rhs=build(A=fp*a_/2,B=2*f*F('a',1)+fp*a_,I=a_+F('b',1)-2*b_/r,J=2*f/r*a_,G=2*b_/r**2,P=r**2*F('p',1),Q=p_)
print('(4.5) exact:',sp.simplify(lhs-rhs)==sp.zeros(4))
# ---- (4.6)
A,B,J=[ [F(n,k) for k in range(4)] for n in 'ABJ']
k=build(A=A[0],B=B[0],J=J[0])
R1,DR,E=dric_dein(k)
R2=alt_dric(k)
print('two ways of DRic agree (even):',sp.simplify(R1-R2)==sp.zeros(4))
Ett=f*J[2]+(3*f/r+fp/2)*J[1]-(L-2)/(2*r**2)*J[0]-f/r*B[1]-(f/r**2+fp/r+L/(2*r**2))*B[0]
Err=2*f/r*A[1]-L/r**2*A[0]+(f/r+fp/2)*J[1]-(L-2)/(2*r**2)*J[0]-(f/r**2+fp/r)*B[0]
Ert=-A[1]+(1/r-fp/(2*f))*A[0]+(1/(2*r)+fp/(4*f))*B[0]-J[1]/2
Etf=-(A[0]+B[0]/2)/r**2
print('E_tautau:',sp.simplify(E[0,0]-Ett*f*Y0)==0,' E_rr:',sp.simplify(E[1,1]-Err*Y0/f)==0,' E_rtheta:',[sp.simplify(E[1,2+a]-Ert*dYv[a])==0 for a in range(2)])
ES=E[2:4,2:4]
tr=(ES[0,0]+ES[1,1]/S**2)/2
ESt=ES-tr*Om
Ht=HessY+L/2*Y0*Om
print('E_tf:',sp.simplify(ESt-r**2*Etf*Ht)==sp.zeros(2),' tau-mixed zero:',[sp.simplify(E[0,i])==0 for i in (1,2,3)])
# ---- (4.7)
k=build(P=F('P',0))
R1,DR,E=dric_dein(k); R2=alt_dric(k)
print('two ways of DRic agree (odd):',sp.simplify(R1-R2)==sp.zeros(4))
print('(4.7):',[sp.simplify(E[1,2+a]-(L-2)/(2*r**2)*F('P',0)*sdY[a])==0 for a in range(2)])
# ---- (A.7)
def sphere_div(T):
    G=[[[0,0],[0,-S*C]],[[0,C/S],[C/S,0]]]
    x=[th,ph]; Oi=[1,1/S**2]
    out=[]
    for b in range(2):
        e=0
        for a in range(2):
            e+=Oi[a]*(D(T[a,b],x[a])-sum(G[d][a][a]*T[d,b]+G[d][b][a]*T[a,d] for d in range(2)))
        out.append(sp.simplify(e))
    return out
d1=sphere_div(LieS); d2=sphere_div(Ht)
print('(A.7):',[sp.simplify(d1[a]-(2-L)*sdY[a])==0 for a in range(2)],[sp.simplify(d2[a]-(1-L/2)*dYv[a])==0 for a in range(2)])
# ---- eliminations
Bf=sp.Function('B')(r); Af=sp.Function('A')(r); Jf=sp.Function('J')(r)
def sub(e,A_,B_,J_,Lv=None):
    m={}
    for k in range(4):
        m[F('A',k)]=sp.diff(A_,r,k) if k else A_
        m[F('B',k)]=sp.diff(B_,r,k) if k else B_
        m[F('J',k)]=sp.diff(J_,r,k) if k else J_
    e=e.xreplace(m)
    if Lv is not None: e=e.subs(L,Lv)
    return e
print('l>=2: 2E_rtheta=B\'+f\'/f B-J\':',sp.simplify(2*sub(Ert,-Bf/2,Bf,Jf)-(Bf.diff(r)+fp/f*Bf-Jf.diff(r)))==0)
Jp=Bf.diff(r)+fp/f*Bf
Jsol=(r**2*fp*Bf.diff(r)+(L-2*f+r**2*fp**2/f)*Bf)/(L-2)
e=2*r**2*sub(Err,-Bf/2,Bf,Jf)
e=e.subs(Jf.diff(r),Jp)
print('l>=2: 2r^2E_rr:',sp.simplify(e-(r**2*fp*Bf.diff(r)+(L-2*f+r**2*fp**2/f)*Bf-(L-2)*Jf))==0)
e=sub(Ett,-Bf/2,Bf,Jf)
e=e.subs(Jf.diff(r,2),sp.diff(Jp,r)).subs(Jf.diff(r),Jp).subs(Jf,Jsol)
target=sp.diff(r**2*f*Bf.diff(r),r)/r**2-(L/r**2+fp**2/f)*Bf
print('l>=2: E_tautau:',sp.simplify(e-target)==0)
e1=2*r*(r-2)*sub(Ert,Af,Bf,sp.Integer(0),2); e2=r**2*sub(Err,Af,Bf,sp.Integer(0),2)
print('l=1:',sp.simplify(e1-(-2*r*(r-2)*Af.diff(r)+2*(r-3)*Af+(r-1)*Bf))==0,sp.simplify(e2-(2*(r-2)*Af.diff(r)-2*Af-Bf))==0,sp.simplify((r-1)*e2+e1+2*((r-2)*Af.diff(r)+2*Af))==0)
e1=r**2*sub(Ett,Af,Bf,sp.Integer(0),0); e2=r**2*sub(Err,Af,Bf,sp.Integer(0),0)
print('l=0:',sp.simplify(e1+sp.diff((r-2)*Bf,r))==0,sp.simplify(e2-(2*(r-2)*Af.diff(r)-Bf))==0)
