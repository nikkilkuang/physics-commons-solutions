import sys; sys.path.insert(0,'./src'); from ana import read; import numpy as np
U=lambda n:(n*n-1)/12
def val(f,L,ev,z):
    d,c,a=read(f); c=list(c); x=a[:,:,c.index('w2')]; k=max(1,int(round(2.5*L**z/ev))); n=len(x)//k; b=x[:n*k].reshape(n,k,-1).mean(1).ravel(); return b.mean(),b.std(ddof=1)/len(b)**.5
for nz,nm,v,sc in ((0,'16 levels',U(16),16),(1,'32 levels',U(32),32),(2,'64 levels',U(64),64),(3,'sum of two, 16 levels each',2*U(16),16)):
    try: o=[val(('./data/dp6/d6mdp0_L%d_b0.bin'%L if nz==0 else f'./data/dp6/test_n{nz}_L{L}.bin'),L,e,11/6) for L,e in ((8,13),(12,27),(16,46))]
    except Exception as x: print(nz,'failed',repr(x)); continue
    g=[(o[i+1][0]-o[i][0],np.hypot(o[i][1],o[i+1][1])) for i in (0,1)]
    print(f'd=6 {nm}: w2 minus variance of the last energy, in units of (width of the distribution)^2 x 1000: '+' '.join('%.3f(%.3f)'%((a-v)/sc**2*1e3,e/sc**2*1e3) for a,e in o)+'; growth 8->12 %.3f(%.3f), 12->16 %.3f(%.3f)'%tuple(t/sc**2*1e3 for p in g for t in p))
for nz,v,sc in ((0,U(16),16),(1,U(32),32),(2,U(64),64),(3,2*U(16),16)):
    try: a,e=val(f'./data/dp6/test5_n{nz}_L8.bin',8,12,1.8); print(f'd=5 L=8 noise {nz}: %.3f(%.3f)'%((a-v)/sc**2*1e3,e/sc**2*1e3))
    except Exception as x: print('d=5',nz,'failed',repr(x))
