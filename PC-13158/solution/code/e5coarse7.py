"""Influence of the accuracy of E5 (gam^4 g coefficient of x_t): reference fits for xi>=2.2 with the value of another quadrature in place of the one in use.
usage: e5coarse7.py [K]     K: number of contour points of the run in data/tests/e5_quadrature.jsonl that is used instead (default 26, the coarse one)      output: data/tests/e5coarse.txt"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import json,at7
from at7 import *
from record7 import from_result
K=int(sys.argv[1]) if len(sys.argv)>1 else 26; a=[json.loads(l) for l in open(os.path.join(DATA,'tests/e5_quadrature.jsonl'))]; r=[q for q in a if q['Q']['K']==K][-1]; old=dict(at7._e5[r['x']]); at7._e5[r['x']]=r['E']; at7._e5fit()
print(f"E5 at x_p={r['x']}: in use row {old['row']:.4f} diag {old['diag']:.4f};  here ({K} points, theta {r['Q']['TH']}, {r['Q']['NG']} Gauss points) row {r['E']['row']:.4f} diag {r['E']['diag']:.4f}, coefficient of 1/r^2 {r['poles']['row'][1]:.1e}")
D=load_diag(); R=load_row()
for x in (2.2,2.6,3.0,3.2,3.4,3.5):
    r0=json.load(open(os.path.join(DATA,f'record7/xi_{x:g}.json')))['ref']; q=fit(D,R,x,start=dict(START)|{x:from_result(r0)},nit=60)
    print(f"xi={x:<4} x_t/4x_p {q['rt'][0]:.5f}({q['rt'][1]:.5f}), with the value in use {r0['rt'][0]:.5f}({r0['rt'][1]:.5f}), difference {q['rt'][0]-r0['rt'][0]:+.5f}; chi2 {q['chi']:.1f} instead of {r0['chi']:.1f}; lnE {q['ev']:.1f} instead of {r0['ev']:.1f}{'' if q['conv'] else '  not converged'}",flush=True)
