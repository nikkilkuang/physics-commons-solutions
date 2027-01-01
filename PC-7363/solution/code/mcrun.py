"""usage: mcrun.py spec alpha N Tmax seed   (spec as in qrun.py, p=200)"""
import sys, ctypes, time, numpy as np
from qrun import weight
spec, al, N, T, seed = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]); L = ctypes.CDLL("./libmc.so"); f = weight(spec, 200).astype(float).copy(); t0 = time.time()
tm = np.unique(np.round(np.logspace(0, np.log10(T), 13)).astype(np.int64)); q = np.zeros(len(tm)); v = ctypes.c_long(0); vp = lambda a: a.ctypes.data_as(ctypes.c_void_p)
L.mc_run(ctypes.c_int(N), ctypes.c_long(int(round(al*N))), ctypes.c_int(200), vp(f), ctypes.c_uint64(seed), ctypes.c_int(len(tm)), vp(tm), vp(q), ctypes.byref(v))
print("%s alpha=%.2f N=%d seed=%d viol=%d t=%.0fs q: %s" % (spec, al, N, seed, v.value, time.time()-t0, " ".join("%d:%.3f" % z for z in zip(tm, q))), flush=True)
