"""Jacobian of the nonlinear contour-dynamics RHS at the flat strip (central differences) versus the matrix -ik A(k) of strip.py."""
import numpy as np
from strip import A
from strip_cd import Strip
print(" al     th      k    N  | Galilean shift       max|J-P-shift Id|   growth(J)   growth(theory)")
for al in (0.05,0.1,1/6):
    for t1,t2 in ((1,1),(1,2),(1,-1)):
        for k in (0.8,1.2):
            for N in (128,256):
                S=Strip(N,2*np.pi/k,al,t1,t2); e=1e-4; J=np.zeros((2,2),complex)
                for j in range(2):
                    def F(sg):
                        f=np.array([np.zeros(N),np.ones(N)]); f[j]+=sg*e*np.cos(k*S.x); return S.rhs(f)
                    d=(F(1)-F(-1))/(2*e); J[:,j]=2*(d*np.exp(-1j*k*S.x)).mean(1)
                P=-1j*k*A(k,al,t1,t2); dd=J-P; sh=(dd[0,0]+dd[1,1])/2
                print(f"{al:.4f} ({t1},{t2:2d}) {k:.1f} {N:4d} | {sh.real:+.1e}{sh.imag:+.4e}i   {abs(dd-sh*np.eye(2)).max():.2e}            {np.linalg.eigvals(J-sh*np.eye(2)).real.max():.7f}   {np.linalg.eigvals(P).real.max():.7f}")
