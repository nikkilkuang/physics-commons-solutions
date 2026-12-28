"""Equation (1.6) and Remark 7.4 of solution.md, for p=(1-x^2)(1+q x^2)+c x (c=0: the case of the text), exact in Q(z,x,c) resp. Q(w,x,r,c,j):
 (a) Q=V/E-P'^2/4-lam B/E-1/4 equals 5/4+(15/4)W with W'^2=4W^3-(4/3)W-g3, g3=4J/(27E^3), J=2(1-q)((1-q)^2+36q)+27qc^2
 (b) closed form and strict monotonicity of g3(z) for c=0
 (c) the near-horizon metric (1.1) with p in place of p0 satisfies Ric=lam g; the background equations (2.5) hold
 (d) numerically: the real period of the Weierstrass function with invariants 4/3, g3 is pi/alpha(z)."""
import sympy as sp, mpmath as mp
from sympy.polys.fields import field
from sympy import QQ
def exact():
    K,z,x,c=field('z,x,c',QQ); r=lambda a,b=1:K(QQ(a,b)); lam=3*(1-z)/(3+z); q=lam*z/3; E=z-lam; B=1+z*x**2
    p=(1-x**2)*(1+q*x**2)+c*x; p1=p.diff(x); p2=p1.diff(x); V=-2*p2+p1**2/p-2*lam*B; p0=(1-x**2)*(1+q*x**2)
    print('V(c=0) is the potential of section 0.1:',V.subs(c,0)==4-4*q-2*lam+2*q*x**2+4*(1+q)**2*x**2/p0 if hasattr(V,'subs') else None)
    Q=V/E-p1**2/(16*E*p)-lam*B/E-r(1,4); W=(Q-r(5,4))*r(4,15); J=2*(1-q)*((1-q)**2+36*q)+27*q*c**2; g3=4*J/(27*E**3)
    print("(a) W'^2=4W^3-(4/3)W-g3:",p/E*W.diff(x)**2==4*W**3-r(4,3)*W-g3)
    f=2*(1-q)*((1-q)**2+36*q)/(2*E**3); print('(b) g3(z,c=0)=(8/27)(3+z^2)(z^4-36z^3-66z^2+108z+9)/(z^2+6z-3)^3:',r(8,27)*f==r(8,27)*(3+z**2)*(z**4-36*z**3-66*z**2+108*z+9)/(z**2+6*z-3)**3,
          '; (27/8) dg3/dz=-54(3-z)^3(1+z)^3/(z^2+6z-3)^4:',f.diff(z)==-54*(3-z)**3*(1+z)**3/(z**2+6*z-3)**4)
def metric():
    w,x,r,c,j=sp.symbols('w x r c j'); z=w**2; lam=3*(1-z)/(3+z); q=lam*z/3; E=z-lam; k=2*w/j; B=1+z*x**2; p=(1-x**2)*(1+q*x**2)+c*x; S=j**2*p/B
    X=[sp.Symbol('v'),r,x,sp.Symbol('f')]; g=sp.zeros(4); g[0,0]=-E*B*r**2+S*k**2*r**2; g[0,1]=g[1,0]=B; g[0,3]=g[3,0]=-S*k*r; g[3,3]=S; g[2,2]=B/p
    gi=g.inv().applyfunc(sp.factor); R=range(4)
    G=[[[sp.together(sum(gi[a,e]*(sp.diff(g[e,b],X[d])+sp.diff(g[e,d],X[b])-sp.diff(g[b,d],X[e])) for e in R)/2) for d in R] for b in R] for a in R]
    ric=lambda b,d: sum(sp.diff(G[a][b][d],X[a])-sp.diff(G[a][b][a],X[d])+sum(G[a][a][e]*G[e][b][d]-G[a][d][e]*G[e][b][a] for e in R) for a in R)
    print('(c) Ric=lam g for the near-horizon metric with p0+c x, all c, j:',all(sp.simplify(ric(b,d)-lam*g[b,d])==0 for b in R for d in range(b,4)),end='')
    D=lambda f: sp.diff(f,x); q1=p/E; P1=D(p)/(2*p); be=D(B)/B; ps=2*P1-be; th=2*w/B; sec=lambda f1: q1*D(f1)+q1*P1*f1; eta=2*lam/E
    print(' ; (2.5):',all(sp.simplify(e)==0 for e in (sec(P1)+1+q1*P1**2+eta*B,sec(ps)+q1*th**2+eta*B+q1*P1*ps,sec(be)-q1*P1*ps+q1*ps**2/2-q1*th**2/2)))
def periods():
    mp.mp.dps=30
    for z in ('0.5','0.7','0.95','1.3','2','2.9'):
        z=mp.mpf(z); lam=3*(1-z)/(3+z); q=lam*z/3; E=z-lam; g3=mp.mpf(8)/27*(3+z*z)*(z**4-36*z**3-66*z**2+108*z+9)/(z*z+6*z-3)**3
        e1=max(mp.re(t) for t in mp.polyroots([4,0,-mp.mpf(4)/3,-g3],maxsteps=200,extraprec=200) if abs(mp.im(t))<1e-20)
        A,C=4*e1,4*e1*e1-mp.mpf(4)/3; L=2*mp.quad(lambda u: 2/mp.sqrt(4*u**4+3*A*u*u+(8*e1*e1+C)),[0,1,mp.inf])      # t=e1+u^2, 4t^3-g2 t-g3=u^2(4u^4+12 e1 u^2+12e1^2-g2)
        print('(d) z=%s: |period - pi/alpha| = %.1e'%(mp.nstr(z,4),abs(L-2*mp.sqrt(E)*mp.ellipk(-q))))
if __name__=='__main__': exact(); metric(); periods()
