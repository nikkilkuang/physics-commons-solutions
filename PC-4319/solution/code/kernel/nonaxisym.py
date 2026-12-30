"""Direct check of the mode equations on NON-axisymmetric harmonics (l,m)=(1,1),(2,1),(2,2),(3,2): even and odd parity.
Usage: nonaxisym.py l m"""
import sys; from modes_lib import *
l,m=int(sys.argv[1]),int(sys.argv[2]); L=l*(l+1)
c,s=sp.cos(th),sp.sin(th); z=sp.symbols('z')
Pl=sp.diff((z**2-1)**l,z,l+m).subs(z,c)*s**m; Y=sp.expand(Pl)*sp.cos(m*ph)
lapY=sp.diff(Y,th,2)+c/s*sp.diff(Y,th)+sp.diff(Y,ph,2)/s**2; assert sp.simplify(lapY+L*Y)==0
A,B,I,J,G,P,Q=[sp.Function(n)(r) for n in 'ABIJGPQ']; d=lambda F,n=1: sp.diff(F,r,n); fp=sp.diff(f,r)
Yt,Yp=sp.diff(Y,th),sp.diff(Y,ph)
Hs={(2,2):sp.diff(Y,th,2),(2,3):sp.diff(Y,th,ph)-c/s*Yp,(3,3):sp.diff(Y,ph,2)+s*c*Yt}; Om={(2,2):1,(2,3):0,(3,3):s**2}
S={2:Yp/s,3:-s*Yt}                                            # *dY
CS={(2,2):2*sp.diff(S[2],th),(2,3):sp.diff(S[3],th)+sp.diff(S[2],ph)-2*c/s*S[3],(3,3):2*(sp.diff(S[3],ph)+s*c*S[2])}
def build(a,b,i_,j_,g_,p_,q_):
    h=sp.zeros(4,4); h[0,0]=a*Y*f; h[1,1]=b*Y/f
    for A_,yy in((2,Yt),(3,Yp)): h[1,A_]=h[A_,1]=i_*yy+p_*S[A_]
    for (x,y),v in Hs.items(): h[x,y]=h[y,x]=r**2*(j_*Y*Om[x,y]+g_*v+q_*CS[x,y])
    return h
E=dEin_plus(build(2*A,B,I,J,G,P,Q))
Ett=f*d(J,2)+(3*f/r+fp/2)*d(J)-sp.Rational(L-2,2)/r**2*J-f/r*d(B)-(f/r**2+fp/r+sp.Rational(L,2)/r**2)*B+L*(f/r**2*d(I)+(f/r+fp/2)*I/r**2-f/2*d(G,2)-(3*f/(2*r)+fp/4)*d(G))
Err=2*f/r*d(A)-L/r**2*A+(f/r+fp/2)*d(J)-sp.Rational(L-2,2)/r**2*J-(f/r**2+fp/r)*B+L*((f/r+fp/2)*I/r**2-(f/(2*r)+fp/4)*d(G))
Ert=-d(A)+(1/r-fp/(2*f))*A+(1/(2*r)+fp/(4*f))*B-I/r**2-d(J)/2+d(G)/2
EO=f*d(A,2)+(f/r+3*fp/2)*d(A)-L/r**2*A-(f/(2*r)+fp/4)*d(B)-(f/r**2+fp/r+sp.Rational(L-2,2)/r**2)*B+f/2*d(J,2)+(f/r+fp/2)*d(J)+L*(f/r**2*d(I)+fp/r**2*I-f/2*d(G,2)-(f/r+fp/2)*d(G))
Etf=(-A-B/2+f*d(I)+fp*I)/r**2-f/2*d(G,2)-(f/r+fp/2)*d(G)
Ph=P-r**2*d(Q)
T=build(Ett,Err,Ert,EO,Etf,sp.Rational(L-2,2)/r**2*Ph,(f*d(Ph)+fp*Ph)/2/r**2)
bad=[(i,j) for i in R4 for j in range(i,4) if sp.simplify(sp.expand(sp.expand_trig(E[i,j]-T[i,j])))!=0]
print(f'l={l} m={m} (cos m phi), general M, Lambda, all of A,B,I,J,G,P,Q at once:', 'OK' if not bad else ('MISMATCH',bad))
