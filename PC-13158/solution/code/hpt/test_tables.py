"""Numerical accuracy of the tabulated third- to fifth-order coefficients (reads the stored integrals only).   usage: test_tables.py
 E3 (gam^2 g): independence of the regulator direction.   E4 (gam^4): kjs.py (40 points) against kjs2.py with 30-40 points and different radii.   R (gam^2 g^2): common residues (see taboovv.py).   E5 (gam^4 g): kjs2.py with different quadratures."""
import sys,os,json; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from atdata import DATA
K=os.path.join(DATA,'hpt/kjs'); rd=lambda f:[json.loads(l) for l in open(f)] if os.path.exists(f) else []
T=json.load(open(os.path.join(K,'OOV2.json'))); print(f"E3: {len(T)} values of x_p ({T[0]['x']:.4f}-{T[-1]['x']:.4f}); largest 1/r coefficient {max(max(r['p_pole'],r['t_pole']) for r in T):.1e}; largest change with the regulator direction (1,1)->(1,-.35): {max(max(r['p_dir'],r['t_dir']) for r in T):.1e}")
print('\nE4 at x_p=.145 (row, diagonal):'); R=[r for r in rd(os.path.join(K,'OOOO2.jsonl')) if r['x']==.145 and 'Q' not in r]
for r in R: print(f"  level {r['lev']:2s} kjs.py  {r['nc']} points, radii {r['h']},{r['h1']}: {r['E']['row']:+.6f} {r['E']['diag']:+.6f}   1/r coefficient {max(r['poles'][g][-1] for g in ('row','diag')):.0e}  imaginary part {r['imag']['row']:.0e}")
for r in sorted(rd(os.path.join(DATA,'tests/e4_quadrature.jsonl')),key=lambda r:(r['lev'],r['Q']['K'],r['Q']['TH'])): q=r['Q']; print(f"  level {r['lev']:2s} kjs2.py {q['K']} points, theta {q['TH']}, {q['NG']} Gauss points: {r['E']['row']:+.6f} {r['E']['diag']:+.6f}   1/r coefficient {max(r['poles'][g][-1] for g in ('row','diag')):.0e}  imaginary part {r['imag']['row']:.0e}")
print('\nE4 tables: largest 1/r coefficient and imaginary part per level'); A=rd(os.path.join(K,'OOOO2.jsonl'))
for l in ('0','p','t','pl'):
    v=[r for r in A if r['lev']==l]
    if v: print(f"  level {l:2s}: {len(v)} values of x_p, {max(r['poles'][g][-1] for r in v for g in ('row','diag')):.0e}, {max(r['imag'][g] for r in v for g in ('row','diag')):.0e}")
print('\nE5 (row, diagonal):')
for r in rd(os.path.join(K,'OOOOV2.jsonl'))+rd(os.path.join(DATA,'tests/e5_quadrature.jsonl')): q=r['Q']; print(f"  x_p={r['x']}: {q['K']} points, theta {q['TH']}, {q['NG']} Gauss points: {r['E']['row']:+.6f} {r['E']['diag']:+.6f}   1/r coefficients {r['poles']['row']}  imaginary part {r['imag']['row']:.0e}  {r['sec']} s")
