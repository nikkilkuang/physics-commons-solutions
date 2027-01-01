# T20: check of the short argument used in finding B1: for small |tau|=r the zeros of N_I with |tau*s+1| >= eps are s = k-t+eta,
# eta small and derivative ds/dt close to -1, so that Im s<0 on U_+.  Sample points t on the half circle |tau|=r.
import math
from flint import acb, arb, ctx
from nz import NI, jets
ctx.prec = 260
def root(k, t):
    s = acb(k) - t
    for it in range(60):
        j = jets(NI, s, t)
        d = j[0]/j[1]
        s = acb((s - d).real.mid(), (s - d).imag.mid())
        if float(abs(d).mid()) < 1e-40: break
    else:
        return None, None
    j = jets(NI, s, t)
    return s, -j[2]/j[1]
for r in (0.05, 0.025):
    for eps in (0.3,):
        bad = 0; n = 0; wd = 0; we = 0; mx = -1e9
        for ph in (1e-6, 0.7, math.pi/2, 2.5, math.pi - 1e-3, math.pi - 1e-6):
            t = acb(-0.5 + r*math.cos(ph), r*math.sin(ph))
            tau = t + acb(0.5)
            kmax = int(3/r)
            for k in sorted(set(list(range(12, kmax, max(1, kmax//12))))):
                if abs(complex(tau)*(k - complex(t)) + 1) < eps: continue
                s, sp = root(k, t)
                n += 1
                if s is None: bad += 1; continue
                e = abs(complex(s + t - k)); d = abs(complex(sp + 1))
                we = max(we, e); wd = max(wd, d)
                im = float((s.imag/t.imag).mid()); mx = max(mx, im)
                if not im < 0: bad += 1
        print(f"r={r} eps={eps}: {n} zeros k-t (12<=k<{kmax}) tested, not converged or Im s>=0: {bad}; max|s-(k-t)|={we:.1e}, max|s'+1|={wd:.1e}, max Im s/Im t={mx:.4f}")
