# universal ratios at fixed number of blocks per side q: skewness, excess kurtosis of block heights, W2_q ratios; jackknife errors
import sys,numpy as np
sys.path.insert(0,'./src'); from ana import load
D=int(sys.argv[1]); ms=sys.argv[2].split(','); Ls=[int(x) for x in sys.argv[3:]]
def jk(f,B,W):
    n=len(W); S=(B*W[:,None]).sum(0); w=W.sum(); v=f(S/w); g=np.array([f((S-B[i]*W[i])/(w-W[i])) for i in range(n)]); return v,np.sqrt((n-1)/n*((g-g.mean(0))**2).sum(0))
for m in ms:
    for L in Ls:
        l,c,B,W,info=load(f'./data/d{D}/d{D}m{m}_L{L}_*.bin')
        if not len(B): continue
        i=c.index; qs=[q for q in (2,4,8) if f'b{q}_2' in c]
        def f(x):
            o=[x[i('w3')]/x[i('w2')]**1.5, x[i('w4')]/x[i('w2')]**2-3]
            for q in qs: o+= [x[i(f'b{q}_3')]/x[i(f'b{q}_2')]**1.5, x[i(f'b{q}_4')]/x[i(f'b{q}_2')]**2-3]
            for q in qs[:-1]: o.append(x[i(f'b{q}_2')]/x[i(f'b{2*q}_2')])
            return np.array(o)
        v,e=jk(f,B,W); nm=['S_full','K_full']+[f'{a}_q{q}' for q in qs for a in ('S','K')]+[f'W{q}/W{2*q}' for q in qs[:-1]]
        print(f'm={m} L={L:3d} '+' '.join(f'{n}={x:.4f}({y:.4f})' for n,x,y in zip(nm,v,e)))
