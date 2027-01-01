import numpy as np, tables6 as t6, check_lines as cl
R,_=t6.ring_rows(); T,_=t6.sat_rows()
# which partners with Omega2=0 does crude() use?
import inspect
src=inspect.getsource(cl.crude).replace("def crude(","def crude2(").replace("    if not W: return None","    return W\n    if not W: return None"); ns=dict(vars(cl)); exec(src,ns)
for name,Q in (('rings',R),('Saturns',T)):
    o=cl.lines([r for t in Q for r in Q[t]]); G={}
    for t in Q:
        for r in Q[t]: G.setdefault((round(r['O1'],3),round(r['O2'],2)),[]).append(r)
    L={'rings':[(1.03,1.15),(1.03,1.25),(1.05,1.25),(1.05,1.5),(1.07,1.3),(1.1,1.6),(1.2,1.4),(1.2,1.8),(1.3,1.4),(1.4,1.5),(1.4,2.),(1.7,1.9),(2.,1.8),(2.,2.2),(2.8,1.8)],'Saturns':[(1.12,.5),(1.12,1.),(1.12,1.25),(1.2,.5),(1.2,1.),(1.4,.7),(2.,1.),(2.,1.8)]}[name]
    for k in L:
        m=max(G[k],key=lambda r:r['ratio'])['kap']; W=ns['crude2'](o,k,np.log(m)); z=[w for w in W if w[2][1]==0]
        if z: print(name,k,'partner with Omega2=0: %d comparisons, kappa %.3f-%.3f, largest |defect| %.1e'%(len(z),min(w[0] for w in z),max(w[0] for w in z),max(w[1] for w in z)))
print('done')
