"""Algebra of the kernel argument on Schwarzschild (Lambda=0, M=1): l>=2, l=1, l=0."""
import sympy as sp
r=sp.symbols('r',positive=True); L=sp.symbols('L'); f=1-2/r; fp=sp.diff(f,r); d=lambda F,n=1: sp.diff(F,r,n)
def eqs(A,B,I,J,G,L):
    Ett=f*d(J,2)+(3*f/r+fp/2)*d(J)-(L-2)/(2*r**2)*J-f/r*d(B)-(f/r**2+fp/r+L/(2*r**2))*B+L*(f/r**2*d(I)+(f/r+fp/2)*I/r**2-f/2*d(G,2)-(3*f/(2*r)+fp/4)*d(G))
    Err=2*f/r*d(A)-L/r**2*A+(f/r+fp/2)*d(J)-(L-2)/(2*r**2)*J-(f/r**2+fp/r)*B+L*((f/r+fp/2)*I/r**2-(f/(2*r)+fp/4)*d(G))
    Ert=-d(A)+(1/r-fp/(2*f))*A+(1/(2*r)+fp/(4*f))*B-I/r**2-d(J)/2+d(G)/2
    EO=f*d(A,2)+(f/r+3*fp/2)*d(A)-L/r**2*A-(f/(2*r)+fp/4)*d(B)-(f/r**2+fp/r+(L-2)/(2*r**2))*B+f/2*d(J,2)+(f/r+fp/2)*d(J)+L*(f/r**2*d(I)+fp/r**2*I-f/2*d(G,2)-(f/r+fp/2)*d(G))
    Etf=(-A-B/2+f*d(I)+fp*I)/r**2-f/2*d(G,2)-(f/r+fp/2)*d(G)
    return Ett,Err,Ert,EO,Etf
B=sp.Function('B')(r); J=sp.Function('J')(r)
def free(e): assert e!=0 and not e.atoms(sp.core.function.AppliedUndef,sp.Derivative), 'factor depends on the unknown functions'
# l>=2, Regge-Wheeler gauge I=G=0: E_tf=0 -> A=-B/2 ; E_rt=0 -> J' = B' + f'/f B
A=-B/2; Ett,Err,Ert,EO,Etf=eqs(A,B,sp.Integer(0),J,sp.Integer(0),L); Jp=sp.solve(Ert,d(J))[0]
print('l>=2: J\' = B\' + (f\'/f) B :',sp.simplify(Jp-d(B)-fp/f*B)==0)
Jsol=sp.solve(Err.subs(d(J),Jp),J)[0]
print('l>=2: J formula :',sp.simplify(Jsol-(r**2*fp*d(B)+(L-2*f+r**2*fp**2/f)*B)/(L-2))==0)
ode=Ett.subs(d(J,2),d(Jp)).subs(d(J),Jp).subs(J,Jsol)
target=f/r**2*d(r**2*f*d(B))-(L*f/r**2+fp**2)*B
q=sp.simplify(ode/target); print('l>=2: E_tt = q*[ (f/r^2)(r^2 f B\')\' - (L f/r^2 + f\'^2) B ], q =',q); free(q)
# l=1: gauge I=J=0 (G absent): B from E_rt, then first-order equation
A=sp.Function('A')(r); Ett,Err,Ert,EO,Etf=eqs(A,B,sp.Integer(0),sp.Integer(0),sp.Integer(0),2); Bs=sp.solve(Ert,B)[0]
e=sp.simplify(Err.subs(B,Bs)); k=sp.simplify(e/((r-2)*d(A)+2*A)); print('l=1: E_rr = k*[(r-2)A\' + 2A], k =',k); free(k)
C=sp.symbols('C'); a=C*r**2/(r-2)**2*4; b=r*f*a
print('l=1: residual gauge b=r f a, a=2b/r-b\' for a = 4C r^2/(r-2)^2/..:',sp.simplify(a-(2*b/r-d(b))), '; A=f\'a/2 =',sp.simplify(fp*a/2)); assert sp.simplify(a-(2*b/r-d(b)))==0 and sp.simplify(fp*a/2-4*C/(r-2)**2)==0
# l=0: J=0 gauge: two-parameter family
c1,c2=sp.symbols('c1 c2'); A0=c2-c1/(r*f); B0=2*c1/(r*f); s=[sp.simplify(x) for x in eqs(A0,B0,sp.Integer(0),sp.Integer(0),sp.Integer(0),0)]
print('l=0: family solves E_tt,E_rr,E_O :',s[0]==0 and s[1]==0 and s[3]==0)
Ett,Err,_,_,_=eqs(A,B,sp.Integer(0),sp.Integer(0),sp.Integer(0),0)
print('l=0: E_tt ~ (r f B)\' :',sp.simplify(Ett+d(r*f*B)/r**2)==0,'; E_rr = (2f/r)A\' - B/r^2 :',sp.simplify(Err-(2*f/r*d(A)-B/r**2))==0)
# horizon conditions for l=0 with a = p/(r-2)+a0+a1 (r-2)
p,a0,a1,x=sp.symbols('p a0 a1 x'); R=2+x; aa=p/x+a0+a1*x; ff=1-2/R; ffp=2/R**2
AA=sp.series(c2-c1/(R*ff)+ffp*aa/2,x,0,1).removeO(); BB=sp.series(2*c1/(R*ff)+2*ff*sp.diff(aa,x)+ffp*aa,x,0,1).removeO()
sol=sp.solve([sp.expand(AA).coeff(x,-1)],[p])[p]; print('l=0: pole of A cancels iff p =',sol,'; pole of B then:',sp.simplify(sp.expand(BB).coeff(x,-1).subs(p,sol))); assert sol==4*c1 and sp.simplify(sp.expand(BB).coeff(x,-1).subs(p,sol))==0
hor=sp.simplify((2*sp.expand(AA).coeff(x,0)-sp.expand(BB).coeff(x,0)).subs(p,sol)); print('l=0: 2A-B at horizon =',hor); assert sp.simplify(hor-2*(c2-c1))==0
# harmonic function and translation tensor
ct=sp.symbols('ct'); F=r-1; print('phi=(r-1)cos harmonic:',sp.simplify(d(r**2*f*d(F))-2*F)==0)
rho=sp.symbols('rho',positive=True); print('isotropic: phi = (rho+1/(4 rho)) cos :',sp.simplify((rho*(1+1/(2*rho))**2-1)-(rho+1/(4*rho)))==0)
