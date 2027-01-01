# Independent test of 2.14 (collar with P_sigma = P + t sigma P', extra term mu): scalar curvature of the 3-metric is computed
# directly from Christoffel symbols with truncated power series (exact rationals would be slow; use mpmath-like high precision floats via sympy Rational jets)
# Local setting: f = graph of a cubic+quartic polynomial, P,P' polynomial fields, alpha := -div P/H, mu := -div P'/alpha  (so 2. of Lemma 2.11 with Y=0 holds).
import sympy as sp, itertools, random
from fractions import Fraction as Q
random.seed(5)
x1,x2,sg,t=sp.symbols('x1 x2 sg t')
X=[x1,x2]
def rnd(lo=-3,hi=3,den=5): return sp.Rational(random.randint(lo*den,hi*den),den)
z=sp.Rational(1,2)*(x1**2*sp.Rational(-7,5)+x2**2*sp.Rational(-3,5)+x1*x2*sp.Rational(2,5))
for (i,j) in [(3,0),(2,1),(1,2),(0,3),(4,0),(3,1),(2,2),(1,3),(0,4)]:
    z+=rnd()/4*x1**i*x2**j
f=sp.Matrix([x1,x2,z])
fx=[f.diff(a) for a in X]
gam=sp.Matrix(2,2,lambda i,j: fx[i].dot(fx[j]))
W2=1+z.diff(x1)**2+z.diff(x2)**2
W=sp.sqrt(W2)
nu=sp.Matrix([-z.diff(x1),-z.diff(x2),1])/W        # outward normal: body below the graph
A=sp.Matrix(2,2,lambda i,j: nu.diff(X[i]).dot(fx[j]))
ginv=gam.inv()
H=sum(ginv[i,j]*A[i,j] for i in range(2) for j in range(2))
dg=sp.sqrt(gam.det())
P=sp.Matrix([-1*x1+rnd()/5*x2+rnd()/5*x1*x2+rnd()/5*x2**2+sp.Rational(1,7), -sp.Rational(9,10)*x2+rnd()/5*x1+rnd()/5*x1**2+rnd()/6*x1*x2-sp.Rational(1,9)])
Pp=sp.Matrix([rnd()/2*x1+rnd()/2*x2+rnd()/2*x1**2+rnd()/3*x1*x2, rnd()/2*x1+rnd()/2*x2+rnd()/2*x2**2+rnd()/3*x1*x2])
div=lambda V: sum((dg*V[i]).diff(X[i]) for i in range(2))/dg
al=-div(P)/H
mu=-div(Pp)/al
def Lie(V,g): return sp.Matrix(2,2,lambda i,j: sum(V[k]*g[i,j].diff(X[k])+g[k,j]*V[k].diff(X[i])+g[i,k]*V[k].diff(X[j]) for k in range(2)))
T_t=2*al*A+Lie(P+t*Pp,gam)+t*al*mu*gam
gs=gam+t*(sg**2-sg)*T_t
Ps=P+t*sg*Pp
# 3-metric in coordinates (x1,x2,sg)
def metric(tt):
    g=sp.zeros(3,3); gst=gs.subs(t,tt); Pt=(tt*Ps.subs(t,tt))
    g[:2,:2]=gst
    b=gst*Pt
    g[0,2]=g[2,0]=b[0]; g[1,2]=g[2,1]=b[1]
    g[2,2]=tt**2*al**2+(Pt.T*gst*Pt)[0]
    return g
import mpmath as mp
mp.mp.dps=60
def num_metric(tt):
    F=sp.lambdify((x1,x2,sg),metric(tt),'mpmath',cse=True)
    return lambda p: F(*p)
def R_direct(tt,p,h=mp.mpf(10)**(-9)):
    G=num_metric(tt)
    # 4th order central differences
    def d1(fn,a):
        def g(q):
            def sh(k): r=list(q); r[a]=r[a]+k*h; return fn(r)
            return (8*(sh(1)-sh(-1))-(sh(2)-sh(-2)))/(12*h)
        return g
    dG=[d1(G,a) for a in range(3)]
    def Gam(q):
        g=G(q); gi=g**-1; d=[dG[a](q) for a in range(3)]
        out=[[[mp.mpf(0)]*3 for _ in range(3)] for _ in range(3)]
        for k in range(3):
            for i in range(3):
                for j in range(3):
                    out[k][i][j]=sum(gi[k,l]*(d[i][l,j]+d[j][l,i]-d[l][i,j]) for l in range(3))/2
        return out
    def dGam(a):
        def sh(k): r=list(p); r[a]=r[a]+k*h; return Gam(r)
        A1,B1,A2,B2=sh(1),sh(-1),sh(2),sh(-2)
        return [[[ (8*(A1[k][i][j]-B1[k][i][j])-(A2[k][i][j]-B2[k][i][j]))/(12*h) for j in range(3)] for i in range(3)] for k in range(3)]
    Ga=Gam(p); D=[dGam(a) for a in range(3)]
    gi=G(p)**-1
    Ric=mp.zeros(3)
    for i in range(3):
        for j in range(3):
            Ric[i,j]=sum(D[k][k][i][j]-D[j][k][i][k] for k in range(3))+sum(Ga[k][k][l]*Ga[l][i][j]-Ga[k][j][l]*Ga[l][i][k] for k in range(3) for l in range(3))
    return sum(gi[i,j]*Ric[i,j] for i in range(3) for j in range(3))
# limit R_0 - 2 mu/alpha
T=2*al*A+Lie(P,gam)
def nsq(M): B=ginv*M; return (B*B).trace()
def lap(h): return sum((dg*sum(ginv[i,j]*h.diff(X[j]) for j in range(2))).diff(X[i]) for i in range(2))/dg
R0=-nsq(A)-nsq(A+(sg-1)*T/al)+(2/al)*(-lap(al)+sum(P[i]*H.diff(X[i]) for i in range(2)))+(6*sg**2-6*sg+1)*nsq(T)/al**2
lim=R0-2*mu/al
pt={x1:sp.Rational(1,20),x2:-sp.Rational(1,30)}
print('alpha,mu,H at the point:',[sp.N(e.subs(pt),8) for e in (al,mu,H)],' tr T =',sp.N((ginv*T).trace().subs(pt),5))
# end data
def endcheck(tt):
    gst=gs.subs(t,tt); Pt=Ps.subs(t,tt)
    Asig=(gst.diff(sg)-tt*Lie(Pt,gst))/(2*tt*al)
    out=[]
    A0=Asig.subs(sg,0).subs(pt); g0=gst.subs(sg,0).subs(pt); g1=gst.subs(sg,1).subs(pt)
    out.append(sp.N((g0-gam.subs(pt)).norm(),5)); out.append(sp.N((g0.inv()*A0).trace()-H.subs(pt),5))
    A1=Asig.subs(sg,1).subs(pt)
    out.append(sp.N((g1-gam.subs(pt)).norm(),5)); out.append(sp.N((A1-(A+tt*mu*gam/2).subs(pt)).norm(),5))
    return out
print('end data errors (metric sigma=0, H sigma=0, metric sigma=1, A sigma=1):',endcheck(sp.Rational(1,50)))
for s0 in (sp.Rational(1,5),sp.Rational(2,3)):
    L=sp.N(lim.subs(sg,s0).subs(pt),20)
    for tt in (sp.Rational(1,100),sp.Rational(1,1000),sp.Rational(1,10000)):
        val=R_direct(tt,[mp.mpf(1)/20,-mp.mpf(1)/30,mp.mpf(s0.p)/s0.q])
        print('sigma=%s t=%s  R(g^c)=%s  limit=%s  (R-lim)/t=%s'%(s0,tt,mp.nstr(val,12),mp.nstr(mp.mpf(str(L)),12),mp.nstr((val-mp.mpf(str(L)))/mp.mpf(tt.p)*tt.q,6)))
