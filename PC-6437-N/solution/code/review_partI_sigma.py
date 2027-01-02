# Independent check of the integrand on Sigma in Lemma I3: jump of the connection, orientation, signs.
# Local frame (e1,e2,nu) positively oriented at a point; A_M = A_F + S, tr S = 0 (also the general case tr S != 0).
import numpy as np
rng = np.random.default_rng(3)
def sym(): a = rng.normal(size=(2, 2)); return (a + a.T) / 2
worst = np.zeros(6)
for trial in range(2000):
    AF = sym(); S = sym(); S -= np.trace(S) / 2 * np.eye(2); AM = AF + S
    Xa, Xb, gu = rng.normal(size=(3, 3)); u = rng.normal()
    dr = np.append(rng.normal(size=2), 0.0)           # tangential gradient of rho
    nu = np.array([0, 0, 1.0]); om = gu[2]; guT = np.append(gu[:2], 0)
    # tangential derivatives of the components (the same from both sides): D[c][i] = e_i(X^c)
    Da, Db = rng.normal(size=(2, 3, 2));
    def nab(D, X, A):  # nabla_{e_i} X = (nabla^Sigma_i X^T + X^n A(e_i)) + (e_i X^n - A(e_i,X^T)) nu
        out = np.zeros((3, 2))
        out[:2, :] = D[:2, :] + X[2] * A
        out[2, :] = D[2, :] - A @ X[:2]
        return out
    Z = np.cross(Xa, Xb)
    kap = lambda A: 0.5 * (nab(Da, Xa, A).T @ Xb - nab(Db, Xb, A).T @ Xa)
    kM, kB = kap(AM), kap(AF)
    jump = nab(Da, Xa, AM) - nab(Da, Xa, AF)
    St = lambda t: np.append(S @ t[:2], 0)
    for i in range(2):
        t = np.eye(3)[i]
        worst[0] = max(worst[0], np.abs(jump[:, i] - np.cross(np.cross(nu, St(t)), Xa)).max())
        worst[1] = max(worst[1], abs((kM - kB)[i] - np.cross(nu, St(t)) @ Z))
        worst[2] = max(worst[2], np.abs(np.cross(nu, St(np.cross(nu, t))) - St(t)).max())
    # integrand: beta ^ drho evaluated on a basis (f1,f2) with (-nu,f1,f2) positive: f1=e2,f2=e1
    al = np.cross(gu, Z)[:2]
    be = al - u * (kM - kB)
    f1, f2 = np.array([0, 1.0]), np.array([1.0, 0])
    assert np.linalg.det(np.array([-nu, np.append(f1, 0), np.append(f2, 0)])) > 0
    form = (be @ f1) * (dr[:2] @ f2) - (be @ f2) * (dr[:2] @ f1)
    worst[3] = max(worst[3], abs(form - be @ np.cross(nu, dr)[:2]))
    ZT = np.append(Z[:2], 0); Zn = Z[2]
    XZ = u * St(ZT) - om * ZT + Zn * guT
    worst[4] = max(worst[4], abs(form + XZ @ dr))
    worst[5] = max(worst[5], abs(al @ np.cross(nu, dr)[:2] - (om * ZT @ dr - Zn * guT @ dr)))
print('max errors [jump, kappa jump, nu x S(nu x t)=S(t), orientation, integrand = -<X(Z),drho>, alpha term]:')
print(worst)
