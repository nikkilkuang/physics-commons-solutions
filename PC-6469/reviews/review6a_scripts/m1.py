import json,numpy as np
S=json.load(open('scratch/review6/solution/data/rows_saturns.json')); R=S['rows'] if 'rows' in S else S
s=[r for t in R for r in R[t]]; print(len(s),'saturn rows (all, before dropping)')
# same cut as the text
g=[r for r in s if r['kerr']<1e-3 and r['xi2']*min(1,r['S']**(1/3))**2<.01]
print('after kerr,z cut',len(g))
def rep(n,L): print(n,len(L),'max ratio %.4f'%max(r['ratio'] for r in L),'min m %.4f'%min(r['m'] for r in L),'neg m',sum(r['m']<0 for r in L))
rep('k>=2O1',[r for r in g if r['kap']>=2*r['O1']])
L=[r for r in g if r['O2']>0 and r['O1']<=r['kap']<2*r['O1']]; rep('O2>0, O1<=k<2O1',L); w=min(L,key=lambda r:r['m']); print({k:w[k] for k in ('kap','O1','O2','m','ratio')})
print('O2=0:',sum(r['O2']==0 for r in g),'O2>0:',sum(r['O2']>0 for r in g))
W=json.load(open('scratch/review6/solution/data/rows_rings.json'))['rows']; q=[r for t in W for r in W[t]]
g=[r for r in q if r['kerr']<1e-3 and r['xi2']*min(1,r['S']**(1/3))**2<.01]; print('rings after kerr,z cut',len(g),'of',len(q)); a=[r for r in g if r['O2']==0]; rep('one spin k>=2O1',[r for r in a if r['kap']>=2*r['O1']])
b=[r for r in g if r['O2']>0]; print('two spins',len(b)); rep('k>=O1',[r for r in b if r['kap']>=r['O1']])
b.sort(key=lambda r:-r['ratio']); print('largest two-spin ratios:',[(round(r['ratio'],4),round(r['kap'],3),round(r['O1'],4),round(r['O2'],3),'%.1e'%r['kerr']) for r in b[:12]])
# cold side: how far below the fold do one-spin solutions reach at large E?
for lo,hi in ((150,250),(250,400)):
    c=[r for r in a if lo<r['Phi']+r['kap']*r['S']/(2*np.pi)+r['O1']*r['J1']<hi]; x=sorted(r['kap']/r['O1'] for r in c); print('one spin, E in',lo,hi,': n=%d, smallest kappa/O1: '%len(c),[round(v,3) for v in x[:5]])
