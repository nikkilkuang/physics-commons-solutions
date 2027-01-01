import json,numpy as np,re
src=open('factor.py').read().split("def rows(name)")[0]; g={}; exec(src,g); S_=g['Sstar']; pi=np.pi
D='scratch/review8/solution/data/'
for name,sel in (('rings',[('X12s',0),('K107h',0),('A101r',0)]),('saturns',[('TK112d',0),('TK120b',0),('T107b',0)])):
    d=json.load(open(D+'rows_%s.json'%name))['rows']; Z=[(t,r) for t in d for r in d[t] if r['xi2']*min(1.,r['S']**(2/3))<.01]
    for t,_ in sel:
        r=max((r for u,r in Z if u==t),key=lambda r:r['ratio']); E=r['Phi']+r['kap']/(2*pi)*r['S']+r['O1']*r['J1']+r['O2']*r['J2']
        print(name,t,'k=%.3f O1=%.4f O2=%.2f ratio=%.4f'%(r['kap'],r['O1'],r['O2'],r['ratio']),' S/S* at x*Phi:',' '.join('x=%.2f:%.3f'%(x,r['S']/S_(E+(x-1)*r['Phi'],r['J1'],r['J2'])[0]) for x in (1.,.9,.5,.27,.1,0.)))
