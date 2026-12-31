"""Own nonlinear contour-dynamics code for the rescaled strip (gap 1), independent of num. kappa0=1.
v_i(X)=sum_k sg_k th_k int K(X-X',F_i(X)-F_k(X'))(F_k'(X')-F_i'(X))dX', periodised with K(.)-> K+sum_n[K(.+nL)-K(nL,0)] (constant = Galilean shift, common to both fronts).
i=k singular quadrature: subtraction of the exactly known linear operator:  v_ii = L_ii + (v_ii - L_ii)_trapezoid, where the difference integrand
K(s,D)-K(s,0) = O(|s|^(-2al) F'^2) times (F'(X')-F'(X)) is O(|s|^(1-2al)*small^3): negligible error at small amplitude."""
import numpy as np, time, sys
from scipy.special import gamma, kv, zeta
al=1/6; th=(1.0,1.5); sg=(-1,1); b=1.0
L=48.; N=384; h=L/N; X=h*(np.arange(N)-N//2); k=2*np.pi/L*np.fft.fftfreq(N,1/N); kd=k.copy(); kd[N//2]=0
d=(X[:,None]-X[None,:]+L/2)%L-L/2
NI=3
z2=zeta(2*al+2,NI+1)*L**(-2*al-2)
def Kim(x,y):   # images
    o=2*z2*(al*(2*al+1)*x*x-al*y*y)          # leading Taylor term of the tail sum_{|n|>NI}
    for n in range(1,NI+1): o=o+((x+n*L)**2+y*y)**(-al)+((x-n*L)**2+y*y)**(-al)-2*(n*L)**(-2*al)
    return o
Kim0=Kim(d,0*d)
off=~np.eye(N,dtype=bool); K0=np.zeros((N,N)); K0[off]=np.abs(d[off])**(-2*al)
D1=lambda f: np.fft.ifft(1j*kd*np.fft.fft(f)).real
# exact linear self-operator on the periodic line: K_per * f'  with multiplier p(k) (k!=0); the f'(X) int K term: periodic mean of K_per-> regularised constant c0
p=lambda x: 2*gamma(1-2*al)*np.sin(np.pi*al)*np.abs(x)**(2*al-1)
pk=np.zeros(N); pk[1:]=p(k[1:])
# c0 = int_{-L/2}^{L/2} [|s|^(-2al)+Kim(s,0)] ds (finite part); common drift, but needed relative to the i!=k terms -> compute accurately
gl,gw=np.polynomial.legendre.leggauss(40); s_=(gl+1)/2; c0=2*((L/2)**(1-2*al)/(1-2*al))+np.sum(gw/2*L/2*2*Kim(s_*L/2,0*s_))
def rhs(F):
    fp=[D1(F[0]),D1(F[1])]; out=[]
    for i in (0,1):
        tot=0
        for j in (0,1):
            dfp=fp[j][None,:]-fp[i][:,None]; Y=F[i][:,None]-F[j][None,:]
            if i==j:
                lin=np.fft.ifft(pk*np.fft.fft(fp[i])).real-c0*fp[i]
                Kd=np.zeros((N,N)); Kd[off]=(d[off]**2+Y[off]**2)**(-al)-K0[off]
                I=lin+h*((Kd+Kim(d,Y)-Kim0)*dfp).sum(1)
            else:
                I=h*(((d*d+Y*Y)**(-al)+Kim(d,Y))*dfp).sum(1)
            tot=tot+sg[j]*th[j]*I
        out.append(tot)
    return np.array(out)
if __name__=="__main__":
    R=2.0; phi=np.where(np.abs(X)<R,np.exp(1-1/np.maximum(1e-12,1-np.minimum((X/R)**2,1-1e-12))),0.)
    q=lambda x: p(x)*2**(1-(.5-al))/gamma(.5-al)*np.abs(x)**(.5-al)*kv(.5-al,np.abs(x)); a=-np.sqrt(np.pi)*gamma(al-.5)/gamma(al)
    def lin(tau):
        W0=-(k**2)*np.fft.fft(phi)*b; o=np.zeros((2,N),complex)
        for m in range(1,N):
            x=k[m]; A=np.array([[th[0]*p(x),-th[1]*q(x)],[th[0]*q(x),-th[1]*p(x)+(th[0]+th[1])*a]]); w,V=np.linalg.eig(-1j*x*A*tau); o[:,m]=V@(np.exp(w)*np.linalg.solve(V,np.array([0,W0[m]])))
        return np.fft.ifft(o,axis=1).real
    n0=np.sqrt(np.sum(np.fft.ifft(-(k**2)*np.fft.fft(phi)).real**2)*h); print(f"|b phi''|={n0:.4f}; tau grid; columns |W2| nonlinear for each delta, |W2| linear")
    # drift removal: shift speeds of the two flat fronts
    e=1e-6; m=3; F0=np.array([0*X,1+0*X]); sp=[]
    for i in (0,1):
        g=F0.copy(); g[i]+=e*np.cos(k[m]*X); r=(rhs(g)-rhs(F0))[i]/e; sp.append(2*np.mean(r*np.sin(k[m]*X))/k[m])
    drift=.5*(sp[0]+sp[1]); print(f"front phase speeds at k={k[m]:.3f}: {sp[0]:+.4f},{sp[1]:+.4f}  mean drift removed")
    filt=(np.abs(k)<.7*np.abs(k).max())
    def G(F): v=rhs(F); return np.fft.ifft(filt*np.fft.fft(v+drift*np.array([D1(F[0]),D1(F[1])]),axis=1),axis=1).real
    T=14.; dt=0.07; nst=int(round(T/dt)); mark=[0,50,100,150,200]; res={}; t0=time.time()
    for dl in (1e-4,1e-6):
        F=np.array([0*X,1+b*np.sqrt(dl)*phi]); res[dl]=[]
        for n in range(nst+1):
            if n in mark: res[dl].append([np.sqrt(np.sum(np.fft.ifft(-(k**2)*np.fft.fft(F[i]-i)).real**2)*h/dl) for i in (0,1)]+[(F[1]-F[0]).min()])
            k1=G(F);k2=G(F+dt/2*k1);k3=G(F+dt/2*k2);k4=G(F+dt*k3);F=F+dt/6*(k1+2*k2+2*k3+k4)
            if time.time()-t0>95: print("time cap at step",n,"delta",dl); break
    for j,n in enumerate(mark):
        W=lin(n*dt); print(f"  tau={n*dt:5.2f}  "+"   ".join(f"delta={dl:.0e}: |W1|={res[dl][j][0]:8.4f} |W2|={res[dl][j][1]:8.4f} min gap={res[dl][j][2]:.4f}" for dl in res if j<len(res[dl]))+f"   linear: |W1|={np.sqrt(np.sum(W[0]**2)*h):8.4f} |W2|={np.sqrt(np.sum(W[1]**2)*h):8.4f}")
    print(f"{time.time()-t0:.0f}s")
