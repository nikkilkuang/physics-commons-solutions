# distances from E at all stored turns (walk files of j_neg.py at the point of Sigma).  usage: j_last.py a|b bits walkfile w|w'
import sys,json
import j_model_a as MA, j_model_b as MB
from j_ode import *
m,b,f,which=sys.argv[1],int(sys.argv[2]),sys.argv[3],sys.argv[4]; setprec(b); D=json.load(open(f.replace('_w.json','.json').replace('_v.json','.json'))); M=(MA.ModelA() if m=='a' else MB.ModelB()).field([arb(v).mid() for v in D['q']])
E=dict(M.follow(*separatrix(M.F,M.S['S2'],'u',-1),1,3)); e='IS1' if which=='w' else "S2I'"; T=[(a,arb(y).mid()) for a,y in json.load(open(f))]
d=[MA.mlog(y-E[e]) for i,(a,y) in enumerate(T) if i%6==0]; print(m,which,'-ln distance from E on',e,'at turn 0,1,...:',[round(x,3) for x in d]); print('   ratios of successive differences',[round((z-y)/(y-x),5) for x,y,z in zip(d,d[1:],d[2:])])
