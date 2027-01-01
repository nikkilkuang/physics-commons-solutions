"""Two-spin lines that end before the maximum: linear continuation in kappa to kappa=0 (claim in 6.4: at most 0.71), and what other continuations give."""
import json,numpy as np,collections
D='scratch/review5/solution/data/'
R=json.load(open(D+'rows_rings.json'))['rows']; G=collections.defaultdict(list)
for t in R:
    for r in R[t]:
        if r['O2']>1e-9: G[(round(r['O1'],3),round(r['O2'],2))].append(r)
n=0;c=0
for k in sorted(G,key=lambda z:(z[1],z[0])):
    L=sorted(G[k],key=lambda r:r['kap'])
    if len(L)<4 or L[-1]['kap']/L[0]['kap']<1.25: continue
    n+=1; i=int(np.argmax([r['ratio'] for r in L]))
    if L[i]['kap']<L[0]['kap']*1.02:
        c+=1; x=np.array([r['kap'] for r in L]); y=np.array([r['ratio'] for r in L]); m=x<=x[0]*1.12
        if m.sum()<3: m=np.arange(len(x))<4
        p1=np.polyfit(x[m],y[m],1); m2=x<=x[0]*1.35; p2=np.polyfit(x[m2],y[m2],2) if m2.sum()>=5 else [np.nan]*3; J=[abs(r['J2']) for r in L]
        # extremality of the S2: local Kerr string chi = Omega2/sqrt(kappa^2+Omega2^2)
        print('O1=%.3f O2=%.2f coldest kappa=%.3f ratio %.4f; linear to kappa=0: %.3f; quadratic: %.3f; kappa/sqrt(kappa^2+O2^2)=%.2f'%(k+(x[0],y[0],p1[1],p2[2],x[0]/np.hypot(x[0],k[1]))))
print('two-spin lines: %d, still rising at the coldest solution: %d'%(n,c))
