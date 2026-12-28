# Random test of M >= 0 (null_shells.md line 111) for both signs of P_z, any z, any V.
import numpy as np
a, b = 5/7, 8/15
def phis(z, Pz):
    p = abs(Pz); return (4/3 + b*p)/(1+p), Pz*(b*Pz*z - a)/(1+p)**2, -b*Pz*p/(1+p)
def dphis(z, Pz, h=1e-6):
    return [(x - y)/(2*h) for x, y in zip(phis(z, Pz+h), phis(z, Pz-h))]
rng = np.random.default_rng(7); worst = np.inf
for _ in range(200000):
    z = rng.normal()*rng.choice([0.3, 2, 10]); Pz = rng.uniform(-1, 1); V = rng.normal(size=2)*rng.choice([0.1, 1, 5])
    g = np.sqrt(1 - Pz**2); c = np.array([g, 0.]); sc = np.array([0., g]); rot = lambda v: np.array([-v[1], v[0]])
    w = -z*c + sc; sV = rot(V)
    f1, f2, ps = phis(z, Pz); f1p, f2p, psp = dphis(z, Pz)
    const = 0.5*(1 + z**2 + V @ V) - Pz*(z*f1 - f2)
    A1, B1 = sV, f1*sc - f2*c + psp*w; A2, B2 = w, f1p*c + f2p*sc
    M = const*np.eye(2) - 0.5*(np.outer(A1, B1) + np.outer(B1, A1)) - 0.5*(np.outer(A2, B2) + np.outer(B2, A2))
    worst = min(worst, np.linalg.eigvalsh(M)[0])
print('smallest eigenvalue of M over 200000 random (z, P_z in [-1,1], V):', worst)
