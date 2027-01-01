#!/usr/bin/env python3
"""data/an/wfree_D.txt (src/wfree.py) -> solution/tables/wfree.txt and headline_w.json (keys d4a, d4b2, d4aq, d4b2q: w, ew, afree, eafree, atied, eatied)"""
import re,json,os
T='./solution/tables/'; H=None; L=[]; O={}; K={'(a)':'a','(b2)':'b2','(a) + cubic':'aq','(b2) + cubic':'b2q'}
def v(x): m=re.match(r'([-.\d]+)\((\d+)\)',x); a=m.group(1); return float(a),float(m.group(2))*10**-len(a.split('.')[1])
for d in (2,3,4,5,6):
    p=f'./data/an/wfree_{d}.txt'
    if not os.path.exists(p): continue
    for l in open(p):
        c=[x.strip() for x in l.strip().strip('|').split('|')]
        if c[0]=='d' or len(c)<7: continue
        w,ew=v(c[3]); a,ea=v(c[5]); t,et=v(c[6]); O[f'd{d}{K[c[1]]}']=dict(w=w,ew=ew,afree=a,eafree=ea,atied=t,eatied=et); s=float(c[2].split('(')[0]); L.append(f"| {d} | {c[1].replace('+ cubic','with two higher cubic terms')} | {c[2]} | {2-2*s:.2f} | {c[3]} | {c[5]} | {c[6]} |")
open(T+'wfree.txt','w').write('| d | form | alpha, w = 2 - 2 alpha self-consistent (main procedure) | that w | w as a free parameter | alpha with w free | alpha with w tied to alpha in the likelihood |\n|---|---|---|---|---|---|---|\n'+'\n'.join(L)+'\n'); json.dump(O,open(T+'headline_w.json','w'),indent=1); print(open(T+'wfree.txt').read())
