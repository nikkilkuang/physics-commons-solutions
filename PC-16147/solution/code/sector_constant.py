"""The sector constant without the sector A1: differences of two sectors in which the leading term cancels, over the whole range of the fits, in units of the predicted value
(prediction 1 in every column; c = l0/(4 pi)).  Mean over the grid points; brackets: standard error of the mean, points taken as independent (last two digits).
usage: sector_constant.py d [Kmax] [--ext]"""
import sys, numpy as np
import fit_all
from fit_all import gather
from final_exponents import RULE
if __name__=='__main__':
    d=int(sys.argv[1]); a=[x for x in sys.argv[2:] if x[0]!='-']; Kx=float(a[0]) if a else 1.2e6; fit_all.EXT='--ext' in sys.argv; c=(d-2)/(4*np.pi)
    m=lambda x:f"{x.mean():.2f}({100*x.std(ddof=1)/np.sqrt(len(x)):.0f})"
    print(f"d/R={d}, c={c:.4f}, 300 < K < {Kx:g}\n| C | (E/2-A2)/c | (T2-T1)/2c | (E/2-T1/3)/(c/3) | (T2/3-E/2)/(c/3) | the same four for K < 1e4 | for K > 1e4 |\n|---|---|---|---|---|---|---|")
    for C in RULE[d]:
        g={s:gather(d,s,C,300,Kx) for s in ('A2','E','T1','T2')}; k=g['E'][0]; r={s:np.interp(np.log(k),np.log(g[s][0]),g[s][1]) for s in g}; assert all(len(g[s][0])==len(k) for s in g)
        q=[(r['E']/2-r['A2'])/c,(r['T2']-r['T1'])/(2*c),(r['E']/2-r['T1']/3)/(c/3),(r['T2']/3-r['E']/2)/(c/3)]
        print(f"| {C:g} | "+' | '.join(m(x) for x in q)+" | "+', '.join(m(x[k<1e4]) for x in q)+" | "+', '.join(m(x[k>1e4]) for x in q)+" |")
