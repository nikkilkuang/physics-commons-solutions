import sys,traceback; sys.path.insert(0,'reviews/repro/scratch/own')
from own_tprime import *
def tr(a):
    d,eps=a; beta=np.load('reviews/repro/scratch/ptmp/T_beta_%g.npy'%d)+dbeta(eps); g=parab(eps); V={}; out=[str(a)]
    for (i,j),(n0,n1) in (((0,1),('M',"I'")),((0,2),('S1','S2')),((1,2),('I',"M'"))):
        r=np.sort(np.roots([g[i][k]-g[j][k] for k in (2,1,0)]).real)
        for n,x in zip((n0,n1),r): V[n]=(x,g[i][0]+g[i][1]*x+g[i][2]*x*x)
    J=None
    try:
        for it in range(6):
            F,S=gaps(beta,d,V); out.append('it %d max %.2e'%(it,abs(F).max()))
            if abs(F).max()<3e-12: break
            if it in (0,2): h=1e-6*eps; J=np.array([(gaps(beta+h*e,d,V)[0]-gaps(beta-h*e,d,V)[0])/(2*h) for e in np.eye(15)]).T; out.append('sv %.3g..%.3g'%tuple(np.linalg.svd(J)[1][[0,-1]]))
            beta=beta+np.linalg.lstsq(J,-F,rcond=1e-12)[0]
    except Exception as ex: out.append(repr(ex))
    return ' | '.join(out)
if __name__=='__main__':
    with Pool(9) as p:
        for r in p.map(tr,[(d,e) for d in (0.1,0.05,0.02) for e in (0.04,0.02,0.01)],chunksize=1): print(r)
