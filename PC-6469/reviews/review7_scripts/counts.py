import json,glob,os,re,numpy as np
D='scratch/review7/solution/data/'
R=json.load(open(D+'rows_rings.json'))['rows']; S=json.load(open(D+'rows_saturns.json'))['rows']
z=lambda r:r['xi2']*min(1,r['S']**(2/3)); E=lambda r:r['delta']+r['J1']+r['J2']
key=lambda r:(round(np.log(r['kap']),4),round(np.log(r['O1']-1),4),round(r['O2'],4))
allr=[dict(r,tag=t,i=i,n=len(q)) for t,q in R.items() for i,r in enumerate(q)]; alls=[dict(r,tag=t,i=i,n=len(q)) for t,q in S.items() for i,r in enumerate(q)]
print('rings in path data (z<.1):',len(allr),'Saturns:',len(alls),'sum',len(allr)+len(alls))
DS=re.compile(r'(S|K|Z)\d{3}[a-px]?$|X(10|07|12|R|L|10r|12r|10s|12s|10t|12t)$')
one=[r for r in allr if z(r)<.01 and not DS.match(r['tag'])]; two=[r for r in allr if z(r)<.01 and DS.match(r['tag'])]; two0=[r for r in two if r['O2']==0]; twop=[r for r in two if r['O2']>0]; sat=[r for r in alls if z(r)<.01]
print('one spin',len(one),len({key(r) for r in one}),'| two spin runs',len(two),'O2=0:',len(two0),'O2>0:',len(twop),len({key(r) for r in twop}),'| Saturns',len(sat),len({key(r) for r in sat}),'O2=0',sum(r['O2']==0 for r in sat),'O2>0',sum(r['O2']>0 for r in sat))
print('total used',len(one)+len(twop)+len(sat),'different',len({key(r) for r in one})+len({key(r) for r in twop})+len({key(r) for r in sat}))
bad=[r for r in allr+alls if z(r)>=.01]; print('0.01<z<0.1:',len(bad),'max ratios: one',max(r['ratio'] for r in allr if not DS.match(r['tag'])),'two',max(r['ratio'] for r in allr if DS.match(r['tag'])),'sat',max(r['ratio'] for r in alls))
# position of the unused ones in their run
def cold_tail(r,rows):
    q=rows[r['tag']]; return all(z(x)>=.01 for x in q[r['i']:])
ct=[r for r in bad if cold_tail(r,S if 'share' in r else R)]; print('unused at the END of their run (all later also z>=.01):',len(ct),'; at start or in the middle:',len(bad)-len(ct))
fam={}
for r in two0: fam.setdefault(r['tag'],0); fam[r['tag']]+=1
print('O2=0 points in two-spin runs',fam)
# E ranges
for lab,q in (('one',one),('two',twop),('sat0',[r for r in sat if r['O2']==0]),('sat+',[r for r in sat if r['O2']>0])):
    m=max(q,key=lambda r:r['ratio']); print(lab,'kap %.3f-%.3f O1 %.4f-%.3f O2max %.2f E %.4g-%.4g'%(min(r['kap'] for r in q),max(r['kap'] for r in q),min(r['O1'] for r in q),max(r['O1'] for r in q),max(r['O2'] for r in q),min(map(E,q)),max(map(E,q))),'max %.4f at (%.3f,%.4f,%.2f) E=%.4g %s'%(m['ratio'],m['kap'],m['O1'],m['O2'],E(m),m['tag']))
# stored solutions in jsonl
n=0; nk=0
used=set(R)|set(S)
for t in sorted(used):
    L=[json.loads(x) for x in open(D+t+'.jsonl')]; n+=len(L)
print('stored solutions in the runs that are on the net:',n)
# coverage ii
q=[r for r in twop if r['kap']>=r['O1']]; print('two spins kap>=O1:',len(q),max(r['ratio'] for r in q),'; one-spin with O1<=kap:',max(r['ratio'] for r in one if r['kap']>=r['O1']))
q=[r for r in sat if r['O2']==0 and r['kap']>=2*r['O1']]; print('Sat kap>=2 O1, O2=0',len(q),max(r['ratio'] for r in q),min(r['m'] for r in q)); q=[r for r in sat if r['O2']>0 and r['O1']<=r['kap']<2*r['O1']]; print('Sat O2>0 O1<=k<2O1',len(q),max(r['ratio'] for r in q),sum(r['m']<0 for r in q),min(r['m'] for r in q)); q=[r for r in sat if r['O2']>0 and r['kap']>=2*r['O1']]; print('Sat O2>0 k>=2O1',len(q))
# z quantiles
zz=np.array([z(r) for r in one+twop+sat]); print('z median %.1e 90%% %.1e'%(np.median(zz),np.quantile(zz,.9)))
# top 50 with O2>0, fraction not fitted by folddbl
top=sorted(twop,key=lambda r:-r['ratio'])[:50]; f=lambda r:r['kap']/r['O1']>.30 and .66<np.hypot(r['kap'],r['O2'])/r['O1']<2.2
print('folddbl: two-spin fitted',sum(map(f,twop)),'left out',sum(not f(r) for r in twop),'of the top 50 left out',sum(not f(r) for r in top))
