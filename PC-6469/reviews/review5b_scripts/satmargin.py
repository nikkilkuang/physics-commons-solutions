"""Sec. 6.5 coverage (ii): margin of Lemma 4 for Saturns with kappa>=2 O1 (text) and for the mixed selection used in sec6_numbers.py."""
import json,numpy as np
D='scratch/review5/solution/data/'; pi=np.pi
A=[dict(r,tag=t) for t,L in json.load(open(D+'rows_saturns.json'))['rows'].items() for r in L]
def m4(r):
    d=r['delta']; T=r['kap']/(2*pi); W=d-T*r['S']
    if r['kap']>=2: a=((r['kap']-np.sqrt(r['kap']**2-4))/2)**2; return W-pi/8*a
    return W-(1/pi-T)*r['S']-pi/8
t0=[r for r in A if r['O2']==0]; t2=[r for r in A if r['O2']>0]
for n,M in (('kappa>=2O1, O2=0',[r for r in t0 if r['kap']>=2*r['O1']]),('kappa>=2O1, O2>0',[r for r in t2 if r['kap']>=2*r['O1']]),('kappa>=O1, O2>0',[r for r in t2 if r['kap']>=r['O1']])):
    m=np.array([m4(r) for r in M]); q=[r['ratio'] for r in M]; i=int(np.argmax(q)); print('%-18s n=%d (distinct %d) max ratio %.4f at (%.3f,%.4f,%.2f) margin min %.4f, negative %d'%(n,len(M),len({(round(r['kap'],4),round(r['O1'],5),r['O2']) for r in M}),q[i],M[i]['kap'],M[i]['O1'],M[i]['O2'],m.min(),(m<0).sum()))
M=[r for r in t0 if r['kap']>=2*r['O1']]+[r for r in t2 if r['kap']>=r['O1']]; m=np.array([m4(r) for r in M]); print('mixed selection of sec6_numbers: n=%d, max ratio %.4f, min margin %.4f, negative margins %d'%(len(M),max(r['ratio'] for r in M),m.min(),(m<0).sum())); 
for r,x in sorted(zip(M,m),key=lambda p:p[1])[:12]: print('   (%.4f,%.4f,%.2f) %s m=%.4f ratio %.4f'%(r['kap'],r['O1'],r['O2'],r['tag'],x,r['ratio']))
