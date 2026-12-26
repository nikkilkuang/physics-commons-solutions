"""Exact evaluation of the 5D Einstein-Maxwell equations at a point, in the finite field F_P (P=2^127-1), for fields with two nilpotent parameters
   e (even perturbation, mask 1) and d (odd perturbation, mask 2), e^2=d^2=0.  Coordinates (t,x,a,b,c); on the unit S^3: z1=a, z2bar=b, z2=c, z1bar=(1-bc)/a,
   dOmega^2=dz1 dz1bar+dz2 dz2bar.  Functions are Taylor polynomials of total degree <=2 in the displacements of (x,a,b,c), coefficients in F_P[e,d]/(e^2,d^2)."""
P=2**127-1
inv=lambda a: pow(a%P,P-2,P)
fr=lambda a,b=1: a*inv(b)%P
MON=[(i,j,k,l) for i in range(3) for j in range(3) for k in range(3) for l in range(3) if i+j+k+l<=2]; IX={m:n for n,m in enumerate(MON)}; NM=len(MON)
TAB=[(4*i+mi,4*j+mj,4*IX[tuple(p+q for p,q in zip(a,b))]+(mi|mj)) for i,a in enumerate(MON) for j,b in enumerate(MON) if sum(a)+sum(b)<=2 for mi in range(4) for mj in range(4) if mi&mj==0]
class J:
    __slots__=('c',)
    def __init__(s,c): s.c=c
    def __add__(s,o):
        if isinstance(o,J): return J([(u+v)%P for u,v in zip(s.c,o.c)])
        c=list(s.c); c[0]=(c[0]+o)%P; return J(c)
    __radd__=__add__
    def __neg__(s): return J([-u%P for u in s.c])
    def __sub__(s,o): return s+(-o)
    def __rsub__(s,o): return (-s)+o
    def __mul__(s,o):
        if not isinstance(o,J): return J([u*o%P for u in s.c])
        r=[0]*(4*NM); A,B=s.c,o.c
        for i,j,k in TAB:
            if A[i] and B[j]: r[k]+=A[i]*B[j]
        return J([u%P for u in r])
    __rmul__=__mul__
    def inverse(s):
        i0=inv(s.c[0]); n=1-s*i0; r=t=J.const(1)                                   # n is nilpotent: degree<=2 in displacements, <=2 in (e,d)
        for _ in range(4): t=t*n; r=r+t
        return r*i0
    def D(s,m):                                                                     # derivative with respect to variable m=0..3 (valid through degree 1)
        r=[0]*(4*NM)
        for n,mo in enumerate(MON):
            if mo[m]:
                k=list(mo); k[m]-=1; k=IX[tuple(k)]
                for q in range(4): r[4*k+q]=s.c[4*n+q]*mo[m]%P
        return J(r)
    @staticmethod
    def const(v,mask=0): c=[0]*(4*NM); c[mask]=v%P; return J(c)
    @staticmethod
    def var(m,v): c=[0]*(4*NM); c[0]=v%P; e=[0]*4; e[m]=1; c[4*IX[tuple(e)]]=1; return J(c)
    @staticmethod
    def fun(m,j,mask=0):
        """function of variable m with value, first and second derivative j=(f,f',f''), multiplied by the nilpotent `mask`"""
        c=[0]*(4*NM); 
        for k in range(3): e=[0]*4; e[m]=k; c[4*IX[tuple(e)]+mask]=j[k]*(inv(2) if k==2 else 1)%P
        return J(c)
    def at(s): return s.c[:4]                                                       # value at the point: [1,e,d,ed]
ZERO=J([0]*(4*NM)); ONE=J.const(1)
def power(a,m2):                                                                    # a^(m2) at a=1 : exponent any field element
    return J.fun(1,(1,m2,m2*(m2-1)))
def residual(g,A3):
    """g: 5x5 metric (J), A3: potential divided by sqrt3 ; returns E_mn=R_mn-2(F_ma F_n^a-g_mn F^2/6) and M^n=nabla_m F^mn (divided by sqrt3) at the point"""
    R=range(5); der=lambda f,m: ZERO if m==0 else f.D(m-1)
    # inverse metric by Gauss-Jordan over the local ring
    M=[[g[i][j] for j in R]+[ONE if i==j else ZERO for j in R] for i in R]
    for i in R:
        k=next(k for k in range(i,5) if M[k][i].c[0]); M[i],M[k]=M[k],M[i]; p=M[i][i].inverse(); M[i]=[e*p for e in M[i]]
        for k in R:
            if k!=i and any(M[k][i].c): f=M[k][i]; M[k]=[u-f*v for u,v in zip(M[k],M[i])]
    gi=[r[5:] for r in M]
    dg=[[[der(g[i][j],m) for m in R] for j in R] for i in R]
    GL=[[[(dg[d][b][c]+dg[d][c][b]-dg[b][c][d])*fr(1,2) for c in R] for b in R] for d in R]
    G=[[[sum((gi[a][d]*GL[d][b][c] for d in R),ZERO) for c in R] for b in R] for a in R]
    tr=[sum((G[a][a][b] for a in R),ZERO) for b in R]
    F=[[der(A3[j],i)-der(A3[i],j) for j in R] for i in R]
    Fm=[[sum((gi[a][b]*F[m][b] for b in R),ZERO) for a in R] for m in R]             # F_m^a
    Fu=[[sum((gi[m][k]*Fm[k][a] for k in R),ZERO) for a in R] for m in R]            # F^ma
    sq=sum((F[m][a]*Fu[m][a] for m in R for a in R),ZERO)
    E={}
    for b in R:
        for c in range(b,5):
            r=sum((der(G[a][b][c],a) for a in R),ZERO)-der(tr[b],c)+sum((tr[d]*G[d][b][c] for d in R),ZERO)-sum((G[a][c][d]*G[d][b][a] for a in R for d in R),ZERO)
            E[b,c]=(r-6*(sum((F[b][a]*Fm[c][a] for a in R),ZERO)-g[b][c]*sq*fr(1,6))).at()
    Mx=[(sum((der(Fu[m][n],m) for m in R),ZERO)+sum((tr[k]*Fu[k][n] for k in R),ZERO)).at() for n in R]
    return E,Mx
def sphere(a0=1,b0=2,c0=3):
    """coordinates and the three-metric of the unit sphere, forms V=a db-b da (anti-self-dual type (1,0)), V'=a dc-c da as component lists over (t,x,a,b,c)"""
    a,b,c=J.var(1,a0),J.var(2,b0),J.var(3,c0); ia=a.inverse(); h=fr(1,2)
    O=[[ZERO]*5 for _ in range(5)]
    O[2][2]=-(1-b*c)*ia*ia; O[2][3]=O[3][2]=-c*ia*h; O[2][4]=O[4][2]=-b*ia*h; O[3][4]=O[4][3]=ONE*h
    return a,b,c,O,[ZERO,ZERO,-b,a,ZERO],[ZERO,ZERO,-c,ZERO,a]
