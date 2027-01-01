import json,re,numpy as np
D='scratch/review7/solution/data/'
z=lambda r:r['xi2']*min(1,r['S']**(2/3))
R=json.load(open(D+'rows_rings.json')); S=json.load(open(D+'rows_saturns.json'))
for name,d in (('rings',R),('saturns',S)):
    l=d['loops']; rows=d['rows']
    for lab,c in (('O2=0',lambda q:q[4]==0),('O2!=0',lambda q:q[4]!=0)):
        v=[q for q in l if c(q)]
        if not v: continue
        a=np.array([abs(q[-1]) for q in v]); print(name,lab,len(v),'median %.2e 95%% %.2e max %.2e'%(np.median(a),np.quantile(a,.95),a.max()),max(v,key=lambda q:abs(q[-1])))
    inl={}
    for q in l:
        for t in q[:2]: inl.setdefault(t,[]).append((round(q[2],3),round(q[3],4),round(q[4],3)))
    # for every run: is it in a loop? coldest loop kappa on each run
    G={}
    for t,q in rows.items():
        for r in q:
            if z(r)<.01: G.setdefault((round(r['O1'],2 if name=='rings' else 3),round(r['O2'],2)),{}).setdefault(t,[]).append(r['kap'])
    print(name,'runs not in any loop:')
    for t in rows:
        if t not in inl:
            q=[r for r in rows[t] if z(r)<.01]
            if q: print('   ',t,'n',len(q),'first (%.3f,%.4f,%.3f) last (%.3f,%.4f,%.3f)'%(q[0]['kap'],q[0]['O1'],q[0]['O2'],q[-1]['kap'],q[-1]['O1'],q[-1]['O2']),'max ratio %.4f'%max(r['ratio'] for r in q))
    print(name,'loop closing points at small Omega1 or cold:')
    for q in sorted(l,key=lambda q:(q[4],q[3],q[2])):
        if name=='saturns' or (q[3]<1.11 and (q[4]>1.05 or q[2]<1.0) ): print('   ',q[0],q[1],'kap %.3f O1 %.4f O2 %.3f'%(q[2],q[3],q[4]),'defect %.1e'%q[-1])
