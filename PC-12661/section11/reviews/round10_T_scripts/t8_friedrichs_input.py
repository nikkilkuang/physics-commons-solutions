# A5/B5 on a chart (b) with an input f that is NOT constant on sigma: u free on d=0 (natural condition), A from qbar=q+N^2 df^2, f oscillating along sigma.
# measures: conormal flux A^{dt}u_t+A^{dd}u_d at d=0 (->0), and that u_d != 0 there (oblique), and boundedness of the discrete Hoelder quotient of grad u up to sigma.
import numpy as np
exec(open('/tmp/refT_round10/t4_pole.py').read().split("NN=1.3")[0].replace("(t==0)|(np.isclose(t,1))|(np.isclose(d,1))","(t==0)|(np.isclose(t,1))|(np.isclose(d,1))"))
def mk(k,amp):
    def A(t,d):
        ft=amp*np.cos(k*t)*(1+.3*d); fd=amp*np.sin(k*t)/k*.3-.5
        gtt=1+ft**2; gtd=ft*fd; gdd=1+fd**2; de=np.sqrt(gtt*gdd-gtd**2); return gdd/de,-gtd/de,gtt/de
    return A
for k,amp in ((3,1.),(9,2.)):
    A=mk(k,amp)
    for n in (80,160,320):
        u,h=solve(n,A,lambda t,d: np.sin(np.pi*t/2)*(1+.4*d*d)+.3*d*t)
        i=np.arange(n//5,4*n//5); ut=(u[i+1,0]-u[i-1,0])/(2*h); ud=(-3*u[i,0]+4*u[i,1]-u[i,2])/(2*h); a,b,c=A(i*h,0*i*1.)
        fl=b*ut+c*ud; g1=(u[2:,:]-u[:-2,:])/(2*h); q=np.abs(g1[n//5:4*n//5,1:n//4]-g1[n//5:4*n//5,0:n//4-1]).max()/h
        print('k=%d amp=%.0f n=%d: max|conormal flux at sigma|=%.2e  max|u_d at sigma|=%.3f  max|d_d u_t| near sigma=%.3f'%(k,amp,n,np.abs(fl).max(),np.abs(ud).max(),q))
