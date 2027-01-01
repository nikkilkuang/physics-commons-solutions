"""Checks for Section 4 of solution.md (Theorem 3): formulas and numbers.
 1. equation (4.11) for minimal graphs in v^4 (dz^2 + g'_z), against an independent computation of the
    mean curvature with the Christoffel symbols of the full metric;
 2. (4.2): relation of the mean curvatures of a surface for g' and for g = v^4 g';
 3. Gauss equation in (4.1): K = sec + (|H|^2-|A|^2)/2;
 4. (4.4), (4.5) and the numerical constants used in the proofs.
1-3 at random points for random polynomial data; derivatives by central differences with 60 digits."""
import mpmath as mp, random, math, itertools
import numpy as np
mp.mp.dps=60
random.seed(12345)
h=mp.mpf(10)**(-12)     # second order central differences: error ~ 1e-24
def rpoly(nv,deg,scale):
    c={}
    for e in itertools.product(range(deg+1),repeat=nv):
        if sum(e)<=deg: c[e]=mp.mpf(random.randint(-9,9))/10*scale
    def f(*X):
        s=mp.mpf(0)
        for e,a in c.items():
            t=a
            for xi,ei in zip(X,e): t*=xi**ei
            s+=t
        return s
    return f
def d(f,i,X):
    a=list(X); b=list(X); a[i]+=h; b[i]-=h
    return (f(*a)-f(*b))/(2*h)
def dd(f,i,j,X): return d(lambda *Y: d(f,j,Y),i,X)
err=[mp.mpf(0)]*3
for trial in range(12):
    s=mp.mpf(1)/10
    e_,f_,g_=rpoly(3,2,s),rpoly(3,2,s),rpoly(3,2,s)
    v=(lambda q: (lambda *X: 1+q(*X)))(rpoly(3,3,s))
    w=rpoly(2,3,mp.mpf(1)/4)
    def gp(*X): return mp.matrix([[1+e_(*X),f_(*X),0],[f_(*X),1+g_(*X),0],[0,0,1]])
    def gg(*X): return v(*X)**4*gp(*X)
    p0=[mp.mpf(random.randint(-3,3))/10,mp.mpf(random.randint(-3,3))/10]
    P=p0+[w(*p0)]
    wp=[d(w,0,p0),d(w,1,p0)]; wpp=[[dd(w,i,j,p0) for j in range(2)] for i in range(2)]
    def chris(met,X):
        gi=met(*X)**-1
        dg=[(met(*[X[m]+(h if m==k else 0) for m in range(3)])-met(*[X[m]-(h if m==k else 0) for m in range(3)]))/(2*h) for k in range(3)]
        return [[[sum(gi[i,l]*(dg[k][l,j]+dg[j][l,k]-dg[l][j,k]) for l in range(3))/2 for k in range(3)] for j in range(3)] for i in range(3)]
    def sff(met):
        g=met(*P); gi=g**-1; G=chris(met,P)
        T=[mp.matrix([1,0,wp[0]]),mp.matrix([0,1,wp[1]])]
        cn=mp.matrix([-wp[0],-wp[1],1]); nrm=mp.sqrt((cn.T*gi*cn)[0]); nu=gi*cn/nrm
        II=mp.matrix(2,2); I=mp.matrix(2,2)
        for a in range(2):
            for b in range(2):
                acc=mp.matrix([ (wpp[a][b] if i==2 else 0)+sum(G[i][j][k]*T[a][j]*T[b][k] for j in range(3) for k in range(3)) for i in range(3)])
                II[a,b]=(acc.T*g*nu)[0]; I[a,b]=(T[a].T*g*T[b])[0]
        return I**-1*II,nu,g,I,T
    S1,nu1,g1,I1,T=sff(gp); S2,_,_,_,_=sff(gg)
    H1=-(S1[0,0]+S1[1,1]); H2=-(S2[0,0]+S2[1,1])          # convention H = div nu
    vn=v(*P); dv=mp.matrix([d(v,i,P) for i in range(3)])
    err[1]=max(err[1],abs(H2-(H1+4*(dv.T*nu1)[0]/vn)/vn**2))
    # (4.11)
    def gz2i(*X):
        g=gp(*X); return mp.matrix([[g[0,0],g[0,1]],[g[1,0],g[1,1]]])**-1
    def J(*X):
        g=gp(*X); return mp.sqrt(g[0,0]*g[1,1]-g[0,1]**2)
    def Y(i):
        def f(a,b):
            X=[a,b,w(a,b)]; gi=gz2i(*X); q=[d(w,0,[a,b]),d(w,1,[a,b])]
            W=mp.sqrt(1+sum(gi[m,k]*q[m]*q[k] for m in range(2) for k in range(2)))
            return J(*X)*sum(gi[i,k]*q[k] for k in range(2))/W
        return f
    lhs=d(Y(0),0,p0)+d(Y(1),1,p0)
    def WJ(*X):
        gi=gz2i(*X); return mp.sqrt(1+sum(gi[m,k]*wp[m]*wp[k] for m in range(2) for k in range(2)))*J(*X)
    Jn=J(*P); gi=gz2i(*P); Wn=WJ(*P)/Jn; B=d(WJ,2,P)/Jn
    dvw=sum(gi[i,k]*dv[i]*wp[k] for i in range(2) for k in range(2))
    f=B+4*(dv[2]-dvw)/(vn*Wn)
    err[0]=max(err[0],abs((Jn*f-lhs)-Jn*vn**2*H2))         # J f - lhs = J v^2 H_g
    # Gauss equation for g'
    EE=lambda a,b: gp(a,b,w(a,b))[0,0]+d(w,0,[a,b])**2
    FF=lambda a,b: gp(a,b,w(a,b))[0,1]+d(w,0,[a,b])*d(w,1,[a,b])
    GG=lambda a,b: gp(a,b,w(a,b))[1,1]+d(w,1,[a,b])**2
    E,F,G=EE(*p0),FF(*p0),GG(*p0)
    Eu,Ev,Fu,Fv,Gu,Gv=d(EE,0,p0),d(EE,1,p0),d(FF,0,p0),d(FF,1,p0),d(GG,0,p0),d(GG,1,p0)
    Evv,Fuv,Guu=dd(EE,1,1,p0),dd(FF,0,1,p0),dd(GG,0,0,p0)
    M1=mp.matrix([[-Evv/2+Fuv-Guu/2,Eu/2,Fu-Ev/2],[Fv-Gu/2,E,F],[Gv/2,F,G]])
    M2=mp.matrix([[0,Ev/2,Gu/2],[Ev/2,E,F],[Gu/2,F,G]])
    Kint=(mp.det(M1)-mp.det(M2))/(E*G-F*F)**2
    Gam=chris(gp,P)
    dG=[]
    for k in range(3):
        a=chris(gp,[P[m]+(h if m==k else 0) for m in range(3)]); b=chris(gp,[P[m]-(h if m==k else 0) for m in range(3)])
        dG.append([[[(a[i][j][l]-b[i][j][l])/(2*h) for l in range(3)] for j in range(3)] for i in range(3)])
    def Rm(i,j,k,l): return dG[k][i][j][l]-dG[l][i][j][k]+sum(Gam[i][k][m]*Gam[m][j][l]-Gam[i][l][m]*Gam[m][j][k] for m in range(3))
    R=[[[[Rm(i,j,k,l) for l in range(3)] for k in range(3)] for j in range(3)] for i in range(3)]
    val=mp.mpf(0)
    for i,j,k,l,m in itertools.product(range(3),repeat=5):
        val+=g1[i,m]*R[m][j][k][l]*T[0][i]*T[1][j]*T[0][k]*T[1][l]
    sec=val/mp.det(I1)
    A2=(S1*S1)[0,0]+(S1*S1)[1,1]
    err[2]=max(err[2],abs(Kint-(sec+(H1**2-A2)/2)))
print("max errors: (4.11) %s ; (4.2) %s ; Gauss equation (4.1) %s"%tuple(mp.nstr(e,3) for e in err))
assert err[0]<1e-15 and err[1]<1e-15 and err[2]<1e-10
# (4.4), (4.5)
import sympy as sp
r,y3,t=sp.symbols('r y3 t',real=True)
U=2/sp.sqrt(r**2+(y3-2)**2)-2/sp.sqrt(r**2+(y3+2)**2)
assert sp.simplify(sp.diff(U,y3).subs(y3,0)-(1+r**2/4)**sp.Rational(-3,2))==0
I,_=mp.quad(lambda t:2*mp.pi*(1.5*(1+t**2/4)**-1.5-1)*t,[0,mp.mpf(6)/5]),0
cl=12*mp.pi*(1-mp.mpf('1.36')**-0.5)-mp.mpf('1.44')*mp.pi
assert abs(I-cl)<1e-14
print("integral in (4.5) =",mp.nstr(I,8)," 3/2 b(6/5)-1 =",1.5*1.36**-1.5-1)
assert I>0.8 and 1.5*1.36**-1.5-1<-0.05
fU=sp.lambdify((r,y3),U,'numpy'); d1=[sp.lambdify((r,y3),sp.diff(U,c),'numpy') for c in (r,y3)]
d2=[sp.lambdify((r,y3),e,'numpy') for e in (sp.diff(U,r,2),sp.diff(U,r,y3),sp.diff(U,y3,2),sp.diff(U,r)/r)]
R_=np.geomspace(4,4e3,200)[:,None]; th=np.linspace(1e-3,np.pi/2,200)[None,:]
rr=R_*np.sin(th); zz=R_*np.cos(th)
q=[np.max(np.abs(fU(rr,zz))*(1+R_)**2)]+[np.max(np.abs(f(rr,zz))*(1+R_)**3) for f in d1]+[np.max(np.abs(f(rr,zz))*(1+R_)**4) for f in d2]
print("sup of scaled U, dU, ddU for 4<=|y|<=4000:",[round(float(a),2) for a in q])
assert max(q)<400
# constants in Lemma 4.2(c), Lemma 4.7, Lemma 4.6
assert 26/25*0.5<=0.52+1e-12
assert 3/16*1.1<=1/4 and 1.5*1.1<=2
assert abs((3/4)/2-1/8-1/4)<1e-15
assert 3/40>1/16 and 4/(1/8)+1<=40
print("PASS all checks passed")
