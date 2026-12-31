# N_d domains, one common exterior field, lambda free: damped least-squares residual floor near matched balls
import sys, numpy as np
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from match_solver import Problem
d=int(sys.argv[1]); v=[float(t) for t in sys.argv[2].split(',')]; N=int(sys.argv[3]); free=len(v)==4
if free:
    from firstorder import polish; v=[float(t) for t in polish(d,v)]
for eps in [float(t) for t in sys.argv[4:]]:
    P=Problem(d,v[:-1],v[-1],eps,N,pin=((0,1),) if free else ((0,0),(0,1)),free_lam=free); P.lm(); amp=max(np.abs(P.shape(j)-np.eye(N)[0]*v[j]).max() for j in range(len(v)-1)); ref=eps**2 if d==3 else eps/abs(np.log(eps))
    print('d=%d domains=%d eps=%-8g N=%d rms start %.2e end %.3e  end/ref %.4f  steps %d  max shape %.2e  dlam %.2e'%(d,len(v)-1,eps,N,P.hist[0],P.hist[-1],P.hist[-1]/ref,len(P.hist)-1,amp,P.lam-v[-1]),flush=True)
