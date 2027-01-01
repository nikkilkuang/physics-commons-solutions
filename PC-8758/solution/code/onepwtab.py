#!/usr/bin/env python3
"""data/an/onepw_D.json (src/onepw.py) -> solution/tables/onepw.txt and headline_op.json (keys d5k080 etc.)"""
import json,os
T='./solution/tables/'; O={}; f=lambda a,e: f'{a:.4f}({1e4*float(format(e,".4f")):.0f})'; L=['| d | window | form (a) | k^(2 - 2 alpha) alone; chi^2 minus that of (a) | k^1.07 alone; chi^2 minus that of (a) | one free power alone; chi^2 minus that of (a) | its exponent |','|---|---|---|---|---|---|---|']
for d in (6,5,4,3,2):
    p=f'./data/an/onepw_{d}.json'
    if not os.path.exists(p): continue
    for r in json.load(open(p)):
        O[f"d{d}k{round(100*r['kmax']):03d}"]=dict(r,devkw=(r['kw']-1/d)/r['ekw'],devone=(r['one']-1/d)/r['eone'],dev107=(r['k107']-1/d)/r['ek107']); L.append(f"| {d} | k <= {r['kmax']:g} | {f(r['a'],r['ea'])} | {f(r['kw'],r['ekw'])}; {r['dkw']:+.0f} | {f(r['k107'],r['ek107'])}; {r['dk107']:+.0f} | {f(r['one'],r['eone'])}; {r['done']:+.0f} | {r['q']:.2f}({100*r['eq']:.0f}) |")
open(T+'onepw.txt','w').write('\n'.join(L)+'\n'); json.dump(O,open(T+'headline_op.json','w'),indent=1); print('\n'.join(L))
