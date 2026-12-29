import numpy as np, importlib.util, sys
sys.dont_write_bytecode=True
spec=importlib.util.spec_from_file_location('e','/tmp/refB/ext_ring_lin.py'); e=importlib.util.module_from_spec(spec); spec.loader.exec_module(e)
R0,R,tau=1.1,5.0,4.0
flat=lambda r,th:0*r*th
for m in [2,4,10,20,40,80]:
    d=e.solve(m,R0,R,tau,flat)
    s=d['s']; c=np.exp(np.mean(s[-1]-d['U'][-1]))
    Rp=R*(1+1/m); 
    # interpolate at r=R_+
    k=np.searchsorted(s,np.log(Rp)); w=(np.log(Rp)-s[k-1])/(s[k]-s[k-1])
    U=(1-w)*d['U'][k-1]+w*d['U'][k]; V=(1-w)*d['V'][k-1]+w*d['V'][k]
    Z=Rp*np.exp(1j*d['phi']); lhs=abs(c*np.exp(U+1j*V)-Z).max(); rhs=R/np.sqrt(m)
    num=Rp-R/np.sqrt(m); L=np.log(num/c) if num>0 else float('nan')
    # d['LB'] = (1/2pi) * full-circle integral up to R_+
    iR=np.argmin(abs(s-np.log(R)))
    mx=np.exp(d['U'][iR].max()); bound=np.exp(max(L,0))*(Rp+R/np.sqrt(m))/num if num>0 else float('nan')
    print('m=%3d c=%.5f  (B3.1) %.2e <= %.2e %s ; (B3.2) L=%.4f <= %.4f %s ; max|Ups|(R)=%.4f <= %.4f %s'%(m,c,lhs,rhs,lhs<=rhs,L,d['LB'],not(L>d['LB']),mx,bound,not(mx>bound)))
