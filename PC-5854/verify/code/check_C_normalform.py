"""Part C: the normal form at both ends and its commutators with D = z d_z and S = kappa d_kappa + z d_z."""
import sympy as sp
I=sp.I; h=sp.Rational(1,2)
z,k,kp,sg,w,lam,b,c0,c1,c2,x=sp.symbols('z kappa kappap sigma omega lambda b c0 c1 c2 x')
p0,p1,p2,p3=sp.symbols('p0:4')            # psi, psi', psi'', psi''' as independent symbols
def d(e): return sp.diff(e,z)+sp.diff(e,p0)*p1+sp.diff(e,p1)*p2+sp.diff(e,p2)*p3
D=lambda e:z*d(e)
ok=True
def chk(n,e):
    global ok
    g=sp.expand(sp.together(e)*1)
    g=sp.simplify(g)==0; ok&=g; print(('PASS ' if g else 'FAIL ')+n)
B=h-sg-2*I*w
# conjugation by P = z^B e^{i kappa/z}: D -> D + B - i kappa/z
conj=lambda e:D(e)+(B-I*k/z)*e
Vend=(kp*z+2*w+k/z)**2+2*I*sg*(kp*z-k/z)-lam
C0=(h-sg)**2-4*I*w*(h-sg)+2*k*kp-lam
Lpsi=D(D(p0))+2*B*D(p0)-2*I*k*p1+(C0+2*kp*(2*w+I*sg)*z+kp**2*z**2)*p0
chk('C1 P^-1 (d_y^2+V) P = D^2 + 2b D - 2 i kappa d_z + c0 + c1 z + c2 z^2',conj(conj(p0))+Vend*p0-Lpsi)
m,s=sp.symbols('m s'); dd=2*w-m; kr=w*x+2*w+dd/x; V=kr**2+2*I*s*x*sp.diff(kr,x)-lam
chk('C2 H+   : z = x,   kappa = 2w-m, kappa\' = w,    sigma = s',V-Vend.subs({z:x,k:dd,kp:w,sg:s},simultaneous=True))
chk('C2 scri+: z = 1/x, kappa = w,    kappa\' = 2w-m, sigma = -s',V-Vend.subs({z:1/x,k:w,kp:dd,sg:-s},simultaneous=True))
L=lambda e:D(D(e))+2*b*D(e)-2*I*k*d(e)+(c0+c1*z+c2*z**2)*e
chk('C3 [D,L] = 2 i kappa d_z + c1 z + 2 c2 z^2',D(L(p0))-L(D(p0))-(2*I*k*p1+(c1*z+2*c2*z**2)*p0))
chk('C4 (L + D + 2b) D psi = D f + f - (c + D c) psi, f = L psi',L(D(p0))+D(D(p0))+2*b*D(p0)-(D(L(p0))+L(p0)-(c0+2*c1*z+3*c2*z**2)*p0))
# d_z^n commuted: b -> b + n, extra zeroth-order terms
q1=d(L(p0)); 
chk('C5 d_z L psi = (L with b->b+1) psi\' + (2b+1) psi\' + (c1+2 c2 z) psi',q1-(D(D(p1))+2*(b+1)*D(p1)-2*I*k*p2+(c0+c1*z+c2*z**2)*p1+(2*b+1)*p1+(c1+2*c2*z)*p0))
# S = kappa d_kappa + z d_z; the coefficients depend on kappa through omega, kappa', lambda
K=sp.symbols('K'); W,Kp,La=[sp.Function(n)(K) for n in ('W','Kp','La')]
q0,q1_,q2_,q0k,q1k,q2k,q3=sp.symbols('q0 q1 q2 q0k q1k q2k q3')
def dz(e): return sp.diff(e,z)+sp.diff(e,q0)*q1_+sp.diff(e,q1_)*q2_+sp.diff(e,q2_)*q3+sp.diff(e,q0k)*q1k+sp.diff(e,q1k)*q2k
def dk(e): return sp.diff(e,K)+sp.diff(e,q0)*q0k+sp.diff(e,q1_)*q1k+sp.diff(e,q2_)*q2k
DD=lambda e:z*dz(e); S=lambda e:K*dk(e)+z*dz(e)
bk=h-sg-2*I*W; c0k=(h-sg)**2-4*I*W*(h-sg)+2*K*Kp-La; e1=2*Kp*(2*W+I*sg); e2=Kp**2
Lk=lambda e:DD(DD(e))+2*bk*DD(e)-2*I*K*dz(e)+(c0k+e1*z+e2*z**2)*e
dK=lambda e:sp.diff(e,K)
chk('C6 [S,L] = 2(kappa b_kappa) D + kappa c0_kappa + (c1 + kappa c1_kappa) z + (2 c2 + kappa c2_kappa) z^2',
    S(Lk(q0))-Lk(S(q0))-(2*K*dK(bk)*DD(q0)+(K*dK(c0k)+(K*dK(e1)+e1)*z+(K*dK(e2)+2*e2)*z**2)*q0))
# Lemma 10.2: at null infinity (kappa = w, kappa' = 2w-m, sigma = -s) the field d_w + w^-1 vp D, vp any function of (w,z), D = z d_z
v=sp.symbols('v',positive=True); ps=sp.Function('psi')(v,z); vp=sp.Function('vp')(v,z); lv=sp.Function('Lam')(v); Dz=lambda e:z*sp.diff(e,z)
sI=-s; bI=h-sI-2*I*v; kq=2*v-m; cI=(h-sI)**2-4*I*v*(h-sI)+2*v*kq-lv+2*kq*(2*v+I*sI)*z+kq**2*z**2
LI=lambda e:Dz(Dz(e))+2*bI*Dz(e)-2*I*v*sp.diff(e,z)+cI*e; Sv=lambda e:sp.diff(e,v)+vp*Dz(e)/v
A2=-2*Dz(vp)/v; A1=-4*I-2*I*(1-vp)/z+2*I*Dz(vp)/z-(Dz(Dz(vp))+2*bI*Dz(vp))/v; A0=sp.diff(cI,v)+vp*Dz(cI)/v
chk('C7 [d_w + w^-1 vp D, L] = A2 D^2 + A1 D + A0 with the coefficients of Lemma 10.2',(Sv(LI(ps))-LI(Sv(ps))-(A2*Dz(Dz(ps))+A1*Dz(ps)+A0*ps)).doit())
# Lemma 10.4: at H+, sigma = 1, w = 0 (kappa = -m, kappa' = 0, lambda = (l+1/2)^2)
Lz=Lpsi.subs({sg:1,w:0,k:-m,kp:0},simultaneous=True); el=sp.symbols('l')
chk('C8 (3.1) at w = 0, sigma = 1: z^2 psi\'\' + 2 i m psi\' - l(l+1) psi',Lz.subs(lam,(el+h)**2)-(z**2*p2+2*I*m*p1-el*(el+1)*p0))
for l_ in (1,2,3,4):
    a=[sp.Integer(1)]
    for n_ in range(l_+1): a.append(a[n_]*(l_*(l_+1)-n_*(n_-1))/(2*I*m*(n_+1)))
    Ph=sum(q*z**j for j,q in enumerate(a)); chk('C8 polynomial solution of degree l+1, l = %d, leading coefficient not 0'%l_,z**2*sp.diff(Ph,z,2)+2*I*m*sp.diff(Ph,z)-l_*(l_+1)*Ph if a[-1]!=0 else 1)
print('PART C','ALL PASS' if ok else 'FAILED')
