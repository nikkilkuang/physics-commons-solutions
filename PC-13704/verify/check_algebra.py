"""Computer-algebra checks of the reduced (lapse) action for S^1 x S^2 boundaries.
Every line prints an expression that must be 0 (or True)."""
import sympy as sp

N, G, R1, R2, lam, om, dt, r, b0, x = sp.symbols('N G R1 R2 lambda omega Delta r b0 x')
pi, I = sp.pi, sp.I
c1 = R1**2*R2/dt**2                      # Dirichlet datum: sqrt(c1/R2)*Delta = R1

# --- (1) off-shell path b(r), c(r) at fixed lapse and the Neumann (smoothness) condition ------------------
b = b0 + (R2-b0)*r                        # b'' = 0
c = sp.Function('c')
C1, = sp.symbols('C1,')
cc = -6*lam*N**2*(b0*r**2/2 + (R2-b0)*r**3/6) + C1*r   # c'' = -6 lam N^2 b, c(0)=0, lam = 1/l^2
C1s = sp.solve(sp.Eq(cc.subs(r, 1), c1), C1)[0]
cc = sp.expand(cc.subs(C1, C1s))
b0sol = sp.solve(sp.Eq(sp.diff(cc, r).subs(r, 0)*dt, 4*pi*I*N*om*b0), b0)[0]   # cdot(0) Delta/(4 pi i N b0) = omega
print('b0 agrees with DHL eq. for b0 :', sp.simplify(b0sol - dt*(c1/lam + N**2*R2)/(4*pi*I*om*N/lam - 2*dt*N**2)))

# --- (2) reduced action S_ND, computed from the bulk + boundary terms, versus DHL eq. (lapseaction) ---------
bulk = sp.integrate(sp.expand(-sp.diff(b, r)*sp.diff(cc, r)/N + N*(1+3*lam*b**2)), (r, 0, 1))
S = dt/(2*G)*bulk - dt/(4*G)*(b*sp.diff(cc, r)/N + 3*cc*sp.diff(b, r)/N).subs(r, 0)
S = sp.simplify(S.subs(b0, b0sol))
L2 = 1/lam
DHL = dt/(8*G*L2)*((3*R2**2+4*L2)*dt*N**4 - 8*pi*I*om*L2*(R2**2+L2)*N**3 - 6*L2*R2*c1*dt*N**2
      + 8*pi*I*om*L2**2*R2*c1*N - L2**2*c1**2*dt)/(N**2*(dt*N - 2*pi*I*om*L2))
print('S_ND equals DHL lapse action   :', sp.simplify(S-DHL))

# --- (3) dimensionless form: gauge Delta=R1, N = R2 n, u = lam R2^2, beta = R1/R2 -------------------------
n, u, be = sp.symbols('n u beta')
s = ((3*u+4)*u*be*n**4 - 8*pi*I*om*(u+1)*n**3 - 6*u*be*n**2 + 8*pi*I*om*n - be)/(n**2*(u*be*n - 2*pi*I*om))
print('dimensionless form             :', sp.simplify(DHL.subs(dt, R1).subs({N: R2*n}).subs({R1: be*R2, lam: u/R2**2}) - be*R2**2/(8*G)*s))

# --- (4) saddles: n = -i (1-x)/sqrt(phi), phi = f(R2) = (1-x)(1+u(1+x+x^2)), smoothness beta(1+3ux^2)=4 pi x sqrt(phi) -----
ph = sp.symbols('phi')                    # sqrt(phi) =: ph
phi = (1-x)*(1+u*(1+x+x**2))
beta_of = 4*pi*x*ph/(1+3*u*x**2)
ds = sp.together(sp.diff(s.subs(om, 1), n).subs(be, beta_of).subs(n, -I*(1-x)/ph))
num = sp.expand(sp.numer(ds))
num = sp.rem(num, sp.expand(ph**2-phi), ph)
print('SAdS horizon data solve ds/dn=0:', sp.simplify(num))
# quintic for x and count of saddles
ns = sp.numer(sp.together(sp.diff(s.subs(om, 1), n)))
print('degree of saddle equation in n :', sp.Poly(sp.expand(ns), n).degree(), '(expected 5)')

# --- (5) on-shell action: i S = (1/G)[pi r_+^2 + R1 * R2 * (E-term)],  with E-term from Brown-York energy ----------
# claimed: i*(beta R2^2/(8G)) s = (R2^2/G) [ pi x^2 + beta*(... ) ] ; find it
val = sp.together((I*be/8*s.subs(om, 1)).subs(be, beta_of).subs(n, -I*(1-x)/ph))
claim = pi*x**2 + beta_of*ph              # guess: A/4 + R1*sqrt(f(R2))/G  (E = -R2 sqrt f / G)
diff = sp.numer(sp.together(val-claim)); diff = sp.rem(sp.expand(diff), sp.expand(ph**2-phi), ph)
print('on-shell iS*G/R2^2 = pi x^2 + beta*sqrt(phi):', sp.simplify(diff))
