"""Own Fourier-Newton solution x(omega) (double precision, own H and D_xH, N+20 modes) in every cell at several omega: |x(omega)-xbar(t)| <= E and |dx/domega - vbar| <= rho in the norm (4.3)?"""
import json, numpy as np
from concurrent.futures import ProcessPoolExecutor
import sample_bounds as sb
from dde_solver import branch
d = json.load(open(sb.path)); f = float.fromhex; cert = sb.cert
nd = [(np.pi/2 if c['omega'] == 'pi/2' else f(c['omega']), f(c['tau']), f(c['s']), np.array([complex(f(a), f(b)) for a, b in c['z']])) for c in d['nodes']]
def run(i):
    m = d['N'][i]+20; ks = np.arange(-m, m+1); arr = lambda z: np.concatenate([np.zeros(m-len(z)), z[::-1].conj(), [0], z, np.zeros(m-len(z))]); (oa, ta, sa, za), (ob, tb, s_b, zb) = nd[i], nd[i+1]; Za, Zb = arr(za), arr(zb); D_ = ob-oa; out = []
    w = np.r_[16, 8, abs(np.r_[np.arange(-m, -1), np.arange(2, m+1)])].astype(float); sel = np.r_[np.arange(0, m-1), np.arange(m+2, 2*m+1)]
    for t in (0.0, 0.21, 0.5, 0.83, 1.0):
        om = oa+t*D_; x0 = np.r_[ta+t*(tb-ta), sa+t*(s_b-sa), (Za+t*(Zb-Za))[sel]]; x = x0.astype(complex).copy()
        for it in range(8):
            z = np.zeros(2*m+1, complex); z[sel] = x[2:]; z[m+1] = z[m-1] = 1; H, D, dom, *_ = sb.own(x[0], x[1], z, om, ks, m, m); st = np.linalg.solve(D, H); x = x-st
            if (w*abs(st)).sum() < 1e-12: break
        z = np.zeros(2*m+1, complex); z[sel] = x[2:]; z[m+1] = z[m-1] = 1; H, D, dom, *_ = sb.own(x[0], x[1], z, om, ks, m, m); v = np.linalg.solve(D, -dom); vb = np.r_[(tb-ta)/D_, (s_b-sa)/D_, ((Zb-Za)/D_)[sel]]
        out.append(((w*abs(x-x0)).sum()/cert[i]['E'], (w*abs(v-vb)).sum()/cert[i]['rho'], abs(x[0].imag)+abs(x[1].imag), om, x[0].real, v[0].real))
    return i, out
if __name__ == '__main__':
    with ProcessPoolExecutor(6) as ex: R = list(ex.map(run, range(348), chunksize=8))
    a = [(o[0], i) for i, r in R for o in r]; b = [(o[1], i) for i, r in R for o in r]; print('points', len(a), ' max |x-xbar|/E = %.4f (cell %d)  max |dx/domega-vbar|/rho = %.4f (cell %d)  max imaginary part of tau, s %.1e' % (*max(a), *max(b), max(o[2] for i, r in R for o in r)))
    oms = [o[3] for i, r in R for o in r if o[3] < np.pi/2-1e-9]; S = dict(zip(oms, branch(oms))); e1 = max(abs(o[3]/o[4]-S[o[3]][0]) for i, r in R for o in r if o[3] in S); e2 = max(abs((o[4]-o[3]*o[5])/o[4]**2-S[o[3]][1]) for i, r in R for o in r if o[3] in S)
    print('own Fourier-Newton against own time integration, %d frequencies: max |difference of alpha| %.1e, of alpha\' %.1e' % (len(S), e1, e2))
