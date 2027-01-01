# Refined quadrature (theta = pi*u^3, resolves the log singularity at the pole) for the sign of the form at large e2.
# Run with OMP_NUM_THREADS=1. Legendre functions by the stable three-term recursion (normalised).
import numpy as np
def run(e2,m,N,lmax,shift=0.5,Lg=800):
    u,wu=np.polynomial.legendre.leggauss(N); u=(u+1)/2; wu=wu/2
    th=np.pi*u**3; x=np.cos(th); s=np.sin(th); w=wu*3*np.pi*u**2*s
    g=-np.log(np.sin(th/2)**2)/(4*np.pi)-1/(4*np.pi)+1/(4*np.pi*e2)
    Pm,P=np.ones_like(x),x.copy()
    for l in range(1,Lg):
        g+=(2*l+1)/(4*np.pi)*(1/(l*(l+1)+e2)-1/(l*(l+1)))*P
        Pm,P=P,((2*l+1)*x*P-l*Pm)/(l+1)
    p=np.ones_like(x)/np.sqrt(4*np.pi)
    for k in range(1,m+1): p=p*s*np.sqrt((2*k+1)/(2*k))
    Yl={m-1:0*x,m:p}; al=lambda l: np.sqrt((4*l*l-1)/(l*l-m*m))
    for l in range(m+1,lmax+1): Yl[l]=al(l)*(x*Yl[l-1]-(Yl[l-2]/al(l-1) if l-1>m else 0*x))
    ls=list(range(max(1,m),lmax+1)); F0=[];F1=[]
    for l in ls:
        c=np.sqrt((2*l+1)*(l*l-m*m)/(2*l-1)) if l>m else 0.0
        F0.append(m*Yl[l]/s); F1.append((l*x*Yl[l]-c*Yl[l-1])/s)
    F0=np.array(F0);F1=np.array(F1); A=2*np.pi*((F0*(w*g))@F0.T+(F1*(w*g))@F1.T)
    one=2*np.pi*((F0*w)@F0.T+(F1*w)@F1.T); err=np.abs(one-np.diag([l*(l+1) for l in ls])).max()
    b=np.array(ls)+shift; n=np.array(ls)**1.5
    return np.linalg.eigvalsh(A*(b[:,None]+b[None,:])/2/np.outer(n,n))[0],err
for e2 in (1.0,10.0,20.0,40.0,100.0):
    for m in (0,1,2):
        print(f"e2={e2:6.1f} m={m}", " ".join("N=%d,l<=%d: %.3e"%(N,L,run(e2,m,N,L)[0]) for N,L in ((300,12),(600,12),(300,21),(600,21))), "orthogonality error %.0e"%run(e2,m,600,21)[1],flush=True)
