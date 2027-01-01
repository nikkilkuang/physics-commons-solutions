"""All merger fits of limit_table.py, including the ones the script drops (author's functions imported read-only)."""
import sys; sys.dont_write_bytecode=True; sys.path.insert(0,'scratch/review5/solution/code')
import numpy as np, limit_table as lt
for O2 in (0.,.5,1.,1.1,1.2):
    L=lt.line(O2); M=L[:1]
    for r in L[1:]:
        if r['kap']>1.02*M[-1]['kap']: M.append(r)
    print('\nOmega2=%.2f  coldest kappa=%.4f'%(O2,L[0]['kap'])); kept=0; tot=0
    for nm,A in (('all',L),('2%',M)):
        for n in (4,6,8):
            if n>len(A): continue
            row=[]
            for p in (1.5,1.75,2.,None):
                v=lt.merger(O2,A,n,p); ok=0<v[0]<L[0]['kap'] and v[3]<1.5e-2; kept+=ok; tot+=1
                row.append('%s k*=%.3f r*=%.3f q=%.3f rms=%.0e p=%.2f'%('   ' if ok else 'XXX',v[0],v[1],v[2],v[3],v[4]))
            print('  %-4s n=%d | '%(nm,n)+' | '.join(row))
    print('  kept %d of %d'%(kept,tot))
