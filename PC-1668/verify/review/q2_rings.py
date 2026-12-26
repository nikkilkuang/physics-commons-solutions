"""Independent check of the ring costs N/X + s*beta on Kerr M=1, a=3/5 (solution.md table)
and rigorous interval enclosures on the tubes |r-r_i|<=1e-4, |z|<=1e-2 (outward-rounded mpmath.iv)."""
import sympy as sp
from mpmath import iv, mpf

a = sp.Rational(3, 5)
rq, zq = sp.symbols('r z', positive=True)
Delta = rq**2 - 2*rq + a**2
Sigma = rq**2 + a**2*zq**2
DK = (rq**2 + a**2)**2 - a**2*Delta*(1 - zq**2)
NX = Sigma*sp.sqrt(Delta)/(DK*sp.sqrt(1 - zq**2))
beta = -2*a*rq/DK

# sanity: N^2 = Sigma*Delta/DK, X^2 = DK(1-z^2)/Sigma, beta = g_tphi/g_phiphi
th = sp.symbols('theta')
gtt = -(1 - 2*rq/Sigma)
gtph = -2*a*rq*(1 - zq**2)/Sigma
gphph = DK*(1 - zq**2)/Sigma
print('beta - g_tphi/g_phiphi =', sp.simplify(beta - gtph/gphph))
print('N^2 - (g_tphi^2/g_phiphi - g_tt) =', sp.simplify(Sigma*Delta/DK - (gtph**2/gphph - gtt)))

rings = [(sp.Rational(496, 275), 1, sp.Rational(-2475, 16861)),
         (sp.Rational(485, 24), -1, sp.Rational(2280, 48413)),
         (sp.Rational(567, 26), 1, sp.Rational(650, 14919))]
for r0, s, claimed in rings:
    val = sp.nsimplify(sp.simplify((NX + s*beta).subs({rq: r0, zq: 0})))
    print(f'r={r0}, s={s:+d}: exact={val}, claimed={claimed}, equal={sp.simplify(val - claimed) == 0}, Delta={Delta.subs(rq, r0)}')

print('r_+ =', sp.solve(Delta, rq))
print('e1+e2 (ring values) =', rings[0][2] + rings[1][2], float(rings[0][2] + rings[1][2]))
print('e2+e3 (ring values) =', rings[1][2] + rings[2][2])

# Rigorous enclosure on the tubes via interval arithmetic, subdividing the box
iv.dps = 30
A = iv.mpf(3)/5
def cost(R, Z, s):
    D = R**2 - 2*R + A**2
    Sg = R**2 + A**2*Z**2
    Dk = (R**2 + A**2)**2 - A**2*D*(1 - Z**2)
    return (Sg*iv.sqrt(D)/iv.sqrt(1 - Z**2) - 2*A*s*R)/Dk

def enclose(r0, s, hr=mpf('1e-4'), hz=mpf('1e-2'), nr=40, nz=40):
    lo, hi = None, None
    r0 = mpf(r0.p)/mpf(r0.q)
    for i in range(nr):
        Rlo = r0 - hr + 2*hr*i/nr
        Rhi = r0 - hr + 2*hr*(i+1)/nr
        for j in range(nz):
            Zlo = -hz + 2*hz*j/nz
            Zhi = -hz + 2*hz*(j+1)/nz
            c = cost(iv.mpf([Rlo, Rhi]), iv.mpf([Zlo, Zhi]), s)
            lo = c.a if lo is None or c.a < lo else lo
            hi = c.b if hi is None or c.b > hi else hi
    return lo, hi

for r0, s, _ in rings:
    lo, hi = enclose(r0, s)
    print(f'tube r={r0} s={s:+d}: cost in [{float(lo):.9f}, {float(hi):.9f}]')
lo1, hi1 = enclose(rings[0][0], 1)
lo2, hi2 = enclose(rings[1][0], -1)
lo3, hi3 = enclose(rings[2][0], 1)
print('claimed: tube1 < -1/8:', hi1 < mpf(-1)/8, '; tube2 in (1/32,1/16):', lo2 > mpf(1)/32 and hi2 < mpf(1)/16,
      '; tube3 in (1/32,1/16):', lo3 > mpf(1)/32 and hi3 < mpf(1)/16)
print('rigorous sup(e1)+sup(e2) =', float(hi1 + hi2), '< 0:', hi1 + hi2 < 0)
print('rigorous inf(e2)+inf(e3) =', float(lo2 + lo3), '> 0:', lo2 + lo3 > 0)

# Light-surface radius claim: B > 9(sqrt(41)-1)/10 ; check equatorial outer light surface of horizon generator
OmH = a/(sp.Rational(9, 5)**2 + a**2)
# horizon generator T + Om_H eta null where N/X = |beta + Om_H| ... equatorial: N/X = Om_H - (-beta)?  solve N/X + beta = -Om_H?
eq = sp.simplify((NX - (OmH + beta)).subs(zq, 0))
sol = sp.nsolve(eq, rq, 4)
print('Omega_H =', OmH, '; equatorial outer light surface of horizon generator r =', sol, '; 9(sqrt41-1)/10 =', sp.N(9*(sp.sqrt(41)-1)/10))
