"""Illustration only (not used in the proof): open quantum baker map with 3 legs, the middle one removed.
Classical data: d = log2/log3 (dimension of T is 2d), escape rate g = log(3/2), threshold exp(-g/2) = sqrt(2/3).
The theorem for open maps says: #{|lambda| > r} = O(N^{d-eps}) for r > exp(-g/2).
Part 1: antiperiodic (Saraceno) quantization, N = 3^k and 3*2^j: counts for radii on both sides of the threshold and
least-squares exponents.  Part 2: Walsh quantization, where the spectrum is explicit; its typical modulus
|det Omega|^{1/2} must be <= exp(-g/2), with equality when Omega is a multiple of a unitary matrix (8 legs, keep 0 and 2).
Sizes are computed in parallel processes; run time about 20 s. Output of the run of 2027-01-01: toy_baker.txt"""
import os
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ.setdefault(_v, '2')     # few BLAS threads, also when the script is run alone
import numpy as np
from multiprocessing import Pool
def dft(n):
    k = np.arange(n) + .5
    return np.exp(-2j*np.pi*np.outer(k, k)/n)/np.sqrt(n)
def baker(N):
    m = N//3; A = np.zeros((N, N), complex); f = dft(m)
    A[:m, :m] = f; A[2*m:, 2*m:] = f
    return dft(N).conj().T @ A
d = np.log(2)/np.log(3); thr = np.sqrt(2/3)
Ns = [81, 162, 243, 486, 729, 1458, 2187]
radii = [0.3, 0.5, 0.7, thr, 0.85, 0.9, 0.95]
def counts(N):
    lam = np.abs(np.linalg.eigvals(baker(N)))
    return lam.max(), [int((lam > r).sum()) for r in radii]
with Pool(7) as pool:
    res = pool.map(counts, Ns, chunksize=1)
for N, (mx, c) in zip(Ns, res):
    print(N, "max|lambda| = %.4f" % mx, dict(zip(["%.3f" % r for r in radii], c)))
cnt = np.array([c for _, c in res], float)
print("d = %.4f, threshold exp(-g/2) = %.4f" % (d, thr))
for j, r in enumerate(radii):
    ok = cnt[:, j] > 0
    s = np.polyfit(np.log(np.array(Ns)[ok]), np.log(cnt[ok, j]), 1)[0] if ok.sum() > 2 else float('nan')
    print("r = %.3f: fitted exponent of the count %.3f   count/N^d: %s" % (r, s, np.round(cnt[:, j]/np.array(Ns)**d, 3)))
    if r in (0.85, 0.9):                 # above the threshold the exponent must be smaller than d
        assert s < d - 0.1
w = np.exp(2j*np.pi/3)
for D, keep in ((3, (0, 2)), (8, (0, 2)), (4, (0, 1)), (5, (1, 3))):
    Om = np.array([[np.exp(2j*np.pi*a*b/D) for b in keep] for a in keep])/np.sqrt(D)
    print("Walsh D=%d keep=%s: |det Omega|^(1/2) = %.4f <= exp(-g/2) = %.4f" % (D, keep, abs(np.linalg.det(Om))**.5, np.sqrt(len(keep)/D)))
    assert abs(np.linalg.det(Om))**.5 <= np.sqrt(len(keep)/D) + 1e-12
print("OK")
