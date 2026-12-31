"""Numerical check of the hidden pair (Sigma near T'_X) for an explicit polynomial field.
Base field: three parabolas y=g_i(x) with residues l_i, crossing at M=12,S1=13,I=23,I'=12',S2=13',M'=23' (x-order).
Perturbation: the nine coefficients of 1,x,x^2,x^3,x^4,y,xy,x^2y,y^2 in y'.
Offsets b_e = Y_u(start)-Y_s(end) on nine vertical sections are prescribed; checks where separatrices of I and I' go."""
import sys,json,time
from fractions import Fraction
from gmpy2 import mpfr
import gmpy2
from taylor import *
def polymul(A,B):
    R={}
    for (a,b),c in A.items():
        for (d,e),f in B.items(): R[(a+d,b+e)]=R.get((a+d,b+e),mpfr(0))+c*f
    return R
def polyadd(*L):
    R={}
    for A in L:
        for k,c in A.items(): R[k]=R.get(k,mpfr(0))+c
    return R
def scal(c,A): return {k:c*v for k,v in A.items()}
MON9=[(0,0),(1,0),(2,0),(3,0),(4,0),(0,1),(1,1),(2,1),(0,2)]
class Model:
    def __init__(s,l,N=40,tolexp=None):
        s.l=[mpfr(gmpy2.mpq(Fraction(str(a)))) for a in l]; s.N=N        # decimal numbers are taken exactly (1.7 means 17/10)
        s.g=[(mpfr(0),mpfr(0),mpfr(0)),(mpfr(0),mpfr(-3),mpfr(1)),(mpfr(10),mpfr(-10),mpfr(2))]   # g=a+b x+c x^2
        f=[{(0,1):mpfr(1),(0,0):-g[0],(1,0):-g[1],(2,0):-g[2]} for g in s.g]
        P={};Q={}
        for i in range(3):
            j,k=[m for m in range(3) if m!=i]
            pr=scal(s.l[i],polymul(f[j],f[k]))
            P=polyadd(P,pr); Q=polyadd(Q,polymul({(0,0):s.g[i][1],(1,0):2*s.g[i][2]},pr))
        s.P0={k:v for k,v in P.items() if abs(v)>mpfr(10)**-40}; s.Q0={k:v for k,v in Q.items() if abs(v)>mpfr(10)**-40}
        s.tol=mpfr(2)**(-gmpy2.get_context().precision+20)
        r5=gmpy2.sqrt(mpfr(5))
        s.xv={'M':mpfr(0),'S1':(5-r5)/2,'I':mpfr(2),"I'":mpfr(3),'S2':(5+r5)/2,"M'":mpfr(5)}
        s.line={'M':1,'S1':1,'I':2,"I'":1,'S2':1,"M'":2}   # a parabola (1-based) through the vertex
        # edges: name -> (start,end,parabola)
        s.E={"S1M":('S1','M',1),"S1I'":('S1',"I'",1),"S2I'":('S2',"I'",1),"MI":('M','I',2),"I'I":("I'",'I',2),"I'M'":("I'","M'",2),
             "IS1":('I','S1',3),"IS2":('I','S2',3),"M'S2":("M'",'S2',3)}
        s.sec={}
        for e,(a,b,i) in s.E.items():
            xm=(s.xv[a]+s.xv[b])/2; g=s.g[i-1]; ym=g[0]+g[1]*xm+g[2]*xm*xm
            ds=[abs((h[0]+h[1]*xm+h[2]*xm*xm)-ym) for h in s.g if h is not g]
            w=min(ds)/2; s.sec[e]=(xm,ym-w,ym+w,ym)
    def field(s,p):
        Q=dict(s.Q0)
        for m,c in zip(MON9,p): Q[m]=Q.get(m,mpfr(0))+c
        s.F=Field(s.P0,Q); s.S={}
        for v in s.xv:
            x=s.xv[v]; g=s.g[s.line[v]-1]; y=g[0]+g[1]*x+g[2]*x*x
            for it in range(60):
                a,b=s.F(x,y); J=s.F.jac(x,y); D=J[0]*J[3]-J[1]*J[2]
                dx=(J[3]*a-J[1]*b)/D; dy=(-J[2]*a+J[0]*b)/D; x-=dx;y-=dy
                if abs(dx)+abs(dy)<s.tol: break
            J=s.F.jac(x,y); T=J[0]+J[3]; D=J[0]*J[3]-J[1]*J[2]; R=gmpy2.sqrt(T*T/4-D)
            s.S[v]=(x,y,J,T/2-R,T/2+R)
        return s.F
    def branch(s,v,kind,xdir):
        """separatrix branch: kind 'u'/'s', xdir=+1/-1; returns point close to the saddle on it"""
        x,y,J,m,p=s.S[v]; lam=p if kind=='u' else m
        # eigenvector
        e=(J[1],lam-J[0]) if abs(J[1])>abs(J[2]) else (lam-J[3],J[2])
        n=abs(e[0])+abs(e[1]); sg=1 if e[0]*xdir>0 else -1; e=(sg*e[0]/n,sg*e[1]/n)
        N=30; X=[x,e[0]];Y=[y,e[1]]
        def coef(k):
            S={}
            def conv(A,B): 
                return [sum((A[i]*B[j-i] for i in range(j+1)),mpfr(0)) for j in range(k+1)]
            return conv
        # incremental products
        T={m:[] for m in MONS}
        def prods(k):
            c=lambda A,B: sum((A[i]*B[k-i] for i in range(k+1)),mpfr(0))
            V={}
            V[(0,0)]=mpfr(1) if k==0 else mpfr(0); V[(1,0)]=X[k];V[(0,1)]=Y[k]
            T[(1,0)][k:]=[X[k]];T[(0,1)][k:]=[Y[k]];T[(0,0)][k:]=[V[(0,0)]]
            def put(m,A,B): T[m][k:]=[c(T[A],T[B])]
            put((2,0),(1,0),(1,0)); put((3,0),(2,0),(1,0)); put((4,0),(2,0),(2,0)); put((5,0),(4,0),(1,0)); put((1,1),(1,0),(0,1))
            put((2,1),(2,0),(0,1)); put((3,1),(3,0),(0,1)); put((0,2),(0,1),(0,1)); put((1,2),(0,2),(1,0))
        prods(0);prods(1)
        for k in range(2,N+1):
            X.append(mpfr(0));Y.append(mpfr(0)); prods(k)
            a=sum((c*T[m][k] for m,c in s.F.P.items()),mpfr(0)); b=sum((c*T[m][k] for m,c in s.F.Q.items()),mpfr(0))
            A11=k*lam-J[0];A12=-J[1];A21=-J[2];A22=k*lam-J[3];D=A11*A22-A12*A21
            X[k]=(A22*a-A12*b)/D;Y[k]=(-A21*a+A11*b)/D; prods(k)
        h=gmpy2.exp(gmpy2.log(s.tol/max(abs(X[N]),abs(Y[N])))/N)/2
        return horner(X,h),horner(Y,h)
    def go(s,x,y,sg,names=None):
        Xs={e:(s.sec[e][0],s.sec[e][1],s.sec[e][2]) for e in (names or s.sec)}
        return to_section(s.F,x,y,Xs,sg,s.N,s.tol)
    def offsets(s):
        """b_e, and stores Yu,Ys"""
        s.Yu={};s.Ys={};b={}
        for e,(a,c,i) in s.E.items():
            d=1 if s.xv[c]>s.xv[a] else -1
            x,y=s.branch(a,'u',d); r=s.go(x,y,1,[e]); assert r[0]==e,(e,r[0]); s.Yu[e]=r[1]
            x,y=s.branch(c,'s',-d); r=s.go(x,y,-1,[e]); assert r[0]==e,(e,r[0]); s.Ys[e]=r[1]
            b[e]=s.Yu[e]-s.Ys[e]
        return b
def solve(A,b):
    n=len(b);M=[list(A[i])+[b[i]] for i in range(n)]
    for i in range(n):
        p=max(range(i,n),key=lambda r:abs(M[r][i])); M[i],M[p]=M[p],M[i]
        for r in range(n):
            if r!=i:
                f=M[r][i]/M[i][i]
                M[r]=[u-f*v for u,v in zip(M[r],M[i])]
    return [M[i][n]/M[i][i] for i in range(n)]
