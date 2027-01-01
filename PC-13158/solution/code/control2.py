"""Test without a fit (crossing7.py) at and beyond the end point: xi=3.0, 3.4, 3.5, 4.0 and, far beyond it, 6.0 and 8.0.  Ratio R of the pair means at the temperature where x_p equals its partner level; 1 in the limit on the Ashkin-Teller line.
usage: control2.py  -> DATA/record7/control2.json, readable table on stdout"""
import sys,os,json
import crossing7 as c
from atdata import DATA,load_diag,sizes
if __name__=='__main__':
    D=load_diag(); O=[]
    for xi,T in ((3.0,.33263),(3.4,.31675),(3.5,.31315),(4.0,.29702),(6.0,.25292),(8.0,.22640)):
        if not sizes(D,xi): continue
        r=c.one(D,xi,T); q=dict(xi=xi,rows=r,rm=c.extra(r,'rm')); O.append(q)
        print(f"xi={xi}: R at T_x: "+' '.join(f"{a['N']}:{a['rm']:.5f}" for a in r)+f"  limit {q['rm']['two']:.4f} (N^-2), {q['rm']['three']:.4f} (N^-{q['rm']['p']:.2f});  N={r[-1]['N']}: T_x={r[-1]['T']:.6f}, "+' '.join(f"{k}={r[-1]['lev'][k]:.4f}" for k in ('p','t','tb','s')))
    json.dump(O,open(os.path.join(DATA,'record7/control2.json'),'w'))
