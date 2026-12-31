import sys, numpy as np
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from pair_solver import *
r,R,lam=[float(t) for t in sys.argv[1:4]]; N=int(sys.argv[4])
for eps in [float(t) for t in sys.argv[5:]]:
    x,h,sv=solve([r,R],N,eps,lam); k=2*N; a1=x[k+2*N:k+3*N]; k+=3*N; a2=x[k+2*N:k+3*N]
    print('eps=%g'%eps,'max residual per iteration:',' '.join('%.1e'%t for t in h)); print('  smallest singular values',sv[-4:]); print('  D1 cos-coeffs',np.array2string(a1[:7],precision=8)); print('  D2 cos-coeffs',np.array2string(a2[:7],precision=8),flush=True)
