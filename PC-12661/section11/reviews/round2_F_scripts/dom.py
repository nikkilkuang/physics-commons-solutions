from worm import *
R0 = 1.03*AA
print("AA = %.4f, R0 = %.4f; discs |zeta-c|<rho must have rho < mu0 = 3 (periodic images) and < pi" % (AA, R0))
for lab, a in [("AA", AA), (".985 R0", .985*R0)]+[("n=%d: R0 exp(-7/n)" % n, R0*np.exp(-7/n)) for n in (40, 80, 160, 640, 960)]:
    c, r = circ_in_zeta(a); print(f"{lab:22s} a_in = {a:.4f}: centre {c:.3f} radius {r:.3f}  valid: {r < 3}")
