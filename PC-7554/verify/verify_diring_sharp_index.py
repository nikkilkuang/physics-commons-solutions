"""Sharp separation sufficient for a four-dimensional negative mechanical space."""
import csv
from fractions import Fraction as F
from multiprocessing import get_context
from pathlib import Path
from flint import arb,arb_poly,arb_series,ctx
from functools import lru_cache
from math import comb
import sympy as sp
from sympy.polys.matrices import DomainMatrix
from verify_diring_asymmetric import stationary,column
from verify_isorotating_energy import interval

def face_geometry(s,d,outer,zero,one):
    l,k=(zero,s) if outer else (s,zero)
    t=one+s;v=s+l*k;kap=2*t+l*k
    A=kap*(v*v+2*l*k+s)
    B=t*kap*(v*v+2*l*k+2*l)
    C=(one+k)*t*t*(l*l*(1+k)+3*v+2)
    assert A*d*d+B*d-C==zero
    h=d+t;b=d+1+k;c=d+k
    delta=b/(1+h*k*kap/(t*t))
    U=h*t/delta
    return l,k,d,(h+k+U)/(delta+1+l), c/(delta+1+l)

def rows(geom,zero,one):
    d=geom[2]
    cs=[]
    for i in range(6):
        va,vb,vl,vk,vd,vg=[one if i==j else zero for j in range(6)]
        jl,jr,sl,sr,zl,zr=column(geom,(va,vl,vb,vk),vg,d*vd)
        cs.append((jl,jr,sl,sr,-zr,-zl))
    return list(map(list,zip(*cs)))

def corner():
    X=sp.symbols('x')
    cubic=sp.Poly(3*X**3-6*X**2-10*X-4,X)
    assert cubic.count_roots(0,sp.oo)==1
    root=sp.CRootOf(cubic.as_expr(),0)
    assert root.is_positive
    K=sp.QQ.algebraic_field(root)
    one,zero=K.one,K.zero
    s=K.from_sympy(root)
    for outer in (True,False):
        d=s/2-(0 if outer else 1)
        geom=face_geometry(s,d,outer,zero,one)
        assert geom[4 if outer else 3]==3*one
        mat=DomainMatrix(rows(geom,zero,one),(6,6),K)
        assert mat.rank()==4
    limits=cubic.intervals(eps=sp.Rational(1,10**46))
    [(ab,_)]=[(bounds,n) for bounds,n in limits if bounds[0]>0]
    return interval(F(ab[0]),F(ab[1]))

N=3
ZERO=arb(0)
EMPTY=arb_poly([])
def norm(p):
    return sum(abs(c).upper() for c in p.coeffs()) if p else ZERO

def tail(A,B):
    return sum(x*y for i,x in enumerate(A) for y in B[len(A)-i:])

class Model:
    def __init__(self,polys,err,norms=None):
        self.p=polys;self.err=err
        self.norms=list(map(norm,polys)) if norms is None else norms
    @staticmethod
    def var(center,slope,second):
        first=arb_poly([0,slope]) if second else arb_poly([slope])
        return Model([arb_poly([center]),first,*([EMPTY]*(N-1))],ZERO)
    def __add__(self,y):
        if isinstance(y,Model):return Model([a+b for a,b in zip(self.p,y.p)],self.err+y.err)
        p=self.p[0]+y
        return Model([p,*self.p[1:]],self.err,[norm(p),*self.norms[1:]])
    __radd__=__add__
    def __neg__(self):return Model([-p for p in self.p],self.err,self.norms)
    def __sub__(self,y):return self+(-y)
    def __rsub__(self,y):return -self+y
    def __mul__(self,y):
        if isinstance(y,Model):
            p=[sum((self.p[i]*y.p[n-i] for i in range(n+1)),EMPTY) for n in range(N+1)]
            err=self.err*(sum(y.norms)+y.err)+y.err*sum(self.norms)+tail(self.norms,y.norms)
            return Model(p,err)
        return Model([p*y for p in self.p],self.err*abs(y),[q*abs(y) for q in self.norms])
    __rmul__=__mul__
    def inverse(self):
        v=self.p[0][0]
        low=abs(v).lower()-sum(self.norms[1:])-self.err
        if not low>0:raise ArithmeticError('inverse')
        q0=1/v;q=[arb_poly([q0])]
        for n in range(1,N+1):
            q.append(-q0*sum((self.p[i]*q[n-i] for i in range(1,n+1)),EMPTY))
        norms=list(map(norm,q))
        return Model(q,(tail(self.norms,norms)+self.err*sum(norms))/low,norms)
    def __truediv__(self,y):
        return self*y.inverse() if isinstance(y,Model) else self*(arb(1)/y)
    def __rtruediv__(self,y):return self.inverse()*y
    def sqrt(self):
        v=self.p[0][0]
        if not v>sum(self.norms[1:])+self.err:raise ArithmeticError('sqrt domain')
        q0=v.sqrt();q=[arb_poly([q0])]
        for n in range(1,N+1):
            q.append((self.p[n]-sum((q[i]*q[n-i] for i in range(1,n)),EMPTY))*(1/(2*q0)))
        norms=list(map(norm,q));low=q0.lower()-sum(norms[1:])
        if not low>0:raise ArithmeticError('sqrt sign')
        return Model(q,(tail(norms,norms)+self.err)/low,norms)
    def __pow__(self,n):
        if n==1:return self
        if n==0:return self*0+1
        if n<0:return (self**(-n)).inverse()
        q=(self*self)**(n//2)
        return q*self if n%2 else q

def determinant(s,e,outer):
    f=e if outer else 1-e
    mat=rows(stationary(s,f),0,1)
    a,b=mat[:2];spin=a[0]*b[1]-a[1]*b[0]
    inv=1/spin
    x=[(a[1]*b[i]-b[1]*a[i])*inv for i in range(2,6)]
    y=[(b[0]*a[i]-a[0]*b[i])*inv for i in range(2,6)]
    aa,bb,cc,dd=[[row[2+j]+row[0]*x[j]+row[1]*y[j] for j in range(4)] for row in mat[2:]]
    def m(i,j,k):
        return ((aa[i]*bb[j]-aa[j]*bb[i])*cc[k]+(aa[j]*bb[k]-aa[k]*bb[j])*cc[i]
               +(aa[k]*bb[i]-aa[i]*bb[k])*cc[j])
    return dd[3]*m(0,1,2)-dd[2]*m(0,1,3)+dd[1]*m(0,2,3)-dd[0]*m(1,2,3)

def lower(D,p,q):
    c=D.p[p+q][q]
    err=2**(p+q)*D.err
    for n,poly in enumerate(D.p):
        if n<=p+q:continue
        for j,coeff in enumerate(poly.coeffs()):
            i=n-j
            if i>=p and j>=q:err+=abs(coeff)*comb(i,p)*comb(j,q)/2**(n-p-q)
    return c-err

def check(sc,s,e,outer):
    ss=Model.var((sc+s).mid(),2*(sc+s).rad(),False)
    ee=Model.var(e.mid(),2*e.rad(),True)
    D=determinant(ss,ee,outer)
    return [lower(D,p,q)/(ss.p[1][0]**p*ee.p[1][1]**q) for p,q in ((0,0),(0,1),(0,2),(1,1))]


@lru_cache(maxsize=1)
def start(): return corner()

def tile(job):
    global N
    ctx.prec=100
    sc=start()
    side,i,k=job
    x0,x1=F(i,8),F(i+1,8);e0,e1=F(k,16),F(k+1,16)
    stack=[(x0,x1,e0,e1,0)]
    types=[0]*3;deep=0;low=[None]*3
    while stack:
        x,y,c,d,dep=stack.pop()
        try:
            N=5 if c==0 else 3
            val=check(sc,interval(x,y),interval(c,d),side)
            if c>0: test=val[0];m=0
            elif x>0: test=val[1];m=1
            else: test=min(val[2].lower(),val[3].lower());m=2
            if test>0:
                types[m]+=1;deep=max(deep,dep)
                low[m]=test.lower() if low[m] is None else min(low[m],test.lower())
                continue
        except (ValueError,ArithmeticError,ZeroDivisionError):
            pass
        if dep>28: raise ArithmeticError((job,tuple(map(str,(x,y,c,d)))))
        if y-x>5*(d-c):
            mid=(x+y)/2
            stack.extend((a,b,c,d,dep+1) for a,b in ((x,mid),(mid,y)))
        else:
            mid=(c+d)/2
            stack.extend((x,y,a,b,dep+1) for a,b in ((c,mid),(mid,d)))
    row=[int(side),i,k,*types,deep,*['' if x is None else x.str(11) for x in low]]
    print(row,flush=True)
    return row
def corner_data():
    ctx.prec=180
    s=corner()
    rows_out=[]
    for outer in (True,False):
        def second(ds,de):
            return determinant(arb_series([s,ds],prec=3),arb_series([0,de],prec=3),outer)[2]
        half_ee=second(0,1)
        mixed=second(1,1)-second(1,0)-half_ee
        assert half_ee>0 and mixed>0
        rows_out.append([int(outer),*[v.str(30) for v in (s,half_ee,mixed,half_ee/mixed)]])
    with Path(__file__).with_name('isorotating_diring_index_corners.csv').open('w',newline='') as file:
        w=csv.writer(file)
        w.writerow(('outer_short','sharp_ratio','half_second_fraction_derivative','mixed_derivative','crossing_slope_magnitude'))
        w.writerows(rows_out)
    return rows_out

if __name__=='__main__':
    corner_data()
    jobs=[(side,i,k) for side in (True,False) for i in range(7) for k in range(8)]
    with get_context('fork').Pool(3) as pool:rows=pool.map(tile,jobs,chunksize=1)
    if len(rows)==112:
        with Path(__file__).with_name('isorotating_diring_sharp_index.csv').open('w',newline='') as f:
            w=csv.writer(f);w.writerow(('outer_short','shape_cell','fraction_cell','direct_boxes','edge_boxes','corner_boxes','max_depth','det_lower','edge_derivative_lower','corner_derivative_lower'))
            w.writerows(rows)
    print('Sharp strip',sum(sum(r[3:6]) for r in rows),'boxes.',flush=True)
