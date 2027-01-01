"""Bounds B_l = B[T^l(delta)] >= Sigma(alpha;f) with the C kernel bl.c (same recursion as pd.c, extra low-variance averages)."""
import ctypes, os, sys, json, time, numpy as np
from pdlib import Pop, poisson_cdf, ks, flat, _fp, _dp
_bl = ctypes.CDLL(os.path.join(os.path.dirname(os.path.abspath(__file__)), os.environ.get("BLLIB", "libbl.so")))
_bl.bl_step.argtypes = [ctypes.c_void_p, ctypes.c_void_p, ctypes.c_long, ctypes.c_int, ctypes.c_int, ctypes.c_int, _fp, _dp, _dp, ctypes.c_int, ctypes.c_uint64, ctypes.c_uint64, ctypes.c_long, ctypes.c_long,
                        _dp, ctypes.c_void_p, ctypes.c_int, ctypes.c_int, ctypes.c_int, _dp, _dp]
_bl.bl_step.restype = ctypes.c_long
def xlogx(z): return np.where(z > 0, z*np.log(np.maximum(z, 1e-300)), 0.0)
sym = lambda g: np.r_[g[0], (g[1:]+g[1:][::-1])/2]
class BPop(Pop):
    def bstep(self, alpha, gs=1):
        """D -> T(D). returns averages; h: entropy of T(D); I1,L: of T(D) (new population); G: G^{T(D),D}; G2: G^{T(D),T(D)}"""
        st = np.zeros(24); G = np.zeros(self.p); G2 = np.zeros(self.p); dc = poisson_cdf(2*alpha); assert 1-dc[min(self.W-self.Ke-2, 400)] < 1e-3
        rc = _bl.bl_step(self.A.ctypes.data, self.B.ctypes.data, self.U, self.W, self.p, self.Ls, self.ff, self.fcdf, dc, len(dc)-1, self.seed, self.t, 0, self.U//self.W, st, None, self.stratify, 0, gs, G, G2)
        assert rc == 0, "kernel: parameters outside the range of its arrays"
        self.A, self.B = self.B, self.A; self.t += 1; n = st[4]; m = max(st[16], 1); x = st[18]/m
        return dict(h=st[9]/n, sh=np.sqrt(max(st[19]/n-(st[9]/n)**2, 0)/n), I1=st[14]/n, L=st[15]/m, x=x, sx=np.sqrt(max(st[17]/m-x*x, 0)/m), q=st[3]/n, lz=st[0]/n, G=sym(G/st[13]), G2=sym(G2/m), fail=st[7])
def bounds(f, alpha, lmax, U, seed, gs=1, W=int(os.environ['BW']) if 'BW' in os.environ else None):
    """list of dict(l,B,err,g) for l=0..lmax (environment BW: window size, needed for mean degrees above 90); g = p dB_l/df at fixed D_l (explicit part) up to a constant"""
    f = f/np.mean(f); p = len(f); P = BPop(f, U=U, seed=seed, W=W); D = float(np.mean(xlogx(f))); x, sx = D, 0.0; lf = np.log(np.maximum(f, 1e-12)); Gdd = lf; out = []
    for l in range(lmax+1):
        s = P.bstep(alpha, gs); B = np.log(p)-s['h']-alpha*x; out.append(dict(l=l, B=B, err=float(np.hypot(s['sh'], alpha*sx)), h=s['h'], x=x, q=s['q'], fail=s['fail'], g=alpha*(Gdd-2*s['G'])))
        x, sx, Gdd = s['x'], s['sx'], s['G2']
    return out
if __name__ == "__main__":      # blib.py spec p alpha lmax U nseeds
    from qrun import weight
    spec, p, alpha, lmax, U, ns = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]); f = weight(spec, p); t0 = time.time()
    R = np.array([[r['B'] for r in bounds(f, alpha, lmax, U, s+1)] for s in range(ns)]); e = np.array([r['err'] for r in bounds(f, alpha, lmax, U, 1)])/ns**.5
    print("%s p=%d alpha=%.3f U=%d x %d: " % (spec, p, alpha, U, ns)+"  ".join("B%d=%.4f(%.4f)" % (l, m, max(e[l], (R[:, l].std(ddof=1)/ns**.5 if ns > 1 else 0))) for l, m in enumerate(R.mean(0))), " t %.0f" % (time.time()-t0), flush=True)
