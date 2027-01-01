#!/usr/bin/env python3
"""Checks for Section 4.15 (Theorem 9): thin layer pocket.
 1. sympy: conformal formulas (4.51), (4.52) and the scalar curvature: at one sample point for g' = dz^2+a(z)^2 g_S2 and general v, and exactly (symbolically) for
    g' = dz^2+A(x,z)^2 dx^2+B(x,z)^2 dy^2, v = v(x,z).
 2. model pocket (spherical cap with H' < 0 <= H): R(g_delta) > 0 on P, exact data at z = 0, mean convex outer boundary.
 3. zeros s_-, s_+ of h, signs, integral of h between them; stability of the corresponding slices in the model.
 4. limit equation: radial solutions of w'' + w'/r = h(w) that start in [0,1] are unstable (first eigenvalue on a large disc < 0) or unbounded below/above.
Run time: a few seconds."""
import sympy as sp, numpy as np, sys
ok=True
def check(name,c,info=""):
    global ok
    ok=ok and bool(c); print(("PASS " if c else "FAIL ")+name+("  "+info if info else ""))
# ---------- 1. formulas
z,x1,x2=sp.symbols('z x1 x2',real=True)
a=sp.Function('a')(z); v=sp.Function('v')(x1,x2,z)
# metric g' = dz^2 + a(z)^2 * round metric in stereographic coordinates (general enough for the formulas at a point)
lam=4/(1+x1**2+x2**2)**2
co=[x1,x2,z]
gp=sp.diag(a**2*lam,a**2*lam,1); g=(v**4*gp)
def ricci(g):
    gi=g.inv(); n=3
    G=[[[sum(gi[i,l]*(sp.diff(g[l,j],co[k])+sp.diff(g[l,k],co[j])-sp.diff(g[j,k],co[l])) for l in range(n))/2 for k in range(n)] for j in range(n)] for i in range(n)]
    def R(j,k): return sum(sp.diff(G[i][j][k],co[i])-sp.diff(G[i][j][i],co[k])+sum(G[i][i][l]*G[l][j][k]-G[i][k][l]*G[l][j][i] for l in range(n)) for i in range(n))
    return sp.Matrix(n,n,lambda j,k:R(j,k)),gi
Rg,gi=ricci(g); Rp,gpi=ricci(gp)
det=lambda m:m[0,0]*m[1,1]*m[2,2]
def lap(f,g):
    gi=g.inv(); s=sp.sqrt(det(g)); return sum(sp.diff(s*gi[i,i]*sp.diff(f,co[i]),co[i]) for i in range(3))/s
phi=2*sp.log(v)
grad2=sum(gpi[i,i]*sp.diff(phi,co[i])**2 for i in range(3))
rhs=Rp[2,2]-sp.diff(phi,z,2)+sp.diff(phi,z)**2-lap(phi,gp)-grad2
sub={x1:sp.Rational(1,3),x2:sp.Rational(-2,5)}
def num(e):
    aa=1+z/3+z**2/7; vv=1+x1*z/5+x2**2/9+z**2/11+x1**2*x2/13+z*x2/17
    e=e.subs(v,vv).subs(a,aa).doit(); return float(e.subs({x1:sp.Rational(1,3),x2:sp.Rational(-2,5),z:sp.Rational(1,4)}))
check("Ricci formula",abs(num(Rg[2,2])-num(rhs))<1e-10,"%.12f %.12f"%(num(Rg[2,2]),num(rhs)))
scal=sum(gi[i,i]*Rg[i,i] for i in range(3)); scalp=sum(gpi[i,i]*Rp[i,i] for i in range(3))
check("scalar curvature v^5 R = -8 Lap v + R' v",abs(num(v**5*scal)-num(-8*lap(v,gp)+scalp*v))<1e-9)
mc=sp.diff(sp.log(sp.sqrt(g[0,0]*g[1,1])),z)/v**2      # d/dn log(area element), n = v^{-2} d_z
check("mean curvature v^{-2}(H'+4 v_z/v)",abs(num(mc)-num((2*sp.diff(a,z)/a+4*sp.diff(v,z)/v)/v**2))<1e-12)
# the same three identities, exact: g' = dz^2 + A(x,z)^2 dx^2 + B(x,z)^2 dy^2, v = v(x,z) arbitrary (ansatz of reviewer 28a)
Ax,Bx,vx=[sp.Function(n)(x1,z) for n in ('A','B','v')]
gq=sp.diag(Ax**2,Bx**2,1); gv=vx**4*gq
Rv,giv=ricci(gv); Rq,giq=ricci(gq)
def lapq(f): return (sp.diff(Bx/Ax*sp.diff(f,x1),x1)+sp.diff(Ax*Bx*sp.diff(f,z),z))/(Ax*Bx)
ph=2*sp.log(vx); g2=sp.diff(ph,x1)**2/Ax**2+sp.diff(ph,z)**2
check("Ricci formula, exact",sp.simplify(Rv[2,2]-(Rq[2,2]-sp.diff(ph,z,2)+sp.diff(ph,z)**2-lapq(ph)-g2))==0)
sv=sum(giv[i,i]*Rv[i,i] for i in range(3)); sq=sum(giq[i,i]*Rq[i,i] for i in range(3))
check("scalar curvature, exact",sp.simplify(vx**5*sv-(-8*lapq(vx)+sq*vx))==0)
check("mean curvature, exact",sp.simplify(sp.diff(vx**4*Ax*Bx,z)/(vx**6*Ax*Bx)-(sp.diff(Ax*Bx,z)/(Ax*Bx)+4*sp.diff(vx,z)/vx)/vx**2)==0)
# ---------- 2. model
def bump(t): # smooth step 0 -> 1 on [0,1]
    t=np.clip(t,1e-12,1-1e-12); e1=np.exp(-1/t); e2=np.exp(-1/(1-t)); return e1/(e1+e2)
S=np.linspace(-3,3,600001); ds=S[1]-S[0]
def make_theta():
    # increasing -1 -> 2 on [-1,-1/2]; decreasing 2 -> 0 on [-1/2,1] with theta(0)=1
    up=-1+3*bump((S+1)/0.5)
    t=(S+0.5)/1.5
    dn=1-bump(t)          # value at t=1/3 is q; use power to get theta(0)=1
    q=1-bump(np.array([1/3.]))[0]; p=np.log(0.5)/np.log(q)
    th=np.where(S<=-1,-1.,np.where(S<=-0.5,up,np.where(S<1,2*dn**p,0.)))
    return th
th=make_theta(); dth=np.gradient(th,ds); Th=np.cumsum(th)*ds; Th-=np.interp(0,S,Th)
check("theta(0)=1",abs(np.interp(0,S,th)-1)<1e-4); check("theta(-1/2)=2",abs(np.interp(-.5,S,th)-2)<1e-4)
m=(S>-0.45)&(S<0.9); check("theta' < 0 on (-1/2,1)",(dth[m]<0).all())
m=(S>-0.95)&(S<-0.55); check("theta' > 0 on (-1,-1/2)",(dth[m]>0).all())
# g' = cap of the round sphere of radius L: dz^2 + (L sin((r0-z)/L))^2 g_S2, boundary radius 1 at z=0
L=4.0; r0=L*np.arcsin(1/L); Rp0=6/L**2
A=lambda zz:L*np.sin((r0-zz)/L); dA=lambda zz:-np.cos((r0-zz)/L); H1=2*dA(0.)/A(0.)
for H0 in (0.0,0.5,2.0,6.0):
    psi=(H0-H1)/4
    good=[]
    for d in (0.1,0.03,0.01,0.003,0.001):
        zz=np.linspace(0,min(3*d,0.9*r0),60001); s=zz/d
        t=np.interp(s,S,th); dt=np.interp(s,S,dth); T=np.interp(s,S,Th)
        v_=1+d*psi*T; vz=psi*t; vzz=psi*dt/d
        lapv=vzz+2*dA(zz)/A(zz)*vz
        R=(-8*lapv+Rp0*v_)/v_**5
        good.append((d,R.min(),(2*dA(-d)/A(-d)+4*(psi*np.interp(-1,S,th))/(1+d*psi*np.interp(-1,S,Th)))))
    check("H=%.1f, H'=%.3f: R>0 on P for the smallest delta"%(H0,H1),good[-1][1]>0,"min R: "+", ".join("%.3g:%.3g"%(a_,b_) for a_,b_,_ in good))
    check("   outer boundary mean convex",good[-1][2]<0,"%.3f"%good[-1][2])
    h=H1+(H0-H1)*th
    sg=np.sign(h); idx=np.where(np.diff(sg)!=0)[0]
    zer=S[idx]; check("   exactly two zeros of h",len(zer)==2,str(zer))
    sm,sp_=zer
    check("   s_- in (-1,-1/2), s_+ in [0,1)",-1<sm<-.5 and -1e-3<=sp_<1)
    check("   integral of h over (s_-,s_+) > 0",np.sum(h[idx[0]:idx[1]])*ds>0,"%.3f"%(np.sum(h[idx[0]:idx[1]])*ds))
    # slices in the model: area (v^2 A)^2; second derivative with respect to the arclength at the critical slice
    for d in (0.003,):
        s=np.linspace(-1,1,200001); zz=s*d
        v_=1+d*psi*np.interp(s,S,Th); area=(v_**2*A(zz))**2
        cr=np.where(np.diff(np.sign(np.diff(area)))!=0)[0]
        kinds=["min" if area[c+1]<area[c-50] and area[c+1]<area[min(c+50,len(area)-1)] else "max" for c in cr]
        inside=[(round(s[c],3),k) for c,k in zip(cr,kinds)]
        check("   critical slices: minimum in C_delta, maximum in P",len(inside)==2 and inside[0][1]=="min" and inside[0][0]<-.5 and inside[1][1]=="max" and inside[1][0]>=-1e-2,str(inside))
# ---------- 4. radial solutions of the limit equation
def radial(H0,H1,w0,Rmax=60.,n=60000):
    f=lambda w:H1+(H0-H1)*np.interp(w,S,th) if -3<w<3 else (H1 if w>=3 else 2*H1-H0)
    df=lambda w:(H0-H1)*np.interp(w,S,dth) if -3<w<3 else 0.
    dr=Rmax/n; r=dr/2; w=w0; p=0.; ph=1.; q=0.
    for i in range(n):
        # w''+w'/r=h(w), linearised radial equation ph''+ph'/r=h'(w)ph ; a zero of ph means: unstable
        k1=(p,f(w)-p/r,q,df(w)*ph-q/r)
        w2,p2,ph2,q2=w+dr/2*k1[0],p+dr/2*k1[1],ph+dr/2*k1[2],q+dr/2*k1[3]; r2=r+dr/2
        k2=(p2,f(w2)-p2/r2,q2,df(w2)*ph2-q2/r2)
        w+=dr*k2[0]; p+=dr*k2[1]; ph+=dr*k2[2]; q+=dr*k2[3]; r+=dr
        if ph<=0: return "unstable",r
        if w<-1: return "leaves w>=-1",r
    return "stable?",w
import time; t0=time.time(); res=[]
for H0 in (0.0,1.0):
    for w0 in (0.0,0.1,0.25,0.5,0.8,1.0):
        res.append((H0,w0)+radial(H0,-2.0,w0,40.,20000))
check("radial solutions with w(0) in [0,1]: none is stable and >= -1",all(r[2]!="stable?" for r in res),"; ".join("H=%g w0=%g %s r=%.1f"%r for r in res))
print("ALL PASSED" if ok else "SOME CHECK FAILED"); sys.exit(0 if ok else 1)
