"""Float version of IM Appendix B for root finding; independent of run code."""
import numpy as np
from scipy.optimize import fsolve

def phys_f(x, sign=(1,1)):
    a = np.concatenate([[0.0], np.cumsum(x)])
    A = lambda i,j: a[i-1]-a[j-1]
    bL = sign[0]*np.sqrt(2*A(3,1)*A(6,1)*A(7,1)/(A(2,1)*A(5,1)))
    bR = sign[1]*np.sqrt(2*A(4,3)*A(6,4)*A(7,4)/(A(4,2)*A(5,4)))
    den = A(4,3)*A(5,1)*bL + A(3,1)*A(5,4)*bR
    OmL = -A(4,1)/(A(5,1)*bL - A(5,4)*bR)
    OmR = -(A(3,1)/bL + A(4,3)/bR)/A(4,1)
    perL2 = A(2,1)*A(4,2)*A(5,3)*A(6,2)*A(7,3)/(2*A(3,1)*A(4,3))*(den/(A(4,1)*A(5,2)*A(6,3)*A(7,2)))**2
    perR2 = A(7,1)*A(7,3)*A(7,4)*A(7,6)/(A(7,2)**2*A(7,5)**2)
    return OmL, OmR, perL2, perR2

def solve_bg(s, f, sign=(1,1), tries=400, seed=0):
    rng = np.random.default_rng(seed)
    l, k = f*s, (1-f)*s
    sols = []
    def eqs(z):
        p, qq, d = np.exp(z[0]), 1/(1+np.exp(-z[1])), np.exp(z[2])
        with np.errstate(all='ignore'):
            OmL, OmR, pl, pr = phys_f([p, l, 1-qq, qq, k, d], sign)
        return [np.log(pl), np.log(pr), (OmL-OmR)/(abs(OmL)+abs(OmR))]
    for t in range(tries):
        z0 = rng.normal(size=3)*2
        z, info, ier, msg = fsolve(eqs, z0, full_output=True)
        if ier == 1 and np.max(np.abs(eqs(z))) < 1e-11:
            sol = (np.exp(z[0]), 1/(1+np.exp(-z[1])), np.exp(z[2]))
            if not any(np.allclose(sol, s2, rtol=1e-7) for s2 in sols):
                sols.append(sol)
    return sols

if __name__ == '__main__':
    import sys
    for sign in [(1,1),(1,-1)]:
        print(sign, solve_bg(2.0, 0.5, sign))
