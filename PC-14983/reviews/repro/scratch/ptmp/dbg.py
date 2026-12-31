import sys; sys.path.insert(0,'reviews/repro/scratch/own')
from own_tprime import *
d,eps=0.05,0.02; beta=np.load('reviews/repro/scratch/ptmp/T_beta_%g.npy'%d)+dbeta(eps); g=parab(eps); V={}
for (i,j),(n0,n1) in (((0,1),('M',"I'")),((0,2),('S1','S2')),((1,2),('I',"M'"))):
    r=np.sort(np.roots([g[i][k]-g[j][k] for k in (2,1,0)]).real)
    for n,x in zip((n0,n1),r): V[n]=(x,g[i][0]+g[i][1]*x+g[i][2]*x*x)
print('start vertices',{k:(round(v[0],5),round(v[1],5)) for k,v in V.items()})
F,S=gaps(beta,d,V); print('saddles',{k:(round(v[0],5),round(v[1],5),round(v[4],4),round(v[5],4)) for k,v in S.items()}); print('gaps',F)
h=1e-6*eps
def one(e): return (gaps(beta+h*e,d,V)[0]-gaps(beta-h*e,d,V)[0])/(2*h)
with Pool(8) as p: J=np.array(p.map(one,list(np.eye(15)))).T
print('sing values',np.array2string(np.linalg.svd(J)[1],precision=3))
s=np.linalg.lstsq(J,-F,rcond=1e-12)[0]; print('step',np.array2string(s,precision=3)); F1,S1=gaps(beta+s,d,V); print('gaps after one step',np.array2string(F1,precision=2)); print('linear prediction error at 1% step',np.array2string(gaps(beta+0.01*s,d,V)[0]-0.99*F,precision=2))
