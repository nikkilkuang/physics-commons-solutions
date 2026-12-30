"""Part B: Sigma*(3.27) = radial operator (R2) minus angular pencil A(omega); alpha^[s] = x^(-s-1/2) u."""
from alg_common import *
for s in (1,-1):
    h=sp.Rational(1,2)
    AS=dth(dth(F)*Sn)/Sn*(-1)+F*((m+s*C)**2/Sn**2-w**2*C**2+2*s*w*C-s+(s+h)**2+w**2-2*m*w)
    x=r-1; K=(r**2+1)*w-m; kr=K/x; krp=x*sp.diff(kr,r)
    DR=dr(F)*x; D2=dr(DR)*x
    rad=D2+DR*(2*s+1)+F*((s+h)**2+kr**2+2*I*s*krp)
    chk('B1 s=%+d: Sigma*(3.27) = [D^2+(2s+1)D+(s+1/2)^2+k_r^2+2is k_r\'] - A(omega)'%s,teuk(s,F)-(rad-AS))
    # conjugation by x^(-s-1/2): D -> D - (s+1/2)
    chk('B2 s=%+d: conjugation x^(-s-1/2) gives d_y^2 + V'%s,D2+DR*(2*s+1)+F*(s+h)**2-(dr((dr(F)*x+F*(s+h)))*x+(dr(F)*x+F*(s+h))*(s+h)))
    # A(omega) = A_0 + omega^2 sin^2 + 2 s omega cos - 2 m omega,  A_0 round with shift (s+1/2)^2
    A0=dth(dth(F)*Sn)/Sn*(-1)+F*((m+s*C)**2/Sn**2-s+(s+h)**2)
    chk('B3 s=%+d: A(omega) - A_0 = omega^2 sin^2 + 2 s omega cos - 2 m omega'%s,AS-A0-F*(w**2*Sn**2+2*s*w*C-2*m*w))
print('PART B','ALL PASS' if OK[0] else 'FAILED')
