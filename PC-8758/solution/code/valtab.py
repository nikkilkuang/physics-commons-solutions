#!/usr/bin/env python3
"""table of all fit forms at a dimension where alpha is known, from headline_d{D}.json (headline.py D models Lmin kmax): value, error, difference from the known value absolute and in units of the combined error.
 usage: valtab.py D known error"""
import sys,json,numpy as np
D=int(sys.argv[1]); a0,e0=float(sys.argv[2]),float(sys.argv[3]); h=json.load(open(f'./solution/tables/headline_d{D}.json'))
N=[('protocol','**(a) protocol:** k^2 and k^(2 - 2 alpha), prior width 0.1','k <= 0.8'),('protocol_k06','the same','k <= 0.6'),('protocol_k10','the same','k <= 1.0'),('kw_free','k^(2 - 2 alpha), free amplitude','k <= 0.8'),('k1_03','**(b)** protocol + k^1, prior width 0.3','k <= 0.8'),('k1_03_k06','the same','k <= 0.6'),('k1_03_k10','the same','k <= 1.0'),('k1_free','protocol + k^1, free amplitude','k <= 0.8'),('k05_03','protocol + k^0.5, prior width 0.3','k <= 0.8'),('k14_03','k^2 and k^1.4, prior width 0.3','k <= 0.8'),('protocol_qh','(a) with two higher cubic terms','k <= 0.8'),('k1_03_qh','(b) with two higher cubic terms','k <= 0.8'),('onepower','one power k^q in place of all isotropic terms','k <= 0.8'),('kwonly','k^(2 - 2 alpha) only','k <= 0.8'),('k2only','k^2 only','k <= 0.8')]
print(f'| isotropic terms (besides k^4) | window | alpha({D}) | difference from {a0}({e0*1e4:.0f}) | in combined errors | chi^2/ndf |'); print('|---|---|---|---|---|---|')
for k,n,w in N:
    v=h[k]; d=v['alpha']-a0; print(f"| {n}{f', q = {v[chr(113)]:.2f}({v[chr(101)+chr(113)]:.2f})' if k=='onepower' else ''} | {w} | {v['alpha']:.4f} +- {v['err']:.4f} | {d:+.4f} | {d/np.hypot(v['err'],e0):+.1f} | {v['chi2']:.0f}/{v['ndf']} |")
