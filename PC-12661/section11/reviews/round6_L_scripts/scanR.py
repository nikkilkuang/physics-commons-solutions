from ring import *
al=0.9; H=Handle(1.0*np.exp(1j*al),0.5-0.05j,0.2,0.09,np.exp(2j*al),Md=30); H.solve(); rt=roots(H,n=1500); x1=max(rt,key=abs)
R0=1.012*H.rc; R=float(sys.argv.pop(1))*R0; Mc=int(sys.argv[1])
for a in sys.argv[2:]:
    n,t,L,N=a.split(":"); n=int(n);t=float(t);L=int(L);N=int(N)
    rg=Ring(R0,R,n,t,L,N); E=Ext(H,rg,Mc); k,z,mn=E.crit()
    out=[w for w in z if abs(w)>.985*R]
    m=np.arange(1,Mc+1); s23=np.sum(m*E.b**2)/R**2
    ph=np.linspace(-np.pi/2,np.pi/2,721); q=0
    for r in (1.05,1.1,1.2,1.35,1.5,2,3): q=max(q,np.abs(E.Z(r*R*np.exp(1j*ph))[1]-1).max()*(r*r-1))
    ze=np.abs(E.Z(2*R*np.exp(1j*ph))[0].imag).max()/R
    print("n %d t %.3f L %d N %d Mc %d: averaged pred %.5f, critical points with r>R: %d (half plane), positions/R %s, sum m b_m^2/R^2 %.4f (<=1), (B2.3) %.3f (<=1), |z^e|/R on 2R %.3f"%(n,t,L,N,Mc,abs(x1)/R0*np.exp(-rg.mod),k//2,["%.5f"%(abs(w)/R) for w in out],s23,q,ze),flush=True)
