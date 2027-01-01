#!/usr/bin/env python3
"""exponent q of the slow term b k^q in ln P_a/P_b (no alpha, no s_n): scan of q; all other terms as in resp3.py (cubic, higher cubic, k^2, k^4), k^w term with prior width pw (0: none, free). chi2 and -2lnREML relative to the best q.
 usage: slowq.py D kmax,.. Lmin,.. pw,.. a:b [a:b ..]"""
import sys
a=sys.argv[1:]; D=a[0]; kms=a[1].split(','); Lms=a[2].split(','); pws=[None if v=='free' else float(v) for v in a[3].split(',')]; prs=a[4:]; sys.argv=['resp3.py',D,'.63',kms[0],Lms[0]]
sys.path.insert(0,'./src'); import resp3 as R; from gls import Data
QS=[.2,.3,.4,.5,.63,.8,1.,1.2,1.6]
print(f'd={D}: -2 ln(REML) relative to the best exponent; q ='+' '.join(f'{q:6.2f}' for q in QS)+'   | chi2 at best, b at best')
for pr in prs:
    x,y=pr.split(':'); X=Data(int(D),[x,y],R.ALL)
    for km in kms:
        for Lm in Lms:
            R.km=float(km); R.Lm=int(Lm)
            for pw in pws:
                o=[]
                for q in QS: R.q=q; o.append(R.fit(X,x,y,pw,True))
                v=[t[0] for t in o]; i=min(range(len(v)),key=v.__getitem__); print(f'  {x}/{y} k<={km} L>={Lm} k^w prior {pw}: '+' '*4+' '.join(f'{t-min(v):6.1f}' for t in v)+f'   | q={QS[i]} chi2 {o[i][1]:.0f}/{o[i][5]} b {o[i][2][-1]:+.3f}({o[i][3][-1]:.3f})',flush=True)
