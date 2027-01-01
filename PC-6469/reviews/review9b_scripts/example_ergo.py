import mpmath as mp
mp.mp.dps=40
def run(rp,A,B,x):
    X0=rp**2; M2=(X0+A*A)*(X0+B*B)*(1+X0)/X0; XA=1-A*A; T=(rp*(1+X0)*(1/(X0+A*A)+1/(X0+B*B))-1/rp)/(2*mp.pi)
    det=lambda X:(X-X0)*(X+1+A*A+X0-B*B*(X0+A*A)*(1+X0)/(X0*(X+B*B)))/XA**2
    k2=lambda X,O:1+(1-O*O)*(X+A*A)/XA-M2*(1-A*O)**2/(XA**2*(X+B*B))
    f=lambda O:mp.diff(lambda X:det(X)*k2(X,O),x); c0=f(0);cp=f(1);cm=f(-1); a2=(cp+cm)/2-c0;a1=(cp-cm)/2; d=a1*a1-4*a2*c0
    if d<0: return
    for s in(1,-1):
        O=(-a1+s*mp.sqrt(d))/(2*a2); k=k2(x,O)
        if k>0: kphi=-mp.diff(lambda o:k2(x,o),O)/2; print('r+=%s a=%s b=%s x/x0=%s T=%.4g Omega_c1=%.4f Omega_r=%.5f |K|^2=%.3g sign J_r=%d (M_r-|J_r|)/F_r=%.4g'%(rp,A,B,x/X0,T,A*(1+X0)/(X0+A*A),O,k,mp.sign(kphi),2+(O*kphi-abs(kphi))/k))
for rp in('0.1','0.2','0.3','0.5'):
    for A in('0.3','0.6','0.9'):
        for q in('1.02','1.1','1.3','2'): r=mp.mpf(rp); run(r,mp.mpf(A),mp.mpf(0),r*r*mp.mpf(q))
# infimum of delta over holes with J2=5
b=mp.findroot(lambda b:mp.pi*b**3/(4*(1-b*b)**2)-5,0.83); print('a=0,r->0,J2=5: b=%.5f delta=%.5f'%(b,mp.pi*b*b/2*(3+b)/(4*(1-b*b)*(1+b))))
