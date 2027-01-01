"""Off-diagonal parts of the coefficients for the partner levels: direct + off-diagonal part against the coefficient of the even level (tables OOOO2.jsonl, OOVV.jsonl);  S_off from the closed form and from the routine of crossb.py.   usage: test_oddp.py > data/tests/oddp.txt"""
import sys,os,json; HERE=os.path.dirname(os.path.abspath(__file__)); DATA=os.environ.get('ATDATA',os.path.join(HERE,'../../data')) if os.path.isdir(os.path.join(HERE,'../../data')) else os.path.dirname(os.path.abspath(__file__))+'/../../data'
import numpy as np
rd=lambda f:[json.loads(l) for l in open(os.path.join(DATA,'hpt/kjs',f)) if l.strip()]
O={(r['x'],r['lev'],r['ops'],r['part']):r['E'] for r in rd('ODD.jsonl')}
for (x,lev,ops,part) in sorted(O):
    if part!='dir' or (x,lev,ops,'off') not in O: continue
    full=[r['E'] for r in rd('OOOO2.jsonl' if ops=='OOOO' else 'OOVV.jsonl') if r['x']==x and r['lev']==lev][-1]
    for g in ('row','diag'): a,b=O[x,lev,ops,'dir'][g],O[x,lev,ops,'off'][g]; print(f"{ops} level {lev} x_p={x} {g:4s}: direct {a:+.8f}  off-diagonal {b:+.8f}  sum {a+b:+.8f}  table of the even level {full[g]:+.8f}  difference {a+b-full[g]:+.1e}")
T=json.load(open(os.path.join(DATA,'hpt/odd2.json'))); S=T['S']; xs=[r['x'] for r in S]; d=[]
from scipy.interpolate import CubicSpline
F=[CubicSpline(xs,[r['off'][i] for r in S]) for i in (0,1)]
for r in T['0']: d.append(max(abs(float(F[i](r['x']))-r['off'][i]) for i in (0,1)))
print(f"S_off (x_p): closed form (interpolated) against the routine of crossb.py at {len(d)} values of x_p: largest difference {max(d):.1e}")
for ops,lev in (('OOOO','t'),('OOOO','p'),('OOVV','p')):
    v=sorted((x,E) for (x,l,o,p),E in O.items() if (l,o,p)==(lev,ops,'off')); print(f"{ops} level {lev}, off-diagonal part: "+'; '.join(f"{x:g}: {E['row']:+.6f} {E['diag']:+.6f}" for x,E in v))
