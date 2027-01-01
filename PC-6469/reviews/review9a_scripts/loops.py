import json,numpy as np
d='scratch/review9/solution/data/'
z=json.load(open(d+'rows_rings.json')); L=z['loops']; R=z['rows']
print(len(L)); 
print('loops with X10r..X12s:',[l for l in L if any(t in ('X10r','X10s','X10t','X12r','X12s') for t in l[:2])])
# runs that start at O2=0 (spin-up) 
def rng(t):
    q=[json.loads(x) for x in open(d+t+'.jsonl')]; return (round(q[0]['kap'],3),round(q[0]['O1'],3),round(q[0]['O2'],2)),(round(q[-1]['kap'],3),round(q[-1]['O1'],3),round(q[-1]['O2'],2)),len(q)
S=sorted({t for l in L if l[4]!=0 for t in l[:2]})
print('runs in two-spin loops'); 
for t in S: print(t,rng(t),[ (l[1] if l[0]==t else l[0],l[2],l[3],l[4],'%.0e'%l[6]) for l in L if l[4]!=0 and t in l[:2]][:6])
