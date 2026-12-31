# stability of the delta=1e-8 values of item 8 under a change of the inner quadrature; first-order slope coefficient c (referee D: .0298, .0435); digits of the A-control
import numpy as np, sys
sys.path.insert(0,'scratch_revE/repro')
import duality_defect as dd
def with_nodes(n,al,th,D,**k):
    g,w=np.polynomial.legendre.leggauss(n); v0=dd.velocity
    dd.velocity=lambda X,d,al,th,C,gl,gw,s1: v0(X,d,al,th,C,g,w,s1)
    try: return [x[4] for x in dd.run(al,th,D,**k)[-1]]
    finally: dd.velocity=v0
mode=sys.argv[1]
if mode=='noise':
    for al in (.05,.1,1/6):
        for th in ((1.,1.),(1.,2.),(1.,-1.)):
            r=[with_nodes(n,al,th,[1e-7,1e-8]) for n in (14,16,20)]
            print(f'alpha={al:.4f} theta={th}: 1e-7',[f'{x[0]:+.3e}' for x in r],' 1e-8',[f'{x[1]:+.3e}' for x in r],' extrapolated 1e-7 value*10^(-2al): %+.3e'%(r[2][0]*10**(-2*al)),flush=True)
else:
    for th in ((1.,1.),(1.,2.)):
        s=.002; p=dd.run(1/6,th,[1e-8],slope=lambda d:s)[-1][0][4]; m=dd.run(1/6,th,[1e-8],slope=lambda d:-s)[-1][0][4]
        c=(p-m)/(2*s); print(th,'c=%.5f'%c,' c*0.02=%.3e'%(c*.02))
        print('   A instead of A^T at 1e-8, more digits: %.6f'%dd.run(1/6,th,[1e-8],'A instead of A^T')[-1][0][4],'  wrong lambda: %.6f'%dd.run(1/6,th,[1e-8],'wrong lambda')[-1][0][4])
