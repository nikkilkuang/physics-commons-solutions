# at alpha_0 (stored point): distances of w from E on I->S1 and of w' from E on S2->I' at the successive turns
import time,sys
from j_model_a import *
D=json.load(open('solution/code/sp_a.json')); B=int(sys.argv[1]); nt=int(sys.argv[2]); setprec(B); t0=time.time()
M=ModelA().field([arb(v) for v in D['p']]); d=lambda a,b:1 if float(M.xv[b])>float(M.xv[a]) else -1
E=M.follow(*separatrix(M.F,M.S['S2'],'u',-1),1,3); print('E visits',[a[0] for a in E],' E minus incoming separatrix of S1 on I->S1: -ln',mlog(E[2][1]-M.sepsec('IS1','s')))
yE=dict(E)
W=M.follow(*separatrix(M.F,M.S['I'],'u',-1),1,1+6*nt); print('w :',[a[0] for a in W][:14]); print('  -ln distance from E on I->S1:',[round(mlog(y-yE['IS1']),3) for nm,y in W[::6]],' time',round(time.time()-t0,1),flush=True)
V=M.follow(*separatrix(M.F,M.S["I'"],'s',1),-1,1+6*nt); print("w':",[a[0] for a in V][:14]); print("  -ln distance from E on S2->I':",[round(mlog(y-yE["S2I'"]),3) for nm,y in V[::6]],' time',round(time.time()-t0,1),'steps',M.O.steps)
W2=M.follow(*separatrix(M.F,M.S['I'],'u',1),1,12); V2=M.follow(*separatrix(M.F,M.S["I'"],'s',-1),-1,12); print('w_2 :',[a[0] for a in W2]); print("w'_2:",[a[0] for a in V2])
