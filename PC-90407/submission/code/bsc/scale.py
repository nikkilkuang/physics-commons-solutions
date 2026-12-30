"""Global scale factor a0 (k -> a0 k): makes the mean relative deviation of the J/psi, Upsilon(1S) and Z peaks from the task's scale
targets zero. The same peak fits as in reference/pilot.py; one parameter, closed form, two passes. The factor is common to all
muons: it changes no width relative to the scale."""
import numpy as np


def peaks(D, m, prompt):
    j = D.fit_onia(m[prompt], 2.9, 3.3, 3.097, 0.035).values["M"]
    u = D.fit_onia(m[prompt], 9.0, 9.9, 9.46, 0.085).values["M"]
    z = D.fit_z_window(m).values["M"]
    return np.array([j, u, z])


def global_scale(D, mu, m_roch, doc_of, log=print):
    # pairs outside the three resonance regions do not enter the fits: skip them
    keep = ((m_roch > 2.6) & (m_roch < 3.6)) | ((m_roch > 8.0) & (m_roch < 11.0)) | (m_roch > 60)
    mu = [{k: v[keep] for k, v in a.items()} for a in mu]
    prompt = np.maximum(np.abs(mu[0]["dxybs"]), np.abs(mu[1]["dxybs"])) < 0.01
    target = np.array([D.M_JPSI_PDG, D.M_UPS1_PDG, D.M_Z_TARGET])
    a0, dev = 1.0, None
    for it in range(3):
        pt = [D.apply_tables(doc_of(a0), a) for a in mu]
        m = D.pair_mass(pt[0], mu[0]["eta"], mu[0]["phi"], pt[1], mu[1]["eta"], mu[1]["phi"])
        dev = peaks(D, m, prompt) / target - 1
        log(f"  scale pass {it}: a0 - 1 = {a0 - 1:+.3e}, peaks relative to target (1e-4): J/psi {dev[0] * 1e4:+.2f}, Upsilon {dev[1] * 1e4:+.2f}, Z {dev[2] * 1e4:+.2f}")
        if it < 2:
            a0 *= 1 + float(np.mean(dev))                              # m scales with 1/k
    return float(a0), [float(v) for v in dev]
