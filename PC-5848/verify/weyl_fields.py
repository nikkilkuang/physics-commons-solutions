#!/usr/bin/env python3
"""Exact-derivative representation of the l=2 flat fields (8.1): h = TT(C1) chi1 + curl TT(C2) chi2 outside the light cone (r>|t|),
 chi1 = [p1 F(t+r) + q1 F(r-t)]/r with F=y^(5-z),  chi2 = [p2 G(t+r) + q2 G(r-t)]/r with G=y^(6-z)   (independent in/out amplitudes).
For z=2 (logarithmic case) the homogeneous solutions are spanned by [f(t+r)-f(t-r)]/r, f=y^3 log|y| resp. y^4 log|y| (amplitude p), and (t+r)^3/r resp. (t+r)^4/r (amplitude q).
A field component is a dictionary (a,b,c,k,j)->coefficient for x^a y^b z^c F^(k) r^-j, differentiated exactly.
Written by the agent that reviewed the first version of the solution (independent of check A2); extended here to z=2 and to the full Riemann tensor."""
import mpmath as mp, itertools
mp.mp.dps=230      # before the constants below are created
m=mp.mpf
eps=lambda i,j,k:(i-j)*(j-k)*(k-i)//2
def add(d,key,v):
    if v==0: return
    d[key]=d.get(key,0)+v
    if d[key]==0: del d[key]
def dx(T,i):
    out={}
    for (a,b,c,k,q),v in T.items():
        p=[a,b,c]
        if p[i]>0:
            p2=p[:]; p2[i]-=1; add(out,(*p2,k,q),v*p[i])
        p3=p[:]; p3[i]+=1
        add(out,(*p3,k+1,q+1),v); add(out,(*p3,k,q+2),-v*q)
    return out
def lin(*args):
    out={}
    for co,T in args:
        for key,v in T.items(): add(out,key,co*v)
    return out
lap=lambda T: lin(*[(1,dx(dx(T,i),i)) for i in range(3)])
dt=lambda T,s: {(a,b,c,k+1,q):s*v for (a,b,c,k,q),v in T.items()}
def TT(C,chi):
    L=lap(chi); LL=lap(L); dd=[[dx(dx(chi,i),j) for j in range(3)] for i in range(3)]
    CC=lin(*[(C[i][j],dd[i][j]) for i in range(3) for j in range(3)]); LCC=lap(CC)
    dL=[[dx(dx(L,i),j) for j in range(3)] for i in range(3)]
    return [[lin((C[i][j],LL),*[(-C[i][l],dL[l][j]) for l in range(3)],*[(-C[j][l],dL[l][i]) for l in range(3)],(m(1)/2,dx(dx(CC,i),j)),(m(1)/2 if i==j else 0,LCC)) for j in range(3)] for i in range(3)]
curl=lambda H:[[lin(*[(eps(i,k,l),dx(H[l][j],k)) for k in range(3) for l in range(3) if eps(i,k,l)!=0]) for j in range(3)] for i in range(3)]
C1=[[m(3)/10,m(1)/7,m(-2)/9],[m(1)/7,m(-9)/10,m(4)/11],[m(-2)/9,m(4)/11,m(6)/10]]
C2=[[m(-1)/3,m(2)/5,m(1)/8],[m(2)/5,m(3)/4,m(-5)/7],[m(1)/8,m(-5)/7,m(1)/3-m(3)/4]]
def deriv(kind,n,k,y):
    """k-th derivative of y^n (kind 'pow') or y^n log y (kind 'log', n integer), y>0"""
    if kind=='pow': return mp.ff(n,k)*y**(n-k)
    n=int(n)
    if k<=n: return mp.ff(n,k)*y**(n-k)*(mp.log(y)+mp.harmonic(n)-mp.harmonic(n-k))
    j=k-n; return mp.factorial(n)*(-1)**(j-1)*mp.factorial(j-1)*y**(-j)
def frame(th,ph):
    w=[mp.sin(th)*mp.cos(ph),mp.sin(th)*mp.sin(ph),mp.cos(th)]
    a=[mp.cos(th)*mp.cos(ph),mp.cos(th)*mp.sin(ph),-mp.sin(th)]; b=[-mp.sin(ph),mp.cos(ph),m(0)]
    return w,[(a[i]+1j*b[i])/mp.sqrt(2) for i in range(3)]
class Field:
    def __init__(s,z,p1,q1,p2,q2):
        s.z=z; one={(0,0,0,0,1):m(1)}; He=TT(C1,one); Hm=curl(TT(C2,one)); log=(z==2)
        if not log: parts=[(p1,He,1,5-z,'pow'),(q1,He,-1,5-z,'pow'),(p2,Hm,1,6-z,'pow'),(q2,Hm,-1,6-z,'pow')]
        else: parts=[(p1,He,1,3,'log'),(p1,He,-1,3,'log'),(q1,He,1,3,'pow'),(p2,Hm,1,4,'log'),(-p2,Hm,-1,4,'log'),(q2,Hm,1,4,'pow')]
        s.parts=[]; s.H={'el':(He,parts[:len(parts)//2]),'mag':(Hm,parts[len(parts)//2:])}
        for co,H,sg,n,kind in parts:
            cH=curl(H)
            E=[[lin((-m(1)/2,dt(dt(H[i][j],sg),sg))) for j in range(3)] for i in range(3)]
            B=[[lin((-m(1)/2,dt(cH[j][i],sg))) for j in range(3)] for i in range(3)]
            s.parts.append((co,sg,n,kind,E,B,[[dt(E[i][j],sg) for j in range(3)] for i in range(3)],[[dt(B[i][j],sg) for j in range(3)] for i in range(3)]))
    @staticmethod
    def ev(T,sg,n,kind,t,x):
        r=mp.sqrt(sum(c*c for c in x)); y=t+r if sg>0 else r-t; tot=m(0); cache={}
        for (a,b,c,k,q),v in T.items():
            if k not in cache: cache[k]=deriv(kind,n,k,y)
            tot+=v*x[0]**a*x[1]**b*x[2]**c*cache[k]/r**q
        return tot
    def val(s,idx,t,x):   # idx 0:E 1:B 2:dtE 3:dtB
        return [[sum(co*s.ev(rest[idx][i][j],sg,n,kind,t,x) for (co,sg,n,kind,*rest) in s.parts) for j in range(3)] for i in range(3)]
    def psi(s,t,x):       # R(l,m,l,m)=2(E-iB)_ij m^i m^j in the flat tetrad at (t,x)
        r=mp.sqrt(sum(c*c for c in x)); _,mm=frame(mp.acos(x[2]/r),mp.atan2(x[1],x[0])); E=s.val(0,t,x); B=s.val(1,t,x)
        return 2*sum((E[i][j]-1j*B[i][j])*mm[i]*mm[j] for i in range(3) for j in range(3))
    def riem(s,t,x):      # full tensor from E,B: R_titj=E_ij, R_tikl=eps_klj B_ij, R_ijkl=-eps_ija eps_klb E_ab
        E=s.val(0,t,x); B=s.val(1,t,x); R=[[[[m(0)]*4 for _ in range(4)] for _ in range(4)] for _ in range(4)]
        for i,j in itertools.product(range(3),repeat=2):
            R[0][i+1][0][j+1]=E[i][j]; R[i+1][0][j+1][0]=E[i][j]; R[0][i+1][j+1][0]=-E[i][j]; R[i+1][0][0][j+1]=-E[i][j]
        for i,k,l in itertools.product(range(3),repeat=3):
            v=sum(eps(k,l,j)*B[i][j] for j in range(3)); R[0][i+1][k+1][l+1]=v; R[i+1][0][k+1][l+1]=-v; R[k+1][l+1][0][i+1]=v; R[k+1][l+1][i+1][0]=-v
        for i,j,k,l in itertools.product(range(3),repeat=4):
            R[i+1][j+1][k+1][l+1]=-sum(eps(i,j,a)*eps(k,l,b)*E[a][b] for a in range(3) for b in range(3) if eps(i,j,a) and eps(k,l,b))
        return R
def contract(R,a,b,c,d): return sum(R[i][j][k][l]*a[i]*b[j]*c[k]*d[l] for i in range(4) for j in range(4) for k in range(4) for l in range(4) if R[i][j][k][l]!=0)
def sphere_rule(nth=5,nph=11):   # exact for polynomials of degree <= min(2 nth-1, nph-1) in Cartesian coordinates
    P=mp.taylor(lambda u: mp.legendre(nth,u),0,nth)[::-1]; xs=mp.polyroots(P,maxsteps=300,extraprec=300); out=[]
    for u in xs:
        dp=mp.polyval([c*(nth-i) for i,c in enumerate(P[:-1])],u); w=2/((1-u*u)*dp**2)
        for k in range(nph):
            ph=2*mp.pi*k/nph; s=mp.sqrt(1-u*u); out.append((w/2/nph,[s*mp.cos(ph),s*mp.sin(ph),u]))
    return out
