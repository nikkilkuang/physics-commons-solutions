"""Finite-size scaling of the largest quasi-static jump (output of branch_sor.py).
 1. table  J(L,r), ratio J(2L)/J(L) and the r where this ratio equals 2^(-beta/nu) (beta/nu = 0.025, cond-mat/9807336)
 2. fit J = L^(-b) P3(x), x = (r-rc) L^(1/nu), with 1/nu and b fixed or free
 3. extrapolation of the field of the jump, h_J(L) = hc + c L^(-y)
usage: fss.py file1.npz file2.npz ...   (all with the same lattice constant; L in lattice units, physical size L a)"""
import sys, numpy as np
from scipy.optimize import least_squares
rng = np.random.default_rng(1); D = {}
for fn in sys.argv[1:]:
    z = np.load(fn); a = float(z['a'])
    for i, r in enumerate(z['rs']):
        if np.any(z['J'][i]): D[(int(z['L']), round(float(r), 3))] = (z['J'][i], z['HJ'][i])
Ls = sorted({k[0] for k in D}); rs = sorted({k[1] for k in D}, reverse=True); ix = {}; bo = {k: ix.setdefault((k[0], len(v[0])), rng.integers(0, len(v[0]), (400, len(v[0])))) for k, v in D.items()}          # joint resampling: the same noise samples are used for all r
Jb = {k: D[k][0][bo[k]].mean(1) for k in D}; J = {k: D[k][0].mean() for k in D}; R2 = {k: (D[k][0]**2).mean()/D[k][0].mean()**2-1 for k in D}
print('r      '+'   '.join(f'L={L:<4d} J(err)    R2-1  ' for L in Ls))
for r in rs: print(f'{r:+.3f} '+'   '.join(f'{J[L, r]:.4f}({Jb[L, r].std()*1e4:.0f}) {R2[L, r]:.4f}' if (L, r) in D else ' '*22 for L in Ls))
b0 = 0.025
for L in Ls:
    if 2*L not in Ls: continue
    q = [r for r in rs if (L, r) in D and (2*L, r) in D]
    if len(q) < 3: continue
    def cross(f): y = np.log(np.array([f(2*L, r)/f(L, r) for r in q]))/np.log(2)+b0; k = [i for i in range(len(q)-1) if y[i]*y[i+1] <= 0]; return np.nan if not k else q[k[0]]+(q[k[0]+1]-q[k[0]])*y[k[0]]/(y[k[0]]-y[k[0]+1])
    c = [cross(lambda l, r: Jb[l, r][m]) for m in range(400)]; print(f'J({2*L})/J({L}) = 2^-{b0} at r = {cross(lambda l, r: J[l, r]):+.4f} +- {np.nanstd(c):.4f}', ' ratios', ' '.join(f'{r:+.2f}:{J[2*L, r]/J[L, r]:.3f}' for r in q))
for Lmin in Ls[:-2]:
    K = [k for k in D if k[0] >= Lmin and abs(k[1]+0.64) < 0.12]
    for fix in ((0.71, 0.025), None):
        def res(p, jj): inv, b = fix if fix else p[5:7]; x = np.array([(k[1]-p[0])*(k[0]*a/32)**inv for k in K]); return (np.array([(k[0]*a/32)**(-b) for k in K])*(p[1]+x*(p[2]+x*(p[3]+x*p[4])))-jj)/np.array([Jb[k].std() for k in K])
        p0 = [-0.64, 1.3, -1, 0, 0]+([] if fix else [0.71, 0.025]); s = least_squares(res, p0, args=(np.array([J[k] for k in K]),)); B = np.array([least_squares(res, s.x, args=(np.array([Jb[k][m] for k in K]),)).x for m in range(60)])
        print(f'fit L>={Lmin}, {"1/nu=0.71, beta/nu=0.025 fixed" if fix else "free exponents"}: rc={s.x[0]:+.4f}({B[:,0].std():.4f})'+('' if fix else f' 1/nu={s.x[5]:.3f}({B[:,5].std():.3f}) beta/nu={s.x[6]:.3f}({B[:,6].std():.3f})')+f'  chi2/dof={2*s.cost:.1f}/{len(K)-len(s.x)}')
print('field of the jump, h_J(L):')
for r in rs:
    q = [L for L in Ls if (L, r) in D]; h = [D[L, r][1].mean() for L in q]; e = [D[L, r][1].std()/len(D[L, r][1])**.5 for L in q]; t = f'r={r:+.3f}: '+' '.join(f'{L}:{x:+.5f}({y*1e5:.0f})' for L, x, y in zip(q, h, e))
    if len(q) >= 3:
        ex = lambda h: (h[-1]+(h[-1]-h[-2])/((h[-2]-h[-3])/(h[-1]-h[-2])-1), np.log2((h[-2]-h[-3])/(h[-1]-h[-2]))); s = np.array([ex(np.array(h)+rng.standard_normal(len(h))*e) for _ in range(400)]); t += f'  -> hc={ex(h)[0]:+.5f}({np.std(s[:,0])*1e5:.0f}), exponent {ex(h)[1]:.2f}({np.std(s[:,1]):.2f})'
    print(t)
