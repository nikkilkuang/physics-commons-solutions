import sys; sys.dont_write_bytecode=True
sys.path.insert(0,'scratch/review9c/solution/code')
import os; os.chdir('scratch/review9c/solution/code')
import numpy as np, tables6 as t6, cold_extrap as ce
R,_=t6.ring_rows(); T,_=t6.sat_rows()
for name,Q,keys in (('rings',R,[(1.03,.7),(1.03,1.25),(1.05,.7),(1.07,.7),(1.1,.7),(1.03,.4)]),('Saturns',T,[(1.12,0.),(1.055,0.)])):
    o=ce.groups(Q)
    for k in keys:
        if k in o: print(name,k,' '.join('%.3f:%.4f'%(r['kap'],r['ratio']) for r in o[k][:9]))
    if name=='rings':
        for k,s in sorted(o.items()):
            if k[1]<=1 and k!=(1.03,.7): continue
            kc=s[0]['kap']; K=kc*np.linspace(1,0,21)[1:]
            n=[]
            for g in (1,2,3):
                v=ce.cont(s,k[0],k[1],g,K)
                n.append('-' if v is None else '%d nan, max %.3f at k/kc=%.2f, end %.3f'%(np.isnan(v).sum(),np.nanmax(v),K[int(np.nanargmax(v))]/kc,v[-1]))
            if k in ((1.03,1.25),(1.05,1.3),(1.07,1.3),(1.1,1.3),(1.4,1.5),(1.3,1.4),(1.2,1.4),(1.03,.7)): print('cont',k,'kc=%.3f'%kc,n)
