import json,re,sys,os; sys.path.insert(0,'scratch/r6b/copy/solution/code'); os.chdir('scratch/r6b'); from tables6 import *
ring=S1+COLD+DS; sat=SAT+SDS
n=[sum(len(load(t)) for t in have(T)) for T in (ring,sat)]; m=[sum(sum(1 for _ in open(os.path.join(data,t+'.jsonl'))) for t in have(T)) for T in (ring,sat)]
print('load() records (consecutive duplicates merged): rings %d sat %d sum %d; lines in files: %d %d %d'%(*n,sum(n),*m,sum(m)))
R,_=ring_rows(True); T,_=sat_rows(True); print('attached runs',len(R),len(T),'rows',sum(map(len,R.values())),sum(map(len,T.values())))
att=sum(len(load(t)) for t in R)+sum(len(load(t)) for t in T); print('load() records of attached runs',att)
trim=sum(len([r for r in load(t) if r['kap']<=TRIM.get(t,0.)]) for t in R); print('trimmed records',trim,'; attached minus trimmed',att-trim)
W=[dict(r,t=t) for X in (R,T) for t in X for r in X[t]]; G={}
for r in W: G.setdefault((round(r['O1'],3),round(r['O2'],2),'Sc' in r),[]).append(r)
weak=[r for r in W if zof(r)>=ZC]; hot=[]
for r in weak:
    g=G[(round(r['O1'],3),round(r['O2'],2),'Sc' in r)]; c=[q for q in g if zof(q)<ZC and q['kap']<r['kap']*.999]
    if c: hot.append((r['t'],round(r['kap'],3),round(r['O1'],3),round(r['O2'],2),'%.0e'%zof(r),'coldest used %.3f'%min(q['kap'] for q in c)))
print('weak',len(weak),'of them with a colder used solution on the same line',len(hot)); print(hot[:60])
print('runs of the lists that are not attached:',[t for t in have(ring) if t not in R],[t for t in have(sat) if t not in T])
