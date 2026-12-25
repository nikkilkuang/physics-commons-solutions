"""Added during preparation of this submission (not part of the autonomous run).

Compares the diagonal eigenvalue c(n,k;a) of proof.md, eq. (6) (= (3.2) of its Appendix),
with the eigenvalue P(alpha,L;A^2) stated in eq. (5.1) of the proof.md of the earlier
Physics Commons submission #6431 for PC-3465 (posted after this run ended), with
alpha=n, L=k(k+1), A^2=a. Prints 0 if 6*c - 6*P vanishes identically.
Second part (added in round 1 of the audit): for a!=b, the degree and leading coefficient
of L_N eta^j (proof.md (1)) against #6431 eq. (4.3), with d=(a-b)/2 and its k = N,
for N=2..5, j=0..5 (and L_2 1 = 0).
"""
import sympy as sp

n, L, a = sp.symbols('n L a')
Y = n**2 - a*L
c = sp.Rational(1, 2)*(Y**2 + 2*a*Y - (1 + 2*a)*n**2)**2 - sp.Rational(2, 3)*(1 + 2*a)*n**2*(Y - 1)**2
# 6P(alpha, L; A^2) as printed in #6431, eq. (5.1), with alpha -> n, A^2 -> a
P6 = (3*a**4*L**2*(L - 2)**2 - 4*a**3*L**2*(3*L - 4)*n**2
      + 2*a**2*L*((9*L + 2)*n**4 - (5*L + 2)*n**2)
      - 4*a*((3*L + 2)*n**6 - (5*L + 4)*n**4 + 2*(L + 1)*n**2)
      + n**2*(n**2 - 1)**2*(3*n**2 - 4))
d = sp.expand(6*c - P6)
print('6*c(n,k;a) - 6*P(n,k(k+1);a) =', d)
print('IDENTICAL' if d == 0 else 'DIFFERENT')

# --- #6431 eq. (4.3): leading eta-terms of the linearised operator for a != b ---
A_, B_, e = sp.symbols('a b eta')
G = (1 - e**2)*((1 + e)*A_ + (1 - e)*B_)/2
T = sp.expand(1 - sp.diff(G, e, 2))
GG2 = sp.expand(G*sp.diff(G, e, 2))
D = lambda f: sp.diff(f, e)
def L_N(N, q):                       # proof.md (1)
    m = N - 1
    Y = lambda f: m**2*f + D(G*D(f))
    X = lambda f: Y(Y(f)) - D(GG2*D(f)) - m**2*f
    Z = lambda f: Y(f) - f
    return sp.expand(sp.Rational(1, 2)*X(X(q)) - sp.Rational(2, 3)*m**2*Z(T*Z(q)))
dd = (A_ - B_)/2
bad = 0
for N in range(2, 6):
    for j in range(0, 6):
        r = L_N(N, e**j)
        if N == 2 and j == 0:
            ok = r == 0
            print('N=2, j=0: L_2 1 = 0:', ok)
        else:
            if j >= 2: deg, lc = j + 4, dd**4/2*sp.prod([j + i for i in range(-1, 7)])
            elif j == 1: deg, lc = 4, -360*dd**3*(N - 1)**2
            else: deg, lc = 2, 12*dd**2*N*(N - 2)*(N - 1)**2
            p = sp.Poly(r, e)
            ok = p.degree() == deg and sp.expand(p.LC() - lc) == 0
            print('N=%d, j=%d: degree %d (4.3: %d), leading coefficient as in (4.3): %s' % (N, j, p.degree(), deg, sp.expand(p.LC() - lc) == 0))
        bad += not ok
print('(4.3) AGREES' if bad == 0 else '(4.3) DIFFERS in %d cases' % bad)
