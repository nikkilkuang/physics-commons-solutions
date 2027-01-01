#!/usr/bin/env python3
"""table of the width fits of pubfit4.py. usage: pubtab.py D:m:Lmin,..[:Lmax] [...]"""
import sys,re,subprocess
print('| d | model | sizes | form of w_n(L) | alpha | chi2/ndf | omega | C |'); print('|---|---|---|---|---|---|---|---|')
for a in sys.argv[1:]:
    D,m,Lm,*X=a.split(':'); t=subprocess.run([sys.executable,'./src/pubfit4.py',D,m,Lm]+X,capture_output=True,text=True).stdout
    for l in t.split('\n'):
        q=re.match(r'\s+(published form|with short-scale part).*?L=(\S+) chi=(\S+?)\((\S+?)\) chi2/ndf=(\S+)',l)
        if not q: continue
        o=re.search(r'omega=(\S+?)\((\S+?)\)',l); C=re.search(r' C=(\S+?)\((\S+?)\)',l); e=float(q.group(4)); bad=eval(q.group(5))>4
        if e<1e-5 or e>.2: print(f'| {D} | m={m} | {q.group(2)} | '+('published, no constant' if q.group(1)[0]=='p' else 'with short-scale part')+' | no stable minimum | - | - | - |'); continue
        print(f'| {D} | m={m} | {q.group(2)} | '+('published, no constant' if q.group(1)[0]=='p' else 'with short-scale part')+f' | {float(q.group(3)):.4f}({e:.4f}) | {q.group(5)} | '+(f'{float(o.group(1)):.2f}({float(o.group(2)):.2f})' if o else '2-2 alpha')+' | '+(f'{float(C.group(1)):.3f}({float(C.group(2)):.3f})' if C else '-')+' |')
