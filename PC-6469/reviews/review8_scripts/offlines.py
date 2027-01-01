# which used solutions (z<0.01) are on no line of the tables of maxima?  which are the largest ratios among them?
import json,numpy as np
D='scratch/review8/solution/data/'
def zof(r): return r['xi2']*min(1.,r['S']**(2/3))
for name in ('rings','saturns'):
    d=json.load(open(D+'rows_%s.json'%name))['rows']; A=[(t,r) for t in d for r in d[t] if zof(r)<.01]
    G={}
    for t,r in A: G.setdefault((round(r['O1'],3),round(r['O2'],2)),[]).append((t,r))
    L={}
    for k,q in G.items():
        x=np.array([r['kap'] for t,r in q])
        if len(np.unique(x.round(4)))<4 or x.max()/x.min()<1.25: continue
        L[k]=1
    off=[(t,r) for t,r in A if (round(r['O1'],3),round(r['O2'],2)) not in L]
    print(name,'used',len(A),'lines',len(L),'off-line',len(off))
    print(' lines:',sorted(L))
    off.sort(key=lambda z:-z[1]['ratio'])
    for t,r in off[:25]: print('   %-7s k=%.4f O1=%.5f O2=%.3f ratio=%.4f E=%.1f kerr=%.0e z=%.0e'%(t,r['kap'],r['O1'],r['O2'],r['ratio'],r['delta']+r['J1']+r['J2'],r['kerr'],zof(r)))
    by={}
    for t,r in off: by.setdefault(t,[]).append(r)
    for t,q in sorted(by.items(),key=lambda z:-max(r['ratio'] for r in z[1]))[:40]:
        print('   run %-6s n=%d  k %.3f-%.3f O1 %.4f-%.4f O2 %.2f-%.2f  max ratio %.4f'%(t,len(q),min(r['kap'] for r in q),max(r['kap'] for r in q),min(r['O1'] for r in q),max(r['O1'] for r in q),min(r['O2'] for r in q),max(r['O2'] for r in q),max(r['ratio'] for r in q)))
