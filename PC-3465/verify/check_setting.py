"""Set-up formulas of Sec. 2.1 and (7.4), checked with a second implementation (truncated Taylor series in x_1,x_2 over the rationals; written by a referee, no module shared with the other scripts).
 1. (2.1) is the toric form of the covariant equation of arXiv:2208.00896, Lap(Lap R/2+(2/3)Ric^2-R^2/3)+nabla^a(R_ab nabla^b R)=0: full 4-dimensional curvature of h=G^{ij}dx_i dx_j+G_ij dphi^i dphi^j, exact equality for three random metrics that are not solutions.
 2. E[g_s]=0 and R(g_s)=-(6 s rho+3-T)/rho for s>0, s<0, s=0.
 3. d^j omega_i=(l^3/48)[R d^jP_i-(R^2/4+lambda_1)delta^j_i-Lambda eps^j_i], eps^j_1=-G^{j2}, eps^j_2=G^{j1}, holds for the CCLP black hole with omega as given in arXiv:2208.00896; J=rot Lambda; Lambda=0 on both axes (Lambda is not 0 if a!=b)."""
import random
from fractions import Fraction as Fr
ORD=6
class S:
    """a + eps*b truncated bivariate series; coefficients dict (i,j)->[c0,c1]"""
    __slots__=("c","o")
    def __init__(s,c=None,o=ORD): s.c=c or {}; s.o=o
    @staticmethod
    def const(v,o=ORD): return S({(0,0):[Fr(v),Fr(0)]},o)
    def __add__(p,q):
        if not isinstance(q,S): q=S.const(q,p.o)
        o=min(p.o,q.o); r={}
        for d in (p.c,q.c):
            for k,v in d.items():
                if k[0]+k[1]<=o:
                    if k in r: r[k]=[r[k][0]+v[0],r[k][1]+v[1]]
                    else: r[k]=[v[0],v[1]]
        return S(r,o)
    __radd__=__add__
    def scale(p,a): return S({k:[a*v[0],a*v[1]] for k,v in p.c.items()},p.o)
    def __neg__(p): return p.scale(Fr(-1))
    def __sub__(p,q):
        if not isinstance(q,S): q=S.const(q,p.o)
        return p+(-q)
    def __mul__(p,q):
        if not isinstance(q,S): return p.scale(Fr(q))
        o=min(p.o,q.o); r={}
        for k,v in p.c.items():
            sk=k[0]+k[1]
            for l,w in q.c.items():
                if sk+l[0]+l[1]<=o:
                    m=(k[0]+l[0],k[1]+l[1])
                    a0=v[0]*w[0]; a1=v[0]*w[1]+v[1]*w[0]
                    if m in r: r[m][0]+=a0; r[m][1]+=a1
                    else: r[m]=[a0,a1]
        return S(r,o)
    __rmul__=__mul__
    def inv(p):
        c0,c1=p.c.get((0,0),[Fr(0),Fr(0)])
        # 1/(c0+eps c1)
        i0=S({(0,0):[1/c0,-c1/c0**2]},p.o)
        h=S({k:list(v) for k,v in p.c.items() if k!=(0,0)},p.o)*i0   # p = c(1+h)
        r=S.const(1,p.o); t=S.const(1,p.o)
        for n in range(1,p.o+1):
            t=(t*h).scale(Fr(-1)); r=r+t
        return r*i0
    def d(p,i):
        r={}
        for k,v in p.c.items():
            if k[i]>0:
                m=(k[0]-1,k[1]) if i==0 else (k[0],k[1]-1)
                r[m]=[k[i]*v[0],k[i]*v[1]]
        return S(r,p.o-1)
    def val(p): return p.c.get((0,0),[Fr(0),Fr(0)])

def var(i,x0,o=ORD):
    return S({(0,0):[Fr(x0),Fr(0)], ((1,0) if i==0 else (0,1)):[Fr(1),Fr(0)]},o)

def eps(p):  # multiply by eps
    return S({k:[Fr(0),v[0]] for k,v in p.c.items()},p.o)

def E_from_hessian(H11,H12,H22):
    """definition (3)"""
    det=(H11*H22-H12*H12).inv()
    g=[[H22*det,-(H12*det)],[-(H12*det),H11*det]]          # G_ij
    P=[(g[i][0].d(0)+g[i][1].d(1)).scale(Fr(-1,2)) for i in range(2)]
    R=(P[0].d(0)+P[1].d(1)).scale(Fr(2))
    dP=[[P[i].d(j) for i in range(2)] for j in range(2)]    # dP[j][i]=d^j P_i
    Ric=[[g[j][0]*dP[0][i]+g[j][1]*dP[1][i] for j in range(2)] for i in range(2)]
    dR=[R.d(0),R.d(1)]
    lam=(sum(((g[i][0]*dR[0]+g[i][1]*dR[1]).d(i) for i in range(2)),S({},2))).scale(Fr(1,2)) - (dP[0][0]*dP[1][1]-dP[0][1]*dP[1][0]).scale(Fr(8,3))
    dl=[lam.d(0),lam.d(1)]
    J=[g[i][0]*dl[0]+g[i][1]*dl[1]+Ric[i][0]*dR[0]+Ric[i][1]*dR[1] for i in range(2)]
    Ric_asym=(Ric[0][1]-Ric[1][0]).c
    return (J[0].d(0)+J[1].d(1)), R, lam, Ric, P, g

def hess_gs(a,b,s,X,Y):
    """second derivatives of
       1/2 x1 log x1 + 1/2 x2 log x2 - 1/2 (x1+x2) log(x1+x2) + rho log rho - (rho+1/s) log(1+s rho),  rho=(a x1+b x2)/2
       (LNO eq. CCLP-pot-gen); d^2/drho^2 [rho log rho-(rho+1/s)log(1+s rho)] = 1/rho - s/(1+s rho)"""
    rho=(X.scale(a)+Y.scale(b)).scale(Fr(1,2))
    k=rho.inv()-((rho.scale(s)+1).inv()).scale(s)
    q=(X+Y).inv().scale(Fr(1,2))
    H11=X.inv().scale(Fr(1,2))-q+k.scale(a*a/4)
    H12=-q+k.scale(a*b/4)
    H22=Y.inv().scale(Fr(1,2))-q+k.scale(b*b/4)
    return H11,H12,H22,rho

def Hrand(X,Y,co,a,b,s):
    H11,H12,H22,rho=hess_gs(a,b,s,X,Y)
    # poly p = sum co[i,j] x^i y^j
    def dp(di,dj):
        r=S.const(0,X.o)
        for (i,j),c in co.items():
            if i>=di and j>=dj:
                f=Fr(1)
                for k in range(di): f*=i-k
                for k in range(dj): f*=j-k
                t=S.const(c*f,X.o)
                for k in range(i-di): t=t*X
                for k in range(j-dj): t=t*Y
                r=r+t
        return r
    return H11+dp(2,0),H12+dp(1,1),H22+dp(0,2)
def zero(o): return S({},o)
def pde4(H11,H12,H22):
    det=(H11*H22-H12*H12).inv(); g11=H22*det; g12=-(H12*det); g22=H11*det
    o=H11.o; Z=zero(o)
    h=[[H11,H12,Z,Z],[H12,H22,Z,Z],[Z,Z,g11,g12],[Z,Z,g12,g22]]
    hi=[[g11,g12,Z,Z],[g12,g22,Z,Z],[Z,Z,H11,H12],[Z,Z,H12,H22]]
    d=lambda f,a: f.d(a) if a<2 else zero(f.o-1)
    r4=range(4)
    def tot(L,o):
        r=zero(o)
        for t in L: r=r+t
        return r
    dh=[[[d(h[b][c],a) for c in r4] for b in r4] for a in r4]     # dh[a][b][c]=d_a h_bc
    Gam=[[[tot([hi[a][e]*(dh[b][e][c]+dh[c][e][b]-dh[e][b][c]) for e in r4 if hi[a][e].c],o-1).scale(Fr(1,2)) for c in r4] for b in r4] for a in r4]
    tr=[tot([Gam[a][a][b] for a in r4],o-1) for b in r4]
    Ric=[[None]*4 for _ in r4]
    for b in r4:
        for c in range(b,4):
            t=tot([d(Gam[a][b][c],a) for a in r4],o-2)-d(tr[b],c)
            t=t+tot([Gam[a][a][e]*Gam[e][b][c]-Gam[a][c][e]*Gam[e][a][b] for a in r4 for e in r4 if (Gam[e][b][c].c or Gam[a][c][e].c)],o-2)
            Ric[b][c]=Ric[c][b]=t
    Rm=[[tot([hi[a][e]*Ric[e][b] for e in r4 if hi[a][e].c],o-2) for b in r4] for a in r4]   # R^a_b
    R=tot([Rm[a][a] for a in r4],o-2)
    Ric2=tot([Rm[a][b]*Rm[b][a] for a in r4 for b in r4],o-2)
    sq=h[0][0]*h[1][1]-h[0][1]*h[0][1]; assert (sq*(g11*g22-g12*g12)-1).c=={} or all(v==[0,0] for v in (sq*(g11*g22-g12*g12)-1).c.values())
    grad=lambda f:[tot([hi[a][b]*d(f,b) for b in (0,1)],f.o-1) for a in (0,1)]
    lap=lambda f: tot([d(grad(f)[a],a) for a in (0,1)],f.o-2)
    lam=lap(R).scale(Fr(1,2))+Ric2.scale(Fr(2,3))-(R*R).scale(Fr(1,3))
    gR=grad(R); W=[tot([Rm[a][b]*gR[b] for b in (0,1)],R.o-1) for a in (0,1)]
    return lap(lam)+d(W[0],0)+d(W[1],1),R,lam
def om(a,b,l,r2,c):                 # LNO omega, components along dphi^1,dphi^2
    D=a*(1+c)/2+b*(1-c)/2; l2=l*l
    A=r2/(2*l)+l/2*(1-D)-l**3/(12*r2)*(6*D-a*a-b*b+a*b-2*(a+b)-1)
    B=l*(a-b)/4*(1-l2*D/r2)*(1-c*c)
    return [A*(1-c)/a-B/a, A*(1+c)/b+B/b]
def data(a,b,s,x1,x2):
    X=var(0,x1); Y=var(1,x2)
    H11,H12,H22,rho=hess_gs(a,b,s,X,Y)
    E,R,lam,Ric,P,g=E_from_hessian(H11,H12,H22)
    v=lambda q:q.val()[0]
    dR=[R.d(0),R.d(1)]; dl=[lam.d(0),lam.d(1)]
    J=[v(g[i][0]*dl[0]+g[i][1]*dl[1]+Ric[i][0]*dR[0]+Ric[i][1]*dR[1]) for i in range(2)]
    return v(R),v(lam),[[v(P[i].d(j)) for i in range(2)] for j in range(2)],[[v(H11),v(H12)],[v(H12),v(H22)]],J
def dom(a,b,l,x1,x2,h=Fr(1,10**12)):
    def omx(y1,y2):
        rr=2*(a*y1+b*y2); cc=(b*y2-a*y1)/(b*y2+a*y1); return om(a,b,l,rr,cc)
    out=[]
    for j in range(2):
        d=(h,0) if j==0 else (0,h)
        wp=omx(x1+d[0],x2+d[1]); wm=omx(x1-d[0],x2-d[1]); out.append([(wp[i]-wm[i])/(2*h) for i in range(2)])
    return out  # out[j][i]=d^j w_i
def Lam(a,b,l,x1,x2):
    R,lam,dP,H,J=data(a,b,4/l**2,x1,x2); w=dom(a,b,l,x1,x2); k=l**3/48
    # j=2,i=1: d^2 w_1 = k[R d^2P_1 + Lambda G^{22}] ; j=1,i=2: d^1 w_2 = k[R d^1P_2 - Lambda G^{11}]
    L1=(w[1][0]/k-R*dP[1][0])/H[1][1]; L2=-(w[0][1]/k-R*dP[0][1])/H[0][0]
    # diagonal: d^1 w_1=k[R d^1P_1-(R^2/4+lam)+Lambda G^{12}], d^2 w_2=k[R d^2P_2-(..)-Lambda G^{12}]
    e1=w[0][0]/k-(R*dP[0][0]-(R*R/4+lam)+L1*H[0][1]); e2=w[1][1]/k-(R*dP[1][1]-(R*R/4+lam)-L1*H[0][1])
    return L1,float(L1-L2),float(e1),float(e2),J

if __name__=='__main__':
    random.seed(3)
    for t in range(3):
        a,b,s=Fr(random.randint(1,9),10),Fr(random.randint(1,9),10),Fr(random.randint(1,9),4); x1,x2=Fr(random.randint(1,20),7),Fr(random.randint(1,20),9)
        co={(3,0):Fr(random.randint(-5,5),40),(2,1):Fr(random.randint(-5,5),40),(1,2):Fr(random.randint(-5,5),40),(0,3):Fr(random.randint(1,5),40),(2,2):Fr(1,130),(4,0):Fr(1,170),(1,3):Fr(-1,190),(5,1):Fr(1,900)}
        H=Hrand(var(0,x1),var(1,x2),co,a,b,s); p,R4,l4=pde4(*H); E,R,lam,Ric,P,g=E_from_hessian(*H)
        assert E.val()[0]!=0 and p.val()[0]==E.val()[0] and R4.val()[0]==R.val()[0] and l4.val()[0]==lam.val()[0]
    print('(2.1), R and lambda_1 agree with the 4-dimensional covariant expressions, 3 random metrics, exact: PASS',flush=True)
    for t in range(6):
        a,b=Fr(random.randint(1,12),13),Fr(random.randint(1,10),11); x1,x2=Fr(random.randint(1,40),random.randint(3,19)),Fr(random.randint(1,40),random.randint(3,19)); r0=(a*x1+b*x2)/2
        for s in (Fr(random.randint(1,30),7),-Fr(random.randint(1,9),10)/r0,Fr(0)):
            E,R,lam,Ric,P,g=E_from_hessian(*hess_gs(a,b,s,var(0,x1),var(1,x2))[:3]); T=1+a+b+3*(a-b)*(b*x2-a*x1)/(2*r0); assert E.val()[0]==0 and R.val()[0]==-(6*s*r0+3-T)/r0 and Ric[0][1].val()[0]==Ric[1][0].val()[0]
    print('E[g_s]=0, R(g_s), symmetry of Ric_ij, 18 random points, s of both signs and 0, exact: PASS',flush=True)
    random.seed(5); n=0
    while n<8:
        a,b=Fr(random.randint(1,19),20),Fr(random.randint(1,19),20)
        if -9*a*a*b*b+6*a*b*(a+b+1)**2-(a+b+1)**3*(a+b-Fr(1,3))<=0: continue
        n+=1; l=Fr(random.randint(1,9),random.randint(1,5)); x1,x2=Fr(random.randint(1,40),random.randint(1,9)),Fr(random.randint(1,40),random.randint(1,9)); L,d,e1,e2,J=Lam(a,b,l,x1,x2); h=Fr(1,10**7)
        d1=(Lam(a,b,l,x1+h,x2)[0]-Lam(a,b,l,x1-h,x2)[0])/(2*h); d2=(Lam(a,b,l,x1,x2+h)[0]-Lam(a,b,l,x1,x2-h)[0])/(2*h); A,A6=[[abs(float(Lam(a,b,l,*x)[0])) for x in ((y,x2),(x1,y))] for y in (Fr(1,10**9),Fr(1,10**6))]          # Lambda vanishes linearly on the axes
        sc=abs(float(J[0]))+abs(float(J[1]))+1e-12; assert max(abs(d),abs(e1),abs(e2))<1e-15*(1+abs(float(L))) and abs(float(J[0]-d2))+abs(float(J[1]+d1))<1e-6*sc and all(u<=2e-3*v+1e-20 for u,v in zip(A,A6)) and (a==b or abs(float(L))>1e-12),(a,b,x1,x2,float(L),d,e1,e2,A,float(J[0]-d2)/sc,float(J[1]+d1)/sc)
        print('a=%s b=%s: Lambda=%.4g; residuals of the four components <%.0e; Lambda at x_i=1e-9: %.0e, %.0e'%(a,b,float(L),max(abs(d),abs(e1),abs(e2))+1e-30,*A),flush=True)
    print('formula for d omega against omega of CCLP: PASS')
