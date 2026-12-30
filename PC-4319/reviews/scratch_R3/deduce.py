# deductions of Prop 4.6 from the mode equations (own derivation), M=1, Lambda=0
import sympy as sp
r=sp.symbols('r',positive=True); L=sp.Symbol('L')
f=1-2/r; fp=sp.diff(f,r)
A,B,J,I,G,P,Q,a,b,p=[sp.Function(n)(r) for n in 'A B J I G P Q a b p'.split()]
D=lambda e,n=1: sp.diff(e,r,n)
def Ett(A,B,I,J,G): return f*D(J,2)+(3*f/r+fp/2)*D(J)-(L-2)/(2*r**2)*J-f/r*D(B)-(f/r**2+fp/r+L/(2*r**2))*B+L*(f/r**2*D(I)+(f/r+fp/2)*I/r**2-f/2*D(G,2)-(3*f/(2*r)+fp/4)*D(G))
def Err(A,B,I,J,G): return 2*f/r*D(A)-L/r**2*A+(f/r+fp/2)*D(J)-(L-2)/(2*r**2)*J-(f/r**2+fp/r)*B+L*((f/r+fp/2)*I/r**2-(f/(2*r)+fp/4)*D(G))
def Erth(A,B,I,J,G): return -D(A)+(1/r-fp/(2*f))*A+(1/(2*r)+fp/(4*f))*B-I/r**2-D(J)/2+D(G)/2
def EO(A,B,I,J,G): return f*D(A,2)+(f/r+3*fp/2)*D(A)-L/r**2*A-(f/(2*r)+fp/4)*D(B)-(f/r**2+fp/r+(L-2)/(2*r**2))*B+f/2*D(J,2)+(f/r+fp/2)*D(J)+L*(f/r**2*D(I)+fp/r**2*I-f/2*D(G,2)-(f/r+fp/2)*D(G))
def Etf(A,B,I,J,G): return (-A-B/2+f*D(I)+fp*I)/r**2-f/2*D(G,2)-(f/r+fp/2)*D(G)
z=sp.Integer(0)
# l>=2 even, I=G=0, A=-B/2
Jp=sp.solve(sp.Eq(Erth(-B/2,B,z,J,z),0),D(J))[0]
print("J' - (B'+f'/f B) =",sp.simplify(Jp-(D(B)+fp/f*B)))
e=Err(-B/2,B,z,J,z).subs(D(J),Jp)
Jsol=sp.solve(sp.Eq(e,0),J)[0]
print('(L-2)J - [...] =',sp.simplify((L-2)*Jsol-(r**2*fp*D(B)+(L-2*f+r**2*fp**2/f)*B)))
# Ett with J', J'' from Jp and J from Jsol
e=Ett(-B/2,B,z,J,z)
e=e.subs(D(J,2),D(Jp)).subs(D(J),Jp).subs(J,Jsol)
e=sp.simplify(e)
target=f/r**2*D(r**2*f*D(B))-(L*f/r**2+fp**2)*B
rat=sp.simplify(e/target)
print('Ett / printed ODE =',rat)
# consistency condition d/dr Jsol = Jp gives the same ODE?
con=sp.simplify(D(Jsol)-Jp)
print('consistency/ printed ODE =',sp.simplify(con/target))
# l=1 even
e1=Erth(A,B,z,z,z).subs(L,2); e2=Err(A,B,z,z,z).subs(L,2)
Bs=sp.solve(e1,B)[0]
print('l=1: Err prop. to (r-2)A\'+2A :',sp.simplify(e2.subs(B,Bs)/((r-2)*D(A)+2*A)))
# remaining equations for l=1 for A=C/(r-2)^2 : Ett , EO-Etf
Asol=(r-2)**-2
Bss=sp.simplify(Bs.subs(A,Asol).doit())
print('B =',Bss,' Ett:',sp.simplify(Ett(Asol,Bss,z,z,z).subs(L,2)),' EO-Etf:',sp.simplify((EO(Asol,Bss,z,z,z)-Etf(Asol,Bss,z,z,z)).subs(L,2)))
b0=r**2/(r-2); a0=r**2/(r-2)**2
print('b0,a0: I=',sp.simplify(a0+D(b0)-2*b0/r),' J=',sp.simplify(2*f/r*a0-2*b0/r**2),' A=',sp.factor(fp*a0/2),' B-Bss=',sp.simplify(2*f*D(a0)+fp*a0-Bss))
print('homog. for b0:',sp.simplify(r*f*D(b0)-(2*f-1)*b0),' (b/b0)\' factor:',sp.simplify((r**2/2)/(r*f*b0)))
# l=0
e=Ett(A,B,z,z,z).subs(L,0); print('l=0 Ett:',sp.simplify(e+f/(r*(r-2))*D((r-2)*B)))
e=Err(A,B,z,z,z).subs(L,0); print('l=0 Err:',sp.simplify(e-(2*f/r*D(A)-B/r**2)))
c1,c2=sp.symbols('c1 c2')
Ag=c2-c1/(r-2); Bg=2*c1/(r-2)
print('l=0 check:',sp.simplify(Ett(Ag,Bg,z,z,z).subs(L,0)),sp.simplify(Err(Ag,Bg,z,z,z).subs(L,0)),sp.simplify(EO(Ag,Bg,z,z,z).subs(L,0)))
al=sp.symbols('al0:4')
x=sp.symbols('x')
am1=4*c1
aa=am1/(r-2)+sum(al[i]*(r-2)**i for i in range(4))
AA=sp.series((c2-c1/(r-2)+fp*aa/2).subs(r,2+x),x,0,2).removeO()
BB=sp.series((2*c1/(r-2)+2*f*D(aa)+fp*aa).subs(r,2+x),x,0,2).removeO()
print('A sing coeff',sp.simplify(AA.coeff(x,-1)),' B sing',sp.simplify(BB.coeff(x,-1)),' 2A(2)-B(2)=',sp.simplify(2*AA.coeff(x,0)-BB.coeff(x,0)))
# l=1 odd / l>=2 odd done by hand
