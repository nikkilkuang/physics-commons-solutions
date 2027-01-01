"""Statements 'all / at most / none' and numbers of Secs. 0, 6.2-6.5 tested on the raw .jsonl files, with my own reading of the cut and my own S*_K."""
import json,numpy as np,os,collections,glob
from sstar_own import sstar
pi=np.pi; D='scratch/review5/solution/data/'
rows={n:json.load(open(D+'rows_%s.json'%n))['rows'] for n in ('rings','saturns')}
A=[dict(r,tag=t,fam='sat' if n=='saturns' else 'ring') for n in rows for t in rows[n] for r in rows[n][t]]
for r in A: r['E']=r['delta']+r['J1']+r['J2']
s0=[r for r in A if r['fam']=='ring' and r['O2']==0]; s2=[r for r in A if r['fam']=='ring' and r['O2']>0]; t0=[r for r in A if r['fam']=='sat' and r['O2']==0]; t2=[r for r in A if r['fam']=='sat' and r['O2']>0]
S0=[r for r in s0]; import re
ds=lambda t:re.fullmatch(r'(S|K|Z)\d{3}[a-kx]?|X(10|07|12|R|L|10r|12r|10s|12s|10t|12t)',t)
single=[r for r in A if r['fam']=='ring' and not ds(r['tag'])]; double=[r for r in A if r['fam']=='ring' and ds(r['tag'])]
dist=lambda L:len({(round(np.log(r['kap']),4),round(np.log(r['O1']-1),4),round(r['O2'],4)) for r in L})
for n,L in (('single runs',single),('double runs',double),('double runs, O2>0',[r for r in double if r['O2']>0]),('ring O2=0',s0),('ring O2>0',s2),('sat O2=0',t0),('sat O2>0',t2),('sat',t0+t2)):
    m=max(L,key=lambda r:r['ratio']); print('%-18s n %4d distinct %4d kap %.3f..%.3f O1 %.4f..%.4f O2 %.3f..%.3f E %.4g..%.4g max ratio %.4f at (%.4f,%.4f,%.3f) E %.4g max kerr %.1e max z %.2g min Phi %.2g'%(n,len(L),dist(L),min(r['kap'] for r in L),max(r['kap'] for r in L),min(r['O1'] for r in L),max(r['O1'] for r in L),min(r['O2'] for r in L),max(r['O2'] for r in L),min(r['E'] for r in L),max(r['E'] for r in L),m['ratio'],m['kap'],m['O1'],m['O2'],m['E'],max(r['kerr'] for r in L),max(r['xi2']*min(1,r['S']**(2/3)) for r in L),min(r['Phi'] for r in L)))
print('total rows',len(A),' stated 682+1481+225+164=%d'%(682+1481+225+164))
z=np.array([r['xi2']*min(1,r['S']**(2/3)) for r in A]); ax=[max(r['axes']) for r in A if 'axes' in r]; print('z median %.1e, 90%% %.1e; rows without stored axes: %d of %d; median axes (stored) %.1e max %.1e'%(np.median(z),np.quantile(z,.9),sum('axes' not in r for r in A),len(A),np.median(ax),max(ax)))
c=collections.Counter(r['tag'] for r in A if 'axes' not in r); print('   tags without axes:',dict(c))
# stored solutions in the files of the used tags
n=0
for nme in rows:
    for t in rows[nme]: n+=sum(1 for _ in open(D+t+'.jsonl'))
print('records in the files of the used tags:',n,' files in data:',len(glob.glob(D+'*.jsonl')),' records in all files',sum(sum(1 for _ in open(f)) for f in glob.glob(D+'*.jsonl')))
# J1>=2.8 Jhat(delta)
from scipy.optimize import brentq
def Jhat(d): k=8*d/pi; a=(-(3+k)+np.sqrt((3+k)**2+4*k))/2; return pi*a*a/(4*(1-a)**2)
q=np.array([r['J1']/Jhat(r['delta']) for r in s0]); print('singly spinning: min J1/Jhat(delta) = %.3f'%q.min(), ' at',[(s0[i]['kap'],s0[i]['O1']) for i in [q.argmin()]])
q=np.array([r['J1']/Jhat(r['delta']) for r in A]); print('all: min J1/Jhat %.3f'%q.min(),' min Phi %.3g, min O1 %.4f'%(min(r['Phi'] for r in A),min(r['O1'] for r in A)))
# (ii) kappa>=2 O1
def m4(r):
    d=r['delta']; T=r['kap']/(2*pi); W=d-T*r['S']
    if r['kap']>=2: a=((r['kap']-np.sqrt(r['kap']**2-4))/2)**2; return W-pi/8*a
    return W-(1/pi-T)*r['S']-pi/8
for n,L,f in (('single, kap>=2 O1',s0,2.),('double kap>=O1',s2,1.),('single kap>=O1',s0,1.),('sat kap>=2O1',t0+t2,2.),('sat O2=0 kap>=2O1',t0,2.)):
    M=[r for r in L if r['kap']>=f*r['O1']]; u=max(M,key=lambda r:r['ratio']); print('%-20s n %d max ratio %.4f at (%.3f,%.4f,%.2f); min margin m %.4f; margins<=0: %d'%(n,len(M),u['ratio'],u['kap'],u['O1'],u['O2'],min(m4(r) for r in M),sum(m4(r)<=0 for r in M)))
json.dump([dict(tag=r['tag'],fam=r['fam'],kap=r['kap'],O1=r['O1'],O2=r['O2'],S=r['S'],J1=r['J1'],J2=r['J2'],E=r['E'],Phi=r['Phi'],ratio=r['ratio'],Sst=r['Sst'],kerr=r['kerr'],xi2=r['xi2'],axes=r.get('axes')) for r in A],open('reviews/review5b_scripts/allrows.json','w'))
