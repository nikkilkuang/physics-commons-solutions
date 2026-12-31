# Checks for Lemma D/(H): if G_{0,n}(s)=0 and G_{+,n+1}(s)=0 then s^2[lam(n+d-1)+y(eta^2-1)/eta] = eta(n+d-1)(y+d)(n-d_n), y=-mu_1
import sympy as sp
d,n,lam,y,s2=sp.symbols('d n lambda y s2'); eta=lam-1
dn=(-(d-1)+y/eta)/lam                       # from G_{0,n}=0 and -d_0(d_1+d-1)=s^2
d1=(-y-(d-1))/lam                           # mu_1=-y
# verify first relation: d_n=-(d_1+d-1)/eta
print('d_n relation:',sp.simplify(dn+(d1+d-1)/eta)==0)
dn1=s2/(n-dn)-(n+d-1)                       # recurrence (n-d_n)(d_{n+1}+n+d-1)=s^2
expr=lam*s2-eta*(lam*d1*dn1+(n+d-1))        # =0 iff G_{+,n+1}=0
claim=s2*(lam*(n+d-1)+y*(eta**2-1)/eta)-eta*(n+d-1)*(y+d)*(n-dn)
print('combined relation:',sp.simplify(expr*(n-dn)-claim)==0)
# numerical check of the bilinear form <-> multipliers: B_i(kappa,Y_n) = -(mu_n/s) y_{i,n}; done with quadrature for d=2 and d=3 (axisymmetric)
import mpmath as mp, sys
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from firstorder import Ball,cm,cp
mp.mp.dps=25
def test(dd,s,l,n,k):   # kappa = cos k theta (d=2) or P_k (d=3), test function order n
    B=Ball(dd,s,l); F,X=B.F(),B.X(); Y0=1-(dd-2)*F; Y1=dd*s-(dd-1)*X; L=B.dn(n)/s
    if dd==2:
        ang=lambda j,t: mp.cos(j*t); dang=lambda j,t:-j*mp.sin(j*t); meas=lambda t:1; nrm=mp.pi*(2 if n==0 else 1)
    else:
        ang=lambda j,t: mp.legendre(j,mp.cos(t)); dang=lambda j,t: mp.diff(lambda u: mp.legendre(j,mp.cos(u)),t); meas=lambda t:mp.sin(t); nrm=mp.mpf(2)/(2*n+1)
    rng=[0,mp.pi,2*mp.pi] if dd==2 else [0,mp.pi]
    b0=mp.quad(lambda t: ang(k,t)*((l-1)*(Y0/s*L*ang(n,t))-l*F*ang(n,t))*meas(t),rng)/nrm
    b1=mp.quad(lambda t: ang(k,t)*((l-1)*(Y1/s*mp.cos(t)*L*ang(n,t)-X/s**2*mp.sin(t)*dang(n,t))-l*X*mp.cos(t)*ang(n,t))*meas(t),rng)/nrm
    h=lambda j: 1 if j==k else 0
    sc=s**(n+dd-2)
    y0=B.G(n)/sc*h(n)
    if dd==2: c1,c2=(mp.mpf(1)/2,mp.mpf(1)/2) if n>1 else ((1,mp.mpf(1)/2) if n==1 else (0,mp.mpf(1)/2))
    else: c1,c2=(mp.mpf(n)/(2*n-1) if n>0 else 0),mp.mpf(n+1)/(2*n+3)
    y1=(c1*B.Km(n)*h(n-1)+c2*B.Kp(n)*h(n+1))/sc
    return b0+B.mu(n)/s*y0, b1+B.mu(n)/s*y1
for dd in (2,3):
    print('d=%d'%dd,[tuple(mp.nstr(t,3) for t in test(dd,mp.mpf('3.3'),mp.mpf('0.6'),n,k)) for (n,k) in ((0,1),(1,0),(1,2),(2,1),(2,3),(3,3),(4,3))])
