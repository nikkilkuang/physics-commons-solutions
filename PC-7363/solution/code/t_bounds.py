"""Memory checks of the kernels pd.c / bl.c.
  t_bounds.py identity          old (limit p<=2096) and new kernels give bit-identical populations and averages
  t_bounds.py guard LIB p       one kernel run with population arrays placed against PROT_NONE pages (both ends); with an *_ubsan library also traps on out-of-range array indices"""
import ctypes, os, sys, mmap, numpy as np
from pdlib import poisson_cdf, _fp, _dp
here = os.path.join(os.path.dirname(os.path.abspath(__file__)), ""); PAGE = mmap.PAGESIZE; libc = ctypes.CDLL(None, use_errno=True)
libc.mmap.restype = ctypes.c_void_p; libc.mmap.argtypes = [ctypes.c_void_p, ctypes.c_size_t, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_long]; libc.mprotect.argtypes = [ctypes.c_void_p, ctypes.c_size_t, ctypes.c_int]
def guarded(nbytes, end):
    n = (nbytes+PAGE-1)//PAGE; b = libc.mmap(None, (n+2)*PAGE, 3, 0x22, -1, 0); assert b not in (None, ctypes.c_void_p(-1).value)
    assert libc.mprotect(b, PAGE, 0) == 0 and libc.mprotect(b+(n+1)*PAGE, PAGE, 0) == 0
    return b+PAGE+(n*PAGE-nbytes if end else 0)
def weight(p):
    d = p//20; f = np.zeros(p); f[d:p-d+1] = 1.0; f[d] = f[p-d] = 2.5; return f*p/f.sum()
def run(lib, p, alpha=36.0, U=2048, W=128, steps=4, end=True, kind=None):
    kind = kind or ("bl" if "bl" in lib else "pd"); L = ctypes.CDLL(here+lib); f = weight(p); ff = f.astype(np.float32); h = f[:p//2+1].copy(); h[1:p//2] *= 2; fc = np.cumsum(h)/p; fc[-1] = 1; dc = poisson_cdf(2*alpha)
    Ls = ((2*p+16+15)//16)*16; nb = U*Ls*4; A, B = guarded(nb, end), guarded(nb, end); fill = L.pd_fill; fill.argtypes = [ctypes.c_void_p, ctypes.c_long, ctypes.c_int, ctypes.c_int, _fp]; fill(A, U, p, Ls, ff)
    F = L.bl_step if kind == "bl" else L.pd_step; F.restype = ctypes.c_long; base = [ctypes.c_void_p, ctypes.c_void_p, ctypes.c_long, ctypes.c_int, ctypes.c_int, ctypes.c_int, _fp, _dp, _dp, ctypes.c_int, ctypes.c_uint64, ctypes.c_uint64, ctypes.c_long, ctypes.c_long, _dp, ctypes.c_void_p, ctypes.c_int, ctypes.c_int, ctypes.c_int, _dp]
    F.argtypes = base+([_dp] if kind == "bl" else []); out = []; nub = np.zeros(p)
    for t in range(steps):
        st = np.zeros(24); G = np.zeros(p); G2 = np.zeros(p); a = [A, B, U, W, p, Ls, ff, fc, dc, len(dc)-1, 7, t, 0, U//W, st, nub.ctypes.data, 1, 0 if kind == "bl" else 8, 1, G]+([G2] if kind == "bl" else [])
        rc = F(*a); out.append((rc, st.copy(), G.copy(), G2.copy())); A, B = B, A
    H = np.ctypeslib.as_array(ctypes.cast(A, ctypes.POINTER(ctypes.c_float)), (U*Ls,)).copy()
    return out, H, nub
if __name__ == "__main__":
    if sys.argv[1] == "identity":
        for old, new in (("libpd_p2096.so", "libpd_new.so"), ("libbl_p2096.so", "libbl_new.so")):
            for p in (160, 200, 300, 400, 800, 1600, 2000):
                a, Ha, na = run(old, p); b, Hb, nb = run(new, p)
                same = np.array_equal(Ha, Hb) and np.array_equal(na, nb) and all(np.array_equal(x[k], y[k]) for x, y in zip(a, b) for k in (1, 2, 3))
                print(old, new, "p", p, "return codes", {x[0] for x in a}, {x[0] for x in b}, "bit-identical:", same, "q %.4f" % (b[-1][1][3]/b[-1][1][4]), flush=True)
    else:
        for end in (True, False): out, H, nub = run(sys.argv[2], int(sys.argv[3]), end=end); print(sys.argv[2], "p", sys.argv[3], "end" if end else "start", "rc", out[-1][0], "q %.4f" % (out[-1][1][3]/max(out[-1][1][4], 1)), "finite", bool(np.isfinite(H).all()), flush=True)
