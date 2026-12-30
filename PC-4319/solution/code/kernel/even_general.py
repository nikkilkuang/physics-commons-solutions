"""Even-parity modes for symbolic l: verifies the mode equations (E1)-(E5) used in solution.md for Y = Y(theta), L=l(l+1)."""
from modes_lib import *
L=sp.symbols('L'); A,B,I,J,G=[sp.Function(n)(r) for n in 'ABIJG']; Y=sp.Function('Y')(th)
red=lambda e: sp.simplify(sp.expand(reduceY(e)))
def reduceY(e):
    Y2=-sp.cos(th)/sp.sin(th)*sp.diff(Y,th)-L*Y; Y3=sp.diff(Y2,th).subs(sp.diff(Y,th,2),Y2); Y4=sp.diff(Y3,th).subs(sp.diff(Y,th,2),Y2)
    return e.subs(sp.diff(Y,th,4),Y4).subs(sp.diff(Y,th,3),Y3).subs(sp.diff(Y,th,2),Y2)
dY=sp.diff(Y,th); Htt=sp.diff(Y,th,2); Hpp=sp.sin(th)*sp.cos(th)*dY
h=sp.zeros(4,4); h[0,0]=2*A*Y*f; h[1,1]=B*Y/f; h[1,2]=h[2,1]=I*dY; h[2,2]=r**2*(J*Y+G*Htt); h[3,3]=r**2*(J*Y*sp.sin(th)**2+G*Hpp)
E=dEin_plus(h)
d=lambda F,n=1: sp.diff(F,r,n); fp=sp.diff(f,r)
Ett=f*d(J,2)+(3*f/r+fp/2)*d(J)-(L-2)/(2*r**2)*J-f/r*d(B)-(f/r**2+fp/r+L/(2*r**2))*B+L*(f/r**2*d(I)+(f/r+fp/2)*I/r**2-f/2*d(G,2)-(3*f/(2*r)+fp/4)*d(G))
Err=2*f/r*d(A)-L/r**2*A+(f/r+fp/2)*d(J)-(L-2)/(2*r**2)*J-(f/r**2+fp/r)*B+L*((f/r+fp/2)*I/r**2-(f/(2*r)+fp/4)*d(G))
Ert=-d(A)+(1/r-fp/(2*f))*A+(1/(2*r)+fp/(4*f))*B-I/r**2-d(J)/2+d(G)/2
EO=f*d(A,2)+(f/r+3*fp/2)*d(A)-L/r**2*A-(f/(2*r)+fp/4)*d(B)-(f/r**2+fp/r+(L-2)/(2*r**2))*B+f/2*d(J,2)+(f/r+fp/2)*d(J)+L*(f/r**2*d(I)+fp/r**2*I-f/2*d(G,2)-(f/r+fp/2)*d(G))
Etf=(-A-B/2+f*d(I)+fp*I)/r**2-f/2*d(G,2)-(f/r+fp/2)*d(G)
T=sp.zeros(4,4); T[0,0]=Ett*f*Y; T[1,1]=Err*Y/f; T[1,2]=T[2,1]=Ert*dY; T[2,2]=r**2*(EO*Y+Etf*Htt); T[3,3]=r**2*(EO*Y*sp.sin(th)**2+Etf*Hpp)
ok=True
for i in R4:
    for j in range(i,4):
        z=red(E[i,j]-T[i,j]); ok&=(z==0)
        if z!=0: print('MISMATCH',i,j,z)
print('even-parity mode equations for symbolic l, M, Lambda:', 'OK' if ok else 'FAILED')
# gauge transformation by xi = a Y dr + b dY
a,b=sp.Function('a')(r),sp.Function('b')(r); K=lie([0,a*Y,b*dY,0])
P=sp.zeros(4,4); dA=fp*a/2; dB=2*f*d(a)+fp*a; dI=a+d(b)-2*b/r; dJ=2*f/r*a; dG=2*b/r**2
P[0,0]=2*dA*Y*f; P[1,1]=dB*Y/f; P[1,2]=P[2,1]=dI*dY; P[2,2]=r**2*(dJ*Y+dG*Htt); P[3,3]=r**2*(dJ*Y*sp.sin(th)**2+dG*Hpp)
print('gauge action (A,B,I,J,G):','OK' if all(red(K[i,j]-P[i,j])==0 for i in R4 for j in R4) else 'FAILED')
