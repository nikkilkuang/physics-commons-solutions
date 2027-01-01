#!/usr/bin/env python3
"""compact table of the exponent q of the isotropic correction in ln P(m=0)/P(m=1) from solution/tables/d{D}_ratq.txt (ratq.py). usage: ratq01.py D [D ..]"""
import sys,os
print('| d | window | points | best q (1 sigma range) | -2 ln(likelihood) above the minimum at q = 0.5; 1; 1.5; 2 | chi^2/ndf at the best q |'); print('|---|---|---|---|---|---|')
for D in sys.argv[1:]:
    f=f'./solution/tables/d{D}_ratq.txt'
    if not os.path.exists(f): continue
    w=''
    for l in open(f):
        if l.startswith('k <='): w=l.strip()
        if l.startswith('| pair'): h=[x.strip() for x in l.split('|')[1:-1]]
        if l.startswith('| 0/1'): c=[x.strip() for x in l.split('|')[1:-1]]; d=dict(zip(h,c)); print(f"| {D} | {w} | {d['points']} | {d['best q (Dchi2=1)'].replace('..',' to ')} | "+'; '.join(d[f'q={q:.2f}'].replace('-0.0','0.0') for q in (.5,1,1.5,2))+f" | {d['chi2/ndf']} |")
