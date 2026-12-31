# local model, own point of Sigma: distances of w (w') from E at the successive turns.   usage: j_b5.py bits which turns
import sys,time
from j_model_b import *
b=int(sys.argv[1]); which=sys.argv[2]; n=int(sys.argv[3]); setprec(b); t0=time.time(); M=ModelB().field([arb(v).mid() for v in json.load(open('b_state.json'))['p']])
E=dict(M.follow(*separatrix(M.F,M.S['S2'],'u',-1),1,3)); e='IS1' if which=='w' else "S2I'"
print('E',round(time.time()-t0,1),flush=True)
W=M.follow(*(separatrix(M.F,M.S['I'],'u',-1) if which=='w' else separatrix(M.F,M.S["I'"],'s',1)),1 if which=='w' else -1,6*n+1)
cyc=["IS1","S1M","MI","IS2","S2I'","I'I"] if which=='w' else ["S2I'","M'S2","I'M'","S1I'","IS1","I'I"]
print([a[0] for a in W],flush=True)
print(which,'-ln distance from E on',e,':',[round(mlog(y-E[e]),3) for nm,y in W if nm==e],' time',round(time.time()-t0,1))
