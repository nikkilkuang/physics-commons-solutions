"""Strut rings with kappa<2: does (Omega1-1)^2 J1 tend to the Kerr-membrane value f_K at every L, as Sec. 6.6 and strut_table.txt say?  At L=0 the author's own limit string has f(1.49)=0.081, not f_K."""
import sys; sys.dont_write_bytecode=True; sys.path.insert(0,'scratch/review5/solution/code')
import json,glob,os,numpy as np, limit_table as lt
D='scratch/review5/solution/data/'
L0=lt.line(0.); k=np.array([r['kap'] for r in L0]); f=np.array([r['fI'] for r in L0])
for fn in sorted(glob.glob(D+'STR*.jsonl')):
    R=[json.loads(x) for x in open(fn)]
    if not R: continue
    K=[r['kap'] for r in R]
    print('%s: %d records, kappa %.3f..%.3f, Omega1 %.4f..%.4f, Omega2 %.2f..%.2f, L %.3f..%.3f'%(os.path.basename(fn),len(R),min(K),max(K),min(r['O1'] for r in R),max(r['O1'] for r in R),min(r['O2'] for r in R),max(r['O2'] for r in R),min(r.get('L',0) for r in R),max(r.get('L',0) for r in R)))
    if max(K)<2:
        M=lt.membranes(np.median(K),0.); print('    f_K=%.5f, limit string (L=0) at this kappa f=%.5f'%(M[0][2],np.interp(np.median(K),k,f)))
        for r in sorted(R,key=lambda r:-r['O1'])[:]:
            print('      kappa=%.4f O1=%.5f L=%+.3f  e^2J1=%.5f  e S=%.4f kerr %.0e'%(r['kap'],r['O1'],r.get('L',0),(r['O1']-1)**2*r['J1'],(r['O1']-1)*r['S'],r.get('kerr',np.nan)))
