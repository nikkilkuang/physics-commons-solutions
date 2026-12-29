import sympy as sp, math
from mpmath import mp, quad, sin, cos, pi, log, mpf
# Lemma B.4 L1 norm of the conjugate kernel
for t in [0.5,0.3,0.9]:
    v=quad(lambda p: t*abs(sin(p))/(1-2*t*cos(p)+t*t),[-pi,0,pi])/pi
    print("kernel t=",t, v, 2/pi*log((1+t)/(1-t)))
print("2+2log3 =",2+2*math.log(3)," sqrt(1+2pi) =",math.sqrt(1+2*math.pi)," 2+sqrt(log(4/3)) =",2+math.sqrt(math.log(4/3)))
print("1.4+sqrt(log(1.96/0.96)) =",1.4+math.sqrt(math.log(1.96/0.96)), " 4*.16/.84 =",4*.16/.84, 16/21)
# conjugate kernel sign: u'=Re(gamma Z^-n) -> v = Im(gamma Z^-n)
import cmath
def conj(n,g,t,phi,N=4000):
    s=0
    for j in range(N):
        pp=-math.pi+2*math.pi*(j+.5)/N
        u=(g*cmath.exp(-1j*n*pp)).real
        s+=u*t*math.sin(phi-pp)/(1-2*t*math.cos(phi-pp)+t*t)
    return -s*2*math.pi/N/math.pi
for n,g in [(1,1.3),(2,0.7j),(3,-0.4)]:
    t=.5; phi=.7
    print("conj",n, conj(n,g,t,phi), (g*t**n*cmath.exp(-1j*n*phi)).imag)
# Phi, Psi radial derivatives
r,R,th,m,ma=sp.symbols('r R theta m ma',positive=True)
t=R/r
Phi=r*sp.sin(th)*(1-R**2/r**2)+2*m/sp.pi*(sp.pi/2-sp.atan((1-t**2)/(2*t*sp.sin(th))))
print("dPhi/dr at R:",sp.simplify(sp.diff(Phi,r).subs(r,R)))
Psi=ma+r*sp.cos(th)*(1-R**2/r**2)-m*(r-R)/(r+R)
print("dPsi/dr at R:",sp.simplify(sp.diff(Psi,r).subs(r,R)))
# B.6' barrier numbers
print("(8/3)*5 =",8/3*5," <= 20")
