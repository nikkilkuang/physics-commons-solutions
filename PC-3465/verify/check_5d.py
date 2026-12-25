"""Independent check that the deformed series solves the 5D field equations (l=1), conventions of hep-th/0401042:
   R_ab-2F_ac F_b^c+(1/3)g_ab(F^2+12)=0 ,   d*F+(2/sqrt3)F^F=0 .
Only the 5D metric and gauge potential (built from the truncated series) enter; Christoffel symbols, Ricci tensor etc. are computed with Taylor jets (50 digits).
The residual must decrease with the truncation order n and with rho.  usage: check_5d.py [quick]"""
import mpmath as mp, sys, time, itertools
from series import *
from fields5d import fields
mp.mp.dps=50; ORD=3
class J:   # truncated bivariate Taylor series
    __slots__=('c',)
    def __init__(s,c): s.c=c
    @staticmethod
    def const(v): c={ (0,0):mp.mpf(v)}; return J(c)
    @staticmethod
    def var(i,v): return J({(0,0):mp.mpf(v),(1,0) if i==0 else (0,1):mp.mpf(1)})
    def __add__(s,o):
        o=o if isinstance(o,J) else J.const(o); c=dict(s.c)
        for k,v in o.c.items(): c[k]=c.get(k,0)+v
        return J(c)
    __radd__=__add__
    def __neg__(s): return J({k:-v for k,v in s.c.items()})
    def __sub__(s,o): return s+(-(o if isinstance(o,J) else J.const(o)))
    def __rsub__(s,o): return J.const(o)-s
    def __mul__(s,o):
        if not isinstance(o,J): return J({k:v*o for k,v in s.c.items()})
        c={}
        for (i,j),v in s.c.items():
            for (k,l),u in o.c.items():
                if i+j+k+l<=ORD: c[(i+k,j+l)]=c.get((i+k,j+l),0)+v*u
        return J(c)
    __rmul__=__mul__
    def inv(s):
        a0=s.c[(0,0)]; n=J({k:-v/a0 for k,v in s.c.items() if k!=(0,0)}); r=J.const(1); t=J.const(1)
        for _ in range(ORD):
            t=t*n; r=r+t
        return r*(1/a0)
    def __truediv__(s,o): return s*(o.inv() if isinstance(o,J) else 1/mp.mpf(o))
    def __pow__(s,n):
        if n<0: return s.inv()**(-n)
        r=J.const(1)
        for _ in range(n): r=r*s
        return r
    def d(s,i): 
        return J({((k[0]-1,k[1]) if i==0 else (k[0],k[1]-1)):v*k[i] for k,v in s.c.items() if k[i]>0})
    def val(s): return s.c.get((0,0),mp.mpf(0))
def build(a,qs,n,pt,ordj=3):
    global ORD; ORD=ordj
    r=J.var(0,pt[0]); e=J.var(1,pt[1]); ri=r.inv()
    F=fields(a,qs,n); g=F['g']
    def ev(s):
        out=J.const(0); 
        pw=(r**s.v) if s.v>=0 else ri**(-s.v)
        for i,p in enumerate(s.c):
            if p!=0:
                q=J.const(0)
                for co in reversed(p.coeffs()): q=q*e+mp.mpf(int(co.p))/int(co.q)
                out=out+q*pw
            pw=pw*r
        return out
    G=[[ev(g['G'][i][j]) for j in range(2)] for i in range(2)]
    finv=ev(F['finv']); f=finv.inv(); om=[ev(x) for x in F['om']]; P=[ev(x) for x in g['P']]
    dt=(G[0][0]*G[1][1]-G[0][1]*G[1][0]).inv(); H=[[G[1][1]*dt,-G[0][1]*dt],[-G[1][0]*dt,G[0][0]*dt]]
    Jm=[[J.const(1),J.const(0)],[e,r]]; Z=J.const(0)
    # coordinates: 0=t,1=rho,2=eta,3=psi,4=phi
    M=[[Z]*5 for _ in range(5)]
    e0=[J.const(1),Z,Z,om[0],om[1]]
    for i in range(5):
        for j in range(5): M[i][j]=-(f*f*e0[i]*e0[j])
    for p in range(2):
        for s in range(2):
            t=Z
            for i in range(2):
                for j in range(2): t=t+H[i][j]*Jm[i][p]*Jm[j][s]
            M[1+p][1+s]=M[1+p][1+s]+finv*t; M[3+p][3+s]=M[3+p][3+s]+finv*G[p][s]
    s3=mp.sqrt(3)
    A=[f*e0[i]*(s3/2) for i in range(5)]
    for i in range(2): A[3+i]=A[3+i]+P[i]*(1/(2*s3))
    return M,A
def det_inv(M,n):
    # inverse of jet matrix by Gauss-Jordan
    A=[[M[i][j] for j in range(n)]+[J.const(1 if i==j else 0) for j in range(n)] for i in range(n)]
    for c in range(n):
        p=max(range(c,n),key=lambda i:abs(A[i][c].val())); A[c],A[p]=A[p],A[c]
        iv=A[c][c].inv(); A[c]=[x*iv for x in A[c]]
        for i in range(n):
            if i!=c: 
                m=A[i][c]; A[i]=[x-m*y for x,y in zip(A[i],A[c])]
    return [[A[i][n+j] for j in range(n)] for i in range(n)]
def residuals(M,A):
    n=5; Z=J.const(0); I=det_inv(M,n)
    D=lambda u,i: u.d(i-1) if i in (1,2) else Z
    dM=[[[D(M[i][j],k) for k in range(n)] for j in range(n)] for i in range(n)]
    low=[[[ (dM[l][j][k]+dM[l][k][j]-dM[j][k][l])*mp.mpf('0.5') for k in range(n)] for j in range(n)] for l in range(n)]
    Gam=[[[sum((I[i][l]*low[l][j][k] for l in range(n)),Z) for k in range(n)] for j in range(n)] for i in range(n)]
    Ric=[[None]*n for _ in range(n)]
    tr=[sum((Gam[i][i][l] for i in range(n)),Z) for l in range(n)]
    for j in range(n):
        for k in range(j,n):
            t=sum((D(Gam[i][j][k],i) for i in (1,2)),Z)-D(tr[j],k)
            for l in range(n): t=t+tr[l]*Gam[l][j][k]
            for i in range(n):
                for l in range(n): t=t-Gam[i][k][l]*Gam[l][j][i]
            Ric[j][k]=Ric[k][j]=t.val()
    Fd=[[D(A[j],i)-D(A[i],j) for j in range(n)] for i in range(n)]
    Fm=[[sum((I[i][k]*Fd[k][j] for k in range(n)),Z) for j in range(n)] for i in range(n)]    # F^i_j
    Fu=[[sum((Fm[i][k]*I[k][j] for k in range(n)),Z) for j in range(n)] for i in range(n)]
    F2=sum((Fu[i][j]*Fd[i][j] for i in range(n) for j in range(n)),Z).val()
    m=lambda X:[[x.val() for x in row] for row in X]
    Mv,Iv,Fdv,Fmv,Fuv=m(M),m(I),m(Fd),m(Fm),m(Fu)
    E=[[Ric[i][j]+2*sum(Fdv[i][c]*Fmv[c][j] for c in range(n))+Mv[i][j]*(F2+12)/3 for j in range(n)] for i in range(n)]  # F_ic F_j^c = -F_ic F^c_j
    # Maxwell: nabla_a F^{ab} = k eps^{b cdef} F_cd F_ef ; compute sqrt(-g) with jets
    detM=J.const(1); X=[[M[i][j] for j in range(n)] for i in range(n)]
    for c in range(n):
        p=max(range(c,n),key=lambda i:abs(X[i][c].val()))
        if p!=c: X[c],X[p]=X[p],X[c]; detM=-detM
        detM=detM*X[c][c]; iv=X[c][c].inv()
        for i in range(c+1,n):
            mm=X[i][c]*iv; X[i]=[x-mm*y for x,y in zip(X[i],X[c])]
    # sqrt jet via Newton
    v=-detM; s=J.const(mp.sqrt(v.val()))
    for _ in range(6): s=(s+v*s.inv())*mp.mpf('0.5')
    import itertools
    div=[sum((D(s*Fu[a][b],a) for a in (1,2)),Z).val() for b in range(n)]
    CS=[]
    for b in range(n):
        t=mp.mpf(0); oth=[i for i in range(n) if i!=b]
        for p in itertools.permutations(oth):
            perm=(b,)+p; sg=1
            for i in range(5):
                for j in range(i+1,5):
                    if perm[i]>perm[j]: sg=-sg
            t+=sg*Fdv[p[0]][p[1]]*Fdv[p[2]][p[3]]
        CS.append(t)
    # d*F+(2/sqrt3)F^F=0  <=> d_a(sqrt g F^{ab}) = -+ (1/(2 sqrt3)) eps~^{bcdef}F_cd F_ef ; orientation sign determined by fit
    k1=1/(2*mp.sqrt(3))
    best=min(((max(abs(div[b]-sgn*k1*CS[b]) for b in range(n)),sgn) for sgn in (1,-1)),key=lambda z:z[0])
    scaleE=max(abs(Ric[i][j]) for i in range(n) for j in range(n)); scaleM=max(abs(x) for x in div)
    # frame-independent size: mixed components
    Emix=max(abs(sum(Iv[i][k]*E[k][j] for k in range(n))) for i in range(n) for j in range(n))
    return max(abs(E[i][j]) for i in range(n) for j in range(n))/scaleE, best[0]/scaleM, best[1], F2, Emix

def job(x):
    case,n,rho,eps=x
    if case=='CCLP a=1/3': a=Q(1,3); q2=Pz([Q(-1,2)])
    else: a=Q(1,6); q2=Pz([Q(-1,2)])+leg(2)*eps
    qs=solve(a,q2,n); M,A=build(a,qs,n-1,(mp.mpf(rho),mp.mpf('0.37'))); r=residuals(M,A)
    return '%-14s eps=%s order n=%2d rho=%s eta=.37: Einstein %s  Maxwell-CS %s  F^2=%s'%(case,eps,n,rho,mp.nstr(r[0],3),mp.nstr(r[1],3),mp.nstr(r[3],14)),float(r[0]),float(r[1]),r[2]
if __name__=='__main__':
    from multiprocessing import Pool
    L=[('a=1/6',n,'0.02',Q(1,5)) for n in (6,10,14)]+[('a=1/6',14,'0.01',Q(1,5)),('a=1/6',14,'0.02',Q(-2,5)),('CCLP a=1/3',14,'0.02',Q(0))]
    with Pool(3) as p: R=p.map(job,L)
    for r in R: print(r[0])
    assert R[2][1]<1e-10 and R[2][2]<1e-9 and R[2][1]<1e-3*R[1][1]<1e-6*R[0][1]*1e3 and len({r[3] for r in R})==1
    print('PASS')
