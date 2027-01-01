"""Residuals of the 24 merger fits at Omega2=1.2, more digits: dropped against kept fits to the same data."""
import sys; sys.dont_write_bytecode=True; sys.path.insert(0,'scratch/review5/solution/code')
import limit_table as lt
L=lt.line(1.2); M=L[:1]
for r in L[1:]:
    if r['kap']>1.02*M[-1]['kap']: M.append(r)
for nm,A in (('all',L),('2%',M)):
    for n in (4,6,8):
        v=[lt.merger(1.2,A,n,p) for p in (1.5,1.75,2.,None)]
        print('%-4s n=%d kappa %.3f..%.3f  '%(nm,n,A[0]['kap'],A[n-1]['kap'])+'  '.join('p=%.2f k*=%+.3f rms=%.2e %s'%(x[4],x[0],x[3],'kept' if 0<x[0]<L[0]['kap'] and x[3]<1.5e-2 else 'DROPPED') for x in v))
