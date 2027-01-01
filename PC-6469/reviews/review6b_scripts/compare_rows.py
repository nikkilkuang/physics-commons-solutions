import json,sys,numpy as np,re
own=json.load(open(sys.argv[1])); st=json.load(open(sys.argv[2])); R=st['rows']
print('stored rows: runs',len(R),'rows',sum(len(v) for v in R.values()),' own: runs',len(own),'rows',sum(len(v) for v in own.values()))
zof=lambda r:r['xi2']*min(1,r['S']**(2/3))
print('stored rows with z<.01:',sum(zof(r)<.01 for v in R.values() for r in v),' own:',sum(r['z']<.01 for v in own.values() for r in v))
d=[]; miss=[]
for t in R:
    if t not in own: miss.append((t,len(R[t]))); continue
    o={(round(r['kap'],9),round(r['O1'],9),round(r['O2'],9),round(r['S'],9)):r for r in own[t]}
    for r in R[t]:
        q=o.get((round(r['kap'],9),round(r['O1'],9),round(r['O2'],9),round(r['S'],9)))
        if q is None: miss.append((t,r['kap'],r['O1'],r['O2'])); continue
        E=r['delta']+r['J1']+abs(r['J2']); d.append((q['ratio']/r['ratio']-1,q['E']/E-1,q['Phi']/r['Phi']-1,q['Sst']/r['Sst']-1,t,r['kap'],r['O1'],r['O2'],r['ratio'],E,zof(r)))
print('missing',miss[:20],len(miss)); extra=[(t,len(own[t]),len(R.get(t,[]))) for t in own if len(own[t])!=len(R.get(t,[]))]; print('runs with different number of rows',extra)
for n,i in (('ratio',0),('E',1),('Phi',2),('S*',3)):
    v=np.array([abs(q[i]) for q in d]); k=int(v.argmax()); print('%-6s rel diff own/stored: median %.1e, 95%% %.1e, max %.1e at'%(n,np.median(v),np.quantile(v,.95),v.max()),d[k][4:])
