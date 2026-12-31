# TWO domains near the outer radii (r2,r3) of a matched triple (C>0): damped least-squares residual floor; lambda fixed at the matched value or free.
# usage: d row N free(0/1) eps...
import sys, numpy as np
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from match_solver import Problem
from firstorder import polish
d,row,N,free=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),bool(int(sys.argv[4]))
w=open(__import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__)))+f'/data/btriples_d{d}.txt').read().split('\n')[row].split(); v=[float(t) for t in polish(d,[w[6],w[7],w[8],w[4]])]
for eps in [float(t) for t in sys.argv[5:]]:
    P=Problem(d,v[1:3],v[3],eps,N,pin=((0,1),),free_lam=free); P.lm(it=80)
    ref=eps**2 if d==3 else eps/abs(np.log(eps)); a=[P.shape(j)-np.eye(N)[0]*v[j+1] for j in range(2)]
    print('d=%d pair r=(%.4f,%.4f) lam %.5f free=%d eps=%-8g N=%d rms start %.2e end %.3e end/ref %.4g steps %d dlam %.2e'%(d,v[1],v[2],v[3],free,eps,N,P.hist[0],P.hist[-1],P.hist[-1]/ref,len(P.hist)-1,P.lam-v[3]),
      '| shape1/ref n=0..: ',' '.join('%.2g'%(t/ref) for t in a[0][:6]),' ... ',' '.join('%.2g'%(t/ref) for t in a[0][-3:]),flush=True)
