import numpy as np,itertools,sys
# Fisher forecast for alpha from v(L)=v0+a L^-x (1+b1 L^-x + b2 L^-2 + b3 L^-2x), x=2-2al, priors on b's; noise sigma_v^2 = c2 L^(d+2al-z)/N
def go(D,al,a,c2,rate,mins,Ls,pri,b=(2.,0.,0.),extra=None,nm=2):
    x=2-2*al; z=2-al; Ls=np.array(Ls,float)
    def jac(L):
        y=L**-x; f=1+b[0]*y+b[1]*L**-2.+b[2]*y*y; dfdx=-np.log(L)*(b[0]*y+2*b[2]*y*y); dv=a*(-np.log(L)*y*f+y*dfdx) # d/dx
        return np.array([-2*dv,np.ones_like(L),y*f,a*y*y,a*y*L**-2.,a*y**3])
    J=jac(Ls); 
    def err(w):
        N=w*mins*60*rate; F=np.zeros((1+5*nm,1+5*nm))
        for m in range(nm):
            ix=[0]+list(range(1+5*m,6+5*m)); s2=c2*Ls**(D+2*al-z)/np.maximum(N/nm,1e-9); Fm=(J/s2)@J.T
            if extra is not None:
                Le,se=extra; Je=jac(np.array(Le,float)); Fm+=(Je/np.array(se)**2)@Je.T
            Fm[3:,3:]+=np.diag(1/np.array(pri)**2); F[np.ix_(ix,ix)]+=Fm
        return np.sqrt(np.linalg.inv(F)[0,0])
    w=np.ones(len(Ls))/len(Ls); best=err(w)
    rng=np.random.default_rng(0)
    for it in range(3000):
        q=w*np.exp(rng.normal(0,.3,len(w))); q/=q.sum(); e=err(q)
        if e<best: best,w=e,q
    return best,w
R=1.0e11
for D,al,a,c2,ex in ((4,.245,.10,.02,([48,64,96,128],[3e-6,3e-6,3e-6,3e-6])),(5,.2,.093,.0187,([32,48,64],[4e-6,4e-6,4e-6])),(6,.167,.09,.018,([24,32,48],[6e-6,6e-6,6e-6]))):
    for mins in (10,30,60):
        for pri in ((5,5,10),(2,2,5),(100,.01,.01)):
            Ls=[6,8,10,12,14,16,20,24,32] if D<6 else [6,8,10,12,14,16,20,24]
            e,w=go(D,al,a,c2,R,mins,Ls,pri,extra=ex); print(f'd={D} {mins} min, priors {pri}: sigma(alpha)={e:.4f} allocation '+' '.join(f'{L}:{x:.2f}' for L,x in zip(Ls,w) if x>.02))
