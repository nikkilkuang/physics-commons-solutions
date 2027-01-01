"""Referee: two explicit positive S-matrices that separate (C_O) from (6.7) of [GJ] and from the wording of (A_O) in Section 0.
 (a) one pole at s=a (or t=a):  M_a=[1/(s-a)+1/(t-a)] sinh(pi sqrt x)/(pi sqrt x), x=(s-a)(t-a);  zeros f_0=2a-t, f_j=a-j^2/(t-a) (all with a pole at t=a);
     N=(s+t-2a) prod_j (1+x/j^2) = (s-f_0) prod_j (s-f_j) A_j B_j with A_j=t-a, B_j=1/j^2 : (6.7) holds on C x C, factor by factor polynomial.
 (b) M_b=V(s,t)(c+sin(pi s) sin(pi t)), V=Gamma(1-s)Gamma(1-t)/Gamma(1-s-t), c=1/2: residue at s=n is c (t)_n/(n-1)!;
     at t1=-1/6 infinitely many pairs of zeros collide (sin pi s=1, s=1/2+2m), all of order 2, all branches of one analytic function arcsin(-c/sin pi t)/pi."""
import mpmath as mp, sympy as sp
mp.mp.dps=30
# (a)
s,t,a=sp.symbols('s t a'); x=(s-a)*(t-a)
B=lambda s,t,a: (lambda r: mp.mpf(1) if r==0 else mp.sinh(mp.pi*r)/(mp.pi*r))(mp.sqrt((s-a)*(t-a)))
A0=mp.mpf(1); S,T=mp.mpc(0.3,0.4),mp.mpc(2.1,-0.7)
P=mp.mpf(1)
for j in range(1,20001): P*=1+(S-A0)*(T-A0)/mp.mpf(j)**2
print("(a) product/sinh form-1 = %s (tail ~ x/J=%s) ; factor identity (t-a)(s-f_j)/j^2=1+x/j^2:"%(mp.nstr(abs(P/B(S,T,A0)-1),3),mp.nstr(abs((S-A0)*(T-A0)/20000),3)), sp.simplify((t-a)*(s-(a-sp.Symbol('j')**2/(t-a)))/sp.Symbol('j')**2-1-x/sp.Symbol('j')**2)==0,"; B(a,t)=",B(A0,mp.mpf(3.3),A0))
# (b)
c=mp.mpf(1)/2
V=lambda s,t: mp.gamma(1-s)*mp.gamma(1-t)*mp.rgamma(1-s-t)
Mb=lambda s,t: V(s,t)*(c+mp.sinpi(s)*mp.sinpi(t))
d=mp.mpf(10)**(-12)
print("(b) residues at s=n / [c (t)_n/(n-1)!] -1 :",[mp.nstr(abs((d*Mb(n+d,mp.mpf('1.3'))-d*Mb(n-d,mp.mpf('1.3')))/2/(c*mp.rf(mp.mpf('1.3'),n)/mp.factorial(n-1))-1),2) for n in (1,2,5)])
def theta2(t):            # theta^2, theta=arccos(u)/pi, u=-c/sin(pi t): holomorphic near u=1
    u=-c/mp.sinpi(t); return (mp.acos(u)/mp.pi)**2
def pairs(s,t,K):         # partial product over the pairs |m|<=K, normalised by the values at theta=0,s=0-type constants
    th=theta2(t); p=((s-mp.mpf(1)/2)**2-th)
    for m in range(1,K+1): p*=((s-mp.mpf(1)/2-2*m)**2-th)*((s-mp.mpf(1)/2+2*m)**2-th)/mp.mpf(4*m*m)**2
    return p
s0=mp.mpc(0.2,0.3); r=mp.mpf('0.07'); t1=-mp.mpf(1)/6
f=lambda t: (mp.sinpi(s0)+c/mp.sinpi(t))
print("    paired partial products K=50,200,800 against sin(pi s)-u, ratio/(ratio at K=800):")
for K in (50,200,800):
    v=[f(t1+r*mp.expjpi(2*(k+mp.mpf(1)/2)/8))/pairs(s0,t1+r*mp.expjpi(2*(k+mp.mpf(1)/2)/8),K) for k in range(8)]
    print("     K=%d: ratio on 8 points of |t-t1|=0.07: spread %s, value %s (single-valued, constant -pi^2/2=%s)"%(K,mp.nstr(max(abs(z/v[0]-1) for z in v),3),mp.nstr(v[0],8),mp.nstr(-mp.pi**2/2,8)))
# branch swap around t1 : continue s=1/2+2m+theta once around t1
u=lambda t:-c/mp.sinpi(t); th=mp.acos(u(t1+r))/mp.pi; th0=th
for k in range(1,401):
    z=mp.acos(u(t1+r*mp.expjpi(mp.mpf(2*k)/400)))/mp.pi; th=min((z,-z),key=lambda q:abs(q-th))
print("    theta after one turn / theta before =",mp.nstr(th/th0,6)," -> every pair 1/2+2m +- theta is exchanged at t1=-1/6 (infinitely many germs singular at one point of O)")
