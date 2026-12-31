import sys, numpy as np
sys.dont_write_bytecode=True
import slope_rate as sr
D=[1e-7,1e-8,1e-9]
for al,th in ((.05,(1.,2.)),(.05,(1.,-1.)),(.1,(1.,2.)),(1/6,(1.,1.))):
    for n in (14,16,20):
        g,w=np.polynomial.legendre.leggauss(n); sr.dd.gl,sr.dd.gw=g,w; o,_=sr.defect(al,th,D,lambda d:.3*d**.25); print(f'alpha={al:.3f} th={th} inner nodes {n}:',' '.join(f'{x:+.3e}' for x in o),flush=True)
