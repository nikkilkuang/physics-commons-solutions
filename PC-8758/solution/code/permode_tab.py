#!/usr/bin/env python3
"""table of the single-exponent, mode-by-mode extrapolations (permode.py) for several windows and exponents. usage: permode_tab.py D models Lmin [L-list]"""
import sys,subprocess,re
from concurrent.futures import ThreadPoolExecutor as T
D,ms,Lm=sys.argv[1:4]; SZ=sys.argv[4:5]; ks=['1.0','0.8','0.6','0.45']; ws=['1.0','1.3','1.6','2.0']
def one(a):
    k,w=a; o=subprocess.run(['python3','./src/permode.py',D,ms,k,Lm,w,*SZ],capture_output=True,text=True).stdout; m=re.search(r'all modes, all models: alpha = ([-\d.]+) \+- ([\d.]+), chi2/ndf = ([\d.]+)/(\d+)',o); return f'{float(m[1]):.4f}({float(m[2]):.4f}), {float(m[3]):.0f}/{m[4]}' if m else '-'
with T(2) as p: r=list(p.map(one,[(k,w) for k in ks for w in ws]))
print('| window | '+' | '.join(f'omega = {w}' for w in ws)+' |'); print('|---'*(len(ws)+1)+'|')
for i,k in enumerate(ks): print(f'| k <= {k} | '+' | '.join(r[i*len(ws):(i+1)*len(ws)])+' |')
