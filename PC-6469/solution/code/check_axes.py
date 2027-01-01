"""Conical defects on the axes for the earliest runs, whose records carry no entry 'axes': the last solution of each of these runs is stored in data/start/TAG.npz and is measured here.
usage: check_axes.py [--write]      --write: add the entry 'axes' to the record of this solution in data/TAG.jsonl, so that the data cut of phi_net.py acts on it"""
import sys,os,json,warnings; warnings.filterwarnings('ignore'); sys.argv,av=sys.argv[:1],sys.argv[1:]
from tables6 import *
from ringsolve import Ring,axes
from saturnsolve import loadS,axesS
bad=[]; n=0; worst=0.
print('| run | last solution (κ, Ω₁, Ω₂) | records without entry | largest defect |')
for t in [t for t in dict.fromkeys(S1+COLD+DS+SAT+SDS) if os.path.exists(os.path.join(data,t+'.jsonl'))]:
    fn=os.path.join(data,t+'.jsonl'); L=[json.loads(l) for l in open(fn)]; m=sum('axes' not in r for r in L); st=os.path.join(data,'start',t+'.npz')
    if not m: continue
    if not os.path.exists(st): print('| %s | not stored | %d | – |'%(t,m)); n+=m; continue
    sat=t in SAT+SDS; r=loadS(st) if sat else Ring.load(st); v=[float(x) for x in (axesS(r) if sat else axes(r))]; i=min(range(len(L)),key=lambda i:abs(np.log(L[i]['kap']/float(r.kap)))+abs(np.log((L[i]['O1']-1)/(float(r.O1)-1)))+abs(L[i]['O2']-float(r.O2))); q=L[i]; same=abs(q['kap']/float(r.kap)-1)+abs(q['O1']/float(r.O1)-1)<1e-6
    print('| %s | (%.3f, %.4f, %.2f)%s | %d | %.1e%s |'%(t,float(r.kap),float(r.O1),float(r.O2),'' if same else ' (not in the table)',m,max(v),' > %.0e'%AXC if max(v)>AXC else '')); n+=m; worst=max(worst,max(v) if max(v)<AXC else 0)
    if '--write' in av and same and 'axes' not in q: q['axes']=v; open(fn,'w').write(''.join(json.dumps(x)+'\n' for x in L))
print('%d records without entry; largest defect of the last solutions that pass the cut %.1e'%(n,worst))
