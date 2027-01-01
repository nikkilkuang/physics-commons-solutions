#!/usr/bin/env python3
"""Independent checks of the characteristic polynomials of deform_spectrum.py (closed forms used in the text).
 (1) closed forms = polynomials printed by deform_spectrum.py (l=0,1,>=2 ; n=1,>=2)
 (2) Lambda=0, |lambda|=1: all exponents are integers (BPS multi-string solutions exist there)
 (3) l=0 exponents = those of the cohomogeneity-one ODEs (Theorem A: n(n+1)=m2=2/(3(1+3a^2 l)))
 (4) exact extremal BTZ x S^2 in Gaussian null coordinates solves the full equations; its first-order part is the n=1,l=0 mode"""
import sympy as sp
n,L,h,mu,w,y,l=sp.symbols('n L h mu w y ell'); R=sp.Rational; H=h**2; k2=2-H/2; K=k2*L; s=H*n*(n+1)
eq=lambda a,b: sp.expand(a-b)==0
# --- (1)
P1=H*n*(n-1)-K; P2=H*(n+1)*(n+2)-K; P3=(s-K)**2-(H+R(4,3))*s-2*k2*K
q=lambda y: K**2-2*K*(y**2+mu*y+k2)+(y**2-H)*(y**2+2*mu*y)
gen_P=(L*h**2-4*L+2*h**2*n**2-2*h**2*n)*(L*h**2-4*L+2*h**2*n**2+6*h**2*n+4*h**2)*(3*L**2*h**4-24*L**2*h**2+48*L**2+12*L*h**4*n**2+12*L*h**4*n-6*L*h**4-48*L*h**2*n**2-48*L*h**2*n+48*L*h**2-96*L+12*h**4*n**4+24*h**4*n**3-12*h**4*n-16*h**2*n**2-16*h**2*n)
print('(1) AdS3xS2, l>=2,n>=2 metric sector:',eq(gen_P,2*P1*2*P2*12*P3))
gen_A1=L**2*h**4-8*L**2*h**2+16*L**2+4*L*h**4*n**2-2*L*h**4+4*L*h**3*mu*n-16*L*h**2*n**2+16*L*h**2-16*L*h*mu*n-32*L+4*h**4*n**4-4*h**4*n**2+8*h**3*mu*n**3-8*h**3*mu*n
gen_A2=L**2*h**4-8*L**2*h**2+16*L**2+4*L*h**4*n**2+8*L*h**4*n+2*L*h**4-4*L*h**3*mu*n-4*L*h**3*mu-16*L*h**2*n**2-32*L*h**2*n+16*L*h*mu*n+16*L*h*mu-32*L+4*h**4*n**4+16*h**4*n**3+20*h**4*n**2+8*h**4*n-8*h**3*mu*n**3-24*h**3*mu*n**2-16*h**3*mu*n
print('    CS sector: ',eq(gen_A1,4*q(h*n)),eq(gen_A2,4*q(-h*(n+1))))
one=lambda e: sp.expand(e.subs(n,1))
print('    n=1,l>=2:',eq(one(2*P2*12*P3),(L*h**2-4*L+12*h**2)*(3*L**2*h**4-24*L**2*h**2+48*L**2+18*L*h**4-48*L*h**2-96*L+24*h**4-32*h**2)),
      sp.expand(one(4*q(h*n))-(L*h**2-4*L)*(L*h**2-4*L+2*h**2+4*h*mu+8))==0, eq(one(4*q(-h*(n+1))),L**2*h**4-8*L**2*h**2+16*L**2+14*L*h**4-8*L*h**3*mu-48*L*h**2+32*L*h*mu-32*L+48*h**4-48*h**3*mu))
two=lambda e: sp.factor(e.subs(L,2))
print('    l=1: P1,P2,P3 ->',two(P1),'|',two(P2),'|',two(P3)); print('         q(hn) ->',two(q(h*n)),'| q(-h(n+1)) ->',two(q(-h*(n+1))))
print('    l=0: P3 ->',sp.factor(P3.subs(L,0)),'| q(hn) ->',sp.factor(q(h*n).subs(L,0)),'| q(-h(n+1)) ->',sp.factor(q(-h*(n+1)).subs(L,0)))
S=w*n*(n+1); D1=S-L; D2=(S-L)**2-2*L-2*w*S; D3=3*(S-L)**2-6*w*S-2*S-2*L*w-6*L+4*w
gD=(-L+n**2*w+n*w)*(L**2-2*L*n**2*w-2*L*n*w-2*L+n**4*w**2+2*n**3*w**2-n**2*w**2-2*n*w**2)*(3*L**2-6*L*n**2*w-6*L*n*w-2*L*w-6*L+3*n**4*w**2+6*n**3*w**2-3*n**2*w**2-2*n**2*w-6*n*w**2-2*n*w+4*w)
print('    dyonic, l>=2:',eq(gD,D1*D2*D3),'; l=1:',two(D1),'|',two(D2),'|',two(D3),'; l=0:',sp.factor(D3.subs(L,0)),'; n=1:',sp.factor(one(D1)),'|',sp.factor(one(D2)),'|',sp.factor(one(D3)))
# --- (2)
z={h:2/sp.sqrt(3)}
for sg in (1,-1):
    r=[]
    for m in (l+1,l-1,-l,-l-2):
        r.append(sp.simplify(q(sg*h*m).subs(mu,sg*h).subs(L,l*(l+1)).subs(z))==0)
    print(f'(2) Lambda=0, lambda={sg:+d}: CS quartic q(h m) has roots {sg:+d}*(l+1,l-1,-l,-l-2):',r)
print('    metric sector P1: n=l+1',sp.simplify(P1.subs({n:l+1,L:l*(l+1)}).subs(z))==0,' P2: n=l-1',sp.simplify(P2.subs({n:l-1,L:l*(l+1)}).subs(z))==0,' P3: n=l+1,l-1',[sp.simplify(P3.subs({n:v,L:l*(l+1)}).subs(z))==0 for v in (l+1,l-1)])
# --- (3)
a,lc=sp.symbols('a l',positive=True)
print('(3) dyonic l=0: n(n+1)=2/(3w), w=E0^2/B0^2 =',sp.simplify((1/(2*a**2)+R(3,2)*lc)/(1/(2*a**2))),' ; ODE value m2=2/(3(1+3a^2 l))')
# --- (4)
v,r,zz,th,ph,c1,mm=sp.symbols('v r z theta phi c1 mu'); X=[v,r,zz,th,ph]; Bm=sp.Symbol('B',positive=True); hh=sp.Symbol('h',positive=True)
Lam=(R(4,3)*Bm**2-hh**2)/2; a2=1/(Lam+R(4,3)*Bm**2)
g=sp.zeros(5); g[0,1]=g[1,0]=1; g[0,2]=g[2,0]=hh*(r+c1*r**2/2); g[2,2]=(1+c1*r)**2; g[3,3]=a2; g[4,4]=a2*sp.sin(th)**2
gi=g.inv().applyfunc(sp.simplify)
F=sp.zeros(5); F[3,4]=Bm*a2*sp.sin(th); F[4,3]=-F[3,4]
G=[[[sum(gi[i,d]*(sp.diff(g[d,b],X[c])+sp.diff(g[d,c],X[b])-sp.diff(g[b,c],X[d])) for d in range(5))/2 for c in range(5)] for b in range(5)] for i in range(5)]
F2=sp.simplify(sum((gi*F*gi.T)[i,j]*F[i,j] for i in range(5) for j in range(5))); FF=F*gi*F.T
ok=True
for b in range(5):
    for c in range(b,5):
        Rbc=sum(sp.diff(G[i][b][c],X[i])-sp.diff(G[i][b][i],X[c])+sum(G[i][i][d]*G[d][b][c]-G[i][c][d]*G[d][b][i] for d in range(5)) for i in range(5))
        ok&=sp.simplify(Rbc-Lam*g[b,c]-2*(FF[b,c]-g[b,c]*F2/6))==0
print('(4) 2dvdr+2h(r+c1 r^2/2)dvdz+(1+c1 r)^2dz^2+a^2 dOmega^2, F=B a^2 vol: solves the Einstein equations:',ok,'(F^F=0 and d*F=0 trivially); first order: X4=2c1, X1=h c1/2')
# --- (5) comparison with the published near-horizon exponent of extremal magnetic strings, arXiv:0708.2402 eqs. (alpha2),(gamma), k=1:
#     e^{2V} ~ (R-r_h)^gamma, R areal radius of S^2, V: AdS3 warp factor, linear in our affine r  =>  R-r_h ~ r^{1/gamma}, i.e. n = 1/gamma
x=sp.symbols('x',positive=True)                      # x = g^2 r_h^2, |Lambda|=4g^2, a=r_h
A=22*x+R(5,2)-sp.sqrt(228*x**2+R(9,4)+46*x); gam=(16*x-A+2)/A
B2=R(3,4)*(4*x+1); H_=(R(4,3)*B2+8*x)                # in units a=1: (4/3)B^2=1/a^2+|Lambda|, h^2=(4/3)B^2+2|Lambda|
nn=1/gam; print('(5) l=0 breathing mode: 3h^2(n^2+n-1)=4B^2 with n=1/gamma of 0708.2402:',sp.simplify(3*H_*(nn**2+nn-1)-4*B2)==0)
