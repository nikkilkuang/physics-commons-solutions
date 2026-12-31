# Numerical illustration of Theorem 4.1 (floating point, not used in any proof): smallest rms residual of the transmission conditions of N_d axisymmetric
# domains with ONE common exterior field, divided by varpi (eps^2 for d=3, eps/|log eps| for d=2).
#   exact  : damped least squares for the full nonlinear equations (match_solver.Problem.lm)
#   linear : smallest residual of the equations linearized at the concentric balls (one linear least-squares problem, SVD)
# usage: d config N eps[,eps...] [maxit]   config = triple (smallest matched triple) | outer (its two outer radii) | wy (a Wu-Yang pair)
import sys, os, numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from match_solver import Problem
TR={2:((1.659469790743399,4.710069099343288,8.080099970605129),0.2303346246591541),3:((2.480869559570548,5.486841490707620,8.870207458143482),0.3058461555933636)}  # code/cert_existence.py
WY={2:((6.64246350,9.93785250),0.1007254),3:((7.38089361,10.74874066),0.13394733)}
d,cfg,N=int(sys.argv[1]),sys.argv[2],int(sys.argv[3]); it=int(sys.argv[5]) if len(sys.argv)>5 else 200
r,lam=WY[d] if cfg=='wy' else TR[d]; r=r[1:] if cfg=='outer' else r
for eps in [float(t) for t in sys.argv[4].split(',')]:
    ref=eps**2 if d==3 else eps/abs(np.log(eps)); P=Problem(d,r,lam,eps,N,pin=((0,1),))
    F,J=P.FJ(P.x0.copy()); J=J[:,np.where(P.free)[0]]; J=J/np.maximum(np.linalg.norm(J,axis=0),1e-14)
    y=np.linalg.lstsq(J,-F,rcond=1e-14)[0]; lin=np.sqrt(np.mean((F+J@y)**2))
    P.lm(it=it); print('d=%d %-6s N=%d eps=%-7g rms/varpi: exact %.4g (steps %d), linear %.4g'%(d,cfg,N,eps,P.hist[-1]/ref,len(P.hist)-1,lin/ref),flush=True)
