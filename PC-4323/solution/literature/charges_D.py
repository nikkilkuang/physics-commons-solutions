"""Charges of the family D (conventions of arXiv:1812.08285, eqs for Q and J_i; there F=2*calF): with u=|A|^2, vol=4E^{3/2} dx dphi1 dphi2
 int_H ( *calF + (2/sqrt3) a^calF ) = (sqrt3/2) e int (1+2u)/Gam vol = 8 sqrt3 pi^2 E  ->  Q = sqrt3 pi E ;  J_i ~ int e (3+4u) A_i/Gam vol = 0.   mpmath, 40 digits."""
import mpmath as mp, random
mp.mp.dps=40; rng=random.Random(5)
for t in range(5):
    Gp,Gm=mp.mpf(rng.randint(5,40))/10,mp.mpf(rng.randint(5,40))/10; E=mp.sqrt(Gp*Gm)*mp.mpf(rng.randint(2,10))/10; e=mp.sqrt(E); g2=Gp*Gm; s=mp.sqrt(g2-E*E)
    G=lambda x: Gp*x**2+Gm*(1-x)**2+(4*g2/E-2*E)*x*(1-x)
    P1=lambda x: Gp**3*x**3+3*E*Gp**2*x**2*(1-x)+3*Gp*(3*g2-2*E**2)*x*(1-x)**2+E**3*(1-x)**3
    P2=lambda x: Gm**3*(1-x)**3+3*E*Gm**2*(1-x)**2*x+3*Gm*(3*g2-2*E**2)*(1-x)*x**2+E**3*x**3
    l11=lambda x:4*(1-x)*P1(x)/G(x)**2; l22=lambda x:4*x*P2(x)/G(x)**2; l12=lambda x:12*x*(1-x)*(g2-E**2)*(Gp*x**2+Gm*(1-x)**2-E*x*(1-x))/G(x)**2
    a1=lambda x:2*s*(1-x)*(2*Gp*x-E*(1-x))/(e*G(x)); a2=lambda x:2*s*x*(2*Gm*(1-x)-E*x)/(e*G(x))
    u=lambda x:(l22(x)*a1(x)**2-2*l12(x)*a1(x)*a2(x)+l11(x)*a2(x)**2)/(l11(x)*l22(x)-l12(x)**2)
    I=lambda f: mp.quad(f,[0,mp.mpf(1)/4,mp.mpf(1)/2,mp.mpf(3)/4,1])*4*E**mp.mpf('1.5')*4*mp.pi**2
    q=mp.sqrt(3)/2*e*I(lambda x:(1+2*u(x))/G(x))/(8*mp.pi)
    j=[e*I(lambda x:(3+4*u(x))*a(x)/G(x)) for a in (a1,a2)]
    print('Q/(sqrt3 pi E)-1 = %s  J1,J2 integrals = %s %s   |A| part: %s'%(mp.nstr(q/(mp.sqrt(3)*mp.pi*E)-1,3),mp.nstr(j[0],3),mp.nstr(j[1],3),mp.nstr(I(lambda x:abs(a1(x))/G(x)),5)))
