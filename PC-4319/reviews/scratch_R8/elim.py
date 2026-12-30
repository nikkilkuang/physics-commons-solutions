import sympy as sp
r,L=sp.symbols('r L'); f=1-2/r; fp=sp.diff(f,r); d=lambda F,n=1: sp.diff(F,r,n)
B=sp.Function('B')(r); A=-B/2
Jp=d(B)+fp/f*B
J=(r**2*fp*d(B)+(L-2*f+r**2*fp**2/f)*B)/(L-2)
Ett=lambda A,B,J,J1,J2: f*J2+(3*f/r+fp/2)*J1-(L-2)/(2*r**2)*J-f/r*d(B)-(f/r**2+fp/r+L/(2*r**2))*B
Err=lambda A,B,J,J1: 2*f/r*d(A)-L/r**2*A+(f/r+fp/2)*J1-(L-2)/(2*r**2)*J-(f/r**2+fp/r)*B
Ert=lambda A,B,J1: -d(A)+(1/r-fp/(2*f))*A+(1/(2*r)+fp/(4*f))*B-J1/2
print('l>=2: E_rth=0 with J1  :',sp.simplify(Ert(A,B,Jp)))
print('l>=2: E_rr=0 with J    :',sp.simplify(Err(A,B,J,Jp)))
print('l>=2: r^2/f-form of E_tt:',sp.simplify(Ett(A,B,J,Jp,d(Jp))-(d(r**2*f*d(B))/r**2-(L/r**2+fp**2/f)*B)))
# consistency: is d(J)=Jp implied by the B-equation? (needed for equivalence, not for the uniqueness argument)
Bpp=sp.solve(d(r**2*f*d(B))/r**2-(L/r**2+fp**2/f)*B,d(B,2))[0]
print('      dJ/dr-J1 on solutions :',sp.simplify((d(J)-Jp).subs(d(B,2),Bpp)))
# McCormick (15),(16) with M=1, Lambda=0
print('McC (16) = f * E_tt     :',sp.simplify(f/r**2*d(r**2*f*d(B))-(L*f/r**2+fp**2)*B-f*(d(r**2*f*d(B))/r**2-(L/r**2+fp**2/f)*B)))
A=sp.Function('A')(r); B=sp.Function('B')(r)
e1=lambda F: F.subs(L,2)
print('l=1:',sp.simplify(e1((r-1)*r**2*Err(A,B,0,0)+2*r*(r-2)*Ert(A,B,0))+2*((r-2)*d(A)+2*A)))
e0=lambda F: F.subs(L,0)
print('l=0:',sp.simplify(e0(r**2*Ett(A,B,0,0,0))+d((r-2)*B)),sp.simplify(e0(r**2*Err(A,B,0,0))-(2*(r-2)*d(A)-B)))
# l=0 regularity: 2A(2)-B(2)=2(c2-c1)
c1,c2,a0,a1,a2,x=sp.symbols('c1 c2 a0 a1 a2 x')
a=4*c1/x+a0+a1*x+a2*x**2; R=2+x; F=1-2/R; Fp=2/R**2
AA=c2-c1/x+Fp*a/2; BB=2*c1/x+2*F*sp.diff(a,x)+Fp*a
print('l=0: 2A(2)-B(2) =',sp.simplify(sp.limit(sp.expand(2*AA-BB),x,0)),'; A regular:',sp.limit(x*AA,x,0),' B regular:',sp.limit(x*BB,x,0))
