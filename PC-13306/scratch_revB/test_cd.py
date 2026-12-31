"""Validation of cd_periodic: Jacobian at the flat strip against -ik A(k) (up to common Galilean shift)."""
import numpy as np
from cd_periodic import CD
from sec5_linear_fun import Amat
for al in (0.1,1/6):
    for th in ((1,1),(1,2),(1,-1)):
        for g,N in ((0.5,256),(0.1,512)):
            S = CD(N, al, th); k = 3; e = 1e-5; J = np.zeros((2,2),complex)
            for j in range(2):
                F = lambda sg: S.rhs(np.array([np.zeros(N),g*np.ones(N)])+sg*e*np.array([[1.],[0.]] if j==0 else [[0.],[1.]])*np.cos(k*S.x))
                d = (F(1)-F(-1))/(2*e); J[:,j] = 2*(d*np.exp(-1j*k*S.x)).mean(1)
            P = -1j*k*g*Amat(k*g, al, *th)*g**(-2*al); D = J-P; sh = (D[0,0]+D[1,1])/2
            print(f"al={al:.3f} th={th} gap={g} N={N}: max dev {abs(D-sh*np.eye(2)).max():.2e}, shift re {sh.real:.1e}")
