"""Where does the rise of chi2 at xi=.2, .3 come from?  The reference fit (free / with (A)-(D) imposed) is repeated with the prior width of one group of omitted terms multiplied by 10 (all sizes and geometries; the partner levels share the amplitudes).
'g34': the variation 'g^3,g^4 free beyond w=1.3' of record7.py (xi=.3, .4 only).  Done for the narrowest prior choice of chiat7.py (s=.1, kG=1) and for the reference widths (s=.3, kG=2).   usage: narrow7.py nproc [xi,xi [g34]]  (g34: only this variation)  -> data/record7/narrow.json, narrow.txt (stdout)"""
import os
for _k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'): os.environ.setdefault(_k,'1')
import sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import json,at7,record7
from multiprocessing import Pool
OUT=os.path.join(at7.DATA,'record7'); PRI=dict(narrow=dict(s=.1,kG=1.),reference={}); FIX=('s','t','pl','c')
ONE=('dv','v0','v4','e2','e4','c3')      # first-order terms with their own amplitudes: dual operator, descendants of V and of the energy operator, (3,0) descendant
def names(xi=.3):
    """groups of omitted terms: (level, term) or a name of ONE"""
    L=[('t',n) for n in ('4','6','8','g6','Gg','Ggg','G12g','12g','b12','bGg','bG4')]+[('pl',n) for n in ('4','6','8','g5','g6','Gg','Ggg','GGg','G12g','12g','bG12','b12','bg3','bGg','bG4')]+[('p',n) for n in ('4','6','g6','Ggg','G12g')]; return [None,'g34'] if xi==.4 or 'g34' in sys.argv else [None,'g34']+L+list(ONE)      # xi=.4: only the variation 'g34'
def hit(k,n):
    """does the parameter k belong to the group n?"""
    if n is None: return False
    if isinstance(n,str): return k==n or (n=='dv' and k.startswith('dv_'))
    return k.startswith('A_') and k.endswith(f'_{n[0]}_{n[1]}') or (k==f'A_{n[0]}_{n[1]}')
def task(a):
    xi,pr,n,imp=a; D=at7.load_diag(); R=at7.load_row(); S=dict(at7.START); r=json.load(open(f'{OUT}/xi_{xi:g}.json'))['AT imposed' if imp else 'ref']; S[xi]=at7.from_result(r); found=[0]
    def hook(pri):
        for k in pri:
            if hit(k,n): pri[k]=(pri[k][0],10*pri[k][1]); found[0]+=1
    at7.HOOK[0]=hook; q=at7.fit(D,R,xi,start=S,fix=FIX if imp else (),full=True,**PRI[pr],**(dict(extra=record7.XT) if n=='g34' else {})); amp={k.split('_')[1] if k.count('_')==3 else 'both':[float(v[0]),float(v[1])] for k,v in q['p'].items() if isinstance(n,tuple) and hit(k,n) and not k.startswith('A_odd')}; return a,dict(amp=amp,gam=float(q['P'][2]),chi=q['chi'],ev=q['ev'],conv=q['conv'],rt=q['rt'],rp=q['rp'],s=q['d']['s'],c=q['d']['c'],found=found[0]+(n=='g34'),n=q['n'])
if __name__=='__main__':
    X=[float(a) for a in sys.argv[2].split(',')] if len(sys.argv)>2 else [.2,.3,.4]; T=[(x,p,n,i) for p in PRI for x in X for n in names(x) for i in (0,1) if n!='g34' or record7.inT(x)]
    with Pool(int(sys.argv[1]) if len(sys.argv)>1 else 4) as P: R=dict(P.imap_unordered(task,T,chunksize=1))
    O=[dict(xi=x,pr=p,name=(n if n is None or isinstance(n,str) else '_'.join(n)),free=R[x,p,n,0],imp=R[x,p,n,1]) for p in PRI for x in X for n in names(x) if (x,p,n,0) in R and (R[x,p,n,0]['found'] or n is None)]
    json.dump(O,open(f'{OUT}/narrow.json','w'))
    for p in PRI:
        for x in X:
            L=[r for r in O if r['xi']==x and r['pr']==p]; b=L[0]; print(f"xi={x:g}, {p} widths: free / imposed chi2 {b['free']['chi']:.1f} / {b['imp']['chi']:.1f}, rise {b['imp']['chi']-b['free']['chi']:.1f}, 1e5 (x_t/4x_p-1) = {1e5*(b['free']['rt'][0]-1):+.2f}({1e5*b['free']['rt'][1]:.2f}), 1e5 (4x_p x_plaq-1) = {1e5*(b['free']['rp'][0]-1):+.2f}({1e5*b['free']['rp'][1]:.2f})")
            for r in sorted(L[1:],key=lambda r:r['imp']['chi']):
                f,i=r['free'],r['imp']; print(f"    {r['name']:8s} {'free:' if r['name']=='g34' else 'x10: '} free {f['chi']:6.1f} imposed {i['chi']:6.1f} rise {i['chi']-f['chi']:5.1f}  lnE free {f['ev']-b['free']['ev']:+6.1f} imposed {i['ev']-b['imp']['ev']:+6.1f}   x_t/4x_p {1e5*(f['rt'][0]-1):+.2f}({1e5*f['rt'][1]:.2f})  4x_p x_plaq {1e5*(f['rp'][0]-1):+.2f}({1e5*f['rp'][1]:.2f})"+(('   amplitude (imposed) '+' '.join(f"{g} {v[0]:+.1f}({v[1]:.1f})" for g,v in sorted(i['amp'].items()))) if i['amp'] else '')+('' if f['conv'] and i['conv'] else '   (not converged)'))
