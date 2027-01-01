"""Floating-point solver for the Fourier equations (4.2) of solution.md.  NOT rigorous: it only proposes centres.

x = (tau, s, z_k for 2 <= |k| <= n) is stored as the complex vector [tau, s, z_{-n}, ..., z_{-2}, z_2, ..., z_n];  z_{+-1} = 1, z_0 = 0.
H_k = (i k tau + e^{-ik omega}) z_k + sum_{j+l=k} c_jl(s) e^{-ij omega} z_j z_l,   c_jl = 1 if j and l are odd, s otherwise."""
import numpy as np

def full(x):
    """tau, s and the array z[k+n], -n <= k <= n"""
    n = len(x)//2; z = np.zeros(2*n+1, complex); z[:n-1] = x[2:n+1]; z[n+2:] = x[n+1:]; z[n-1] = z[n+1] = 1
    return x[0], x[1], z

def H_and_D(x, omega):
    """H_k and the matrix D_x H for 0 < |k| <= n (rows k = -n..-1, 1..n; columns as in x)"""
    tau, s, z = full(x); n = len(x)//2; ks = np.arange(-n, n+1); e = np.exp(-1j*ks*omega)
    odd, even = np.where(ks % 2 != 0, z, 0), np.where(ks % 2 == 0, z, 0)
    conv = lambda a, b: np.convolve(e*a, b)[n:3*n+1]
    oo, rest = conv(odd, odd), conv(odd, even)+conv(even, odd)+conv(even, even)
    H = (1j*ks*tau+e)*z+oo+s*rest
    k, j = ks[:, None], ks[None, :]; l = k-j; inside = abs(l) <= n; li = np.clip(l, -n, n)+n
    c = np.where((j % 2 != 0) & (l % 2 != 0), 1, s)
    D = np.where(inside, c*(e[None, :]+e[li])*z[li], 0); D[ks+n, ks+n] += 1j*ks*tau+e
    rows = ks != 0; cols = abs(ks) >= 2
    M = np.column_stack([1j*ks*z, rest, D[:, cols]])[rows]
    return H[rows], M

def dH_domega(x, omega):
    tau, s, z = full(x); n = len(x)//2; ks = np.arange(-n, n+1); e = -1j*ks*np.exp(-1j*ks*omega)
    odd, even = np.where(ks % 2 != 0, z, 0), np.where(ks % 2 == 0, z, 0)
    conv = lambda a, b: np.convolve(e*a, b)[n:3*n+1]
    return (e*z+conv(odd, odd)+s*(conv(odd, even)+conv(even, odd)+conv(even, even)))[ks != 0]

def symmetrise(x):
    y = x.copy(); y[:2] = x[:2].real; y[2:] = (x[2:]+x[2:][::-1].conj())/2; return y

def newton(x, omega, tol=1e-15, steps=25):
    for _ in range(steps):
        H, M = H_and_D(x, omega); dx = np.linalg.solve(M, H); x = symmetrise(x-dx)
        if abs(dx).sum() < tol*abs(x).sum(): break
    return x

def resize(x, n):
    m = len(x)//2; tau, s, z = full(x); w = np.zeros(2*n+1, complex); q = min(m, n); w[n-q:n+q+1] = z[m-q:m+q+1]
    ks = np.arange(-n, n+1); return np.concatenate([[tau, s], w[abs(ks) >= 2]])

def slope(x, omega):
    H, M = H_and_D(x, omega); return symmetrise(-np.linalg.solve(M, dH_domega(x, omega)))

def modes(omega):                                     # generous cutoff
    d = np.pi/2-omega; return int(20+60*max(0, d)+110*max(0, d-0.35)**1.5+200*max(0, 0.95-omega))

def branch(targets):
    """solutions at the decreasing frequencies `targets` < pi/2, continued from the Hopf point"""
    d = 1e-3; omega = np.pi/2-d; n = modes(omega); x = np.zeros(2*n, complex); x[0], x[1] = 1-3*d, 5*d
    x[n+1], x[n] = (2-1j)/5, (2+1j)/5; x = newton(x, omega); out = []
    for t in targets:
        while omega != t:
            step = max(-0.01, t-omega) if t < omega else t-omega
            new = t if abs(t-omega) <= 0.01 else omega+step
            x = newton(resize(x+(new-omega)*slope(x, omega), modes(new)), new); omega = new
        out.append(x)
    return out

if __name__ == '__main__':                            # small table: alpha, L, L'(alpha), P, P'(alpha)
    for om, x in zip([1.57, 1.5, 1.4, 1.2, 1.0, 0.9, 0.885], branch([1.57, 1.5, 1.4, 1.2, 1.0, 0.9, 0.885])):
        v = slope(x, om); tau, dtau = x[0].real, v[0].real; al = om/tau; dal = (tau-om*dtau)/tau**2; L = 2*np.pi/om
        print('%.4f  n=%3d  alpha %.10f  L %.8f  dL/dalpha %.8f  P %.8f  dP/dalpha %.8f  s %.5f' % (om, len(x)//2, al, L, -L/om/dal, al*L, -2*np.pi*dtau/tau**2/dal, x[1].real))
