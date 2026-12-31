# local model, own point of Sigma: fate of the other separatrices w_2, w'_2 of I, I' and of the six free separatrices; antisaddles inside the triangles
import time
from j_model_b import *
setprec(200); t0=time.time(); st=json.load(open('b_state.json')); M=ModelB().field([arb(v).mid() for v in st['p']])
W2=M.follow(*separatrix(M.F,M.S['I'],'u',1),1,12); V2=M.follow(*separatrix(M.F,M.S["I'"],'s',-1),-1,12)
print('w_2 :',[a[0] for a in W2]); print("w'_2:",[a[0] for a in V2],' time',round(time.time()-t0,1))
print('w_2 on S2->I\': -ln distance to the separatrix s of I\':',[round(mlog(y-M.sepsec("S2I'",'s')),2) for e,y in W2 if e=="S2I'"])
free=[('M','s',-1),('M','u',-1),('S1','s',-1),('S2','u',1),("M'",'s',1),("M'",'u',1)]
for v,k,d in free:
    r=M.O.go(*separatrix(M.F,M.S[v],k,d),1 if k=='u' else -1,M.sec); print('free separatrix of',v,k,'side',d,'->',r[0],' (x,y)=',round(float(r[3]),2),round(float(r[4]),2))
print('time',round(time.time()-t0,1))
