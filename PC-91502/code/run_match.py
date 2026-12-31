import sys, numpy as np
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from match_solver import Problem
d=int(sys.argv[1]); radii=[float(t) for t in sys.argv[2].split(',')]; lam=float(sys.argv[3]); N=int(sys.argv[4])
for eps in [float(t) for t in sys.argv[5:]]:
    P=Problem(d,radii,lam,eps,N); P.solve(); print('d=%d eps=%g N=%d'%(d,eps,N),'max|residual|:',' '.join('%.0e'%t for t in P.hist),' sv_min %.1e'%P.sv[-1])
    for j in range(len(radii)): print('   D%d a_n:'%(j+1),np.array2string(P.shape(j)[:7],precision=7,max_line_width=200),flush=True)
