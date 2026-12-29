# item 4: int_{B_R''}|grad min(rb,2L)|^2 = boundary term; rb=Re(Z+r0^2/Z), Neumann on |Z|=r0 (sigma), 0 on the axis
import numpy as np
r0=1.0
def rb(r,t): return (r+r0**2/r)*np.sin(t)
def rb_r(r,t): return (1-r0**2/r**2)*np.sin(t)
def rb_t(r,t): return (r+r0**2/r)*np.cos(t)
def mid(a,b,n): h=(b-a)/n; return a+h*(np.arange(n)+.5),h
for Rpp,L in [(5.,1.5),(5.,0.8),(9.,3.),(5.,10.)]:
    r,hr=mid(r0,Rpp,4000); t,ht=mid(0,np.pi,4000)
    Rr,Tt=np.meshgrid(r,t,indexing='ij')
    m=rb(Rr,Tt)<2*L
    dens=(rb_r(Rr,Tt)**2+rb_t(Rr,Tt)**2/Rr**2)*Rr
    lhs=(dens*m).sum()*hr*ht
    rhs=(np.minimum(rb(Rpp,t),2*L)*rb_r(Rpp,t)*Rpp).sum()*ht
    # cut-off version: -int min * chi' * rb_r * r dr dt for chi linear on [Rpp-eps,Rpp]
    out=[]
    for eps in (1.,.1,.01):
        s,hs=mid(Rpp-eps,Rpp,400); S,T2=np.meshgrid(s,t,indexing='ij')
        out.append(((np.minimum(rb(S,T2),2*L)*rb_r(S,T2)*S)/eps).sum()*hs*ht)
    print(Rpp,L,'lhs %.5f rhs %.5f'%(lhs,rhs),'cutoff eps=1,.1,.01:',['%.5f'%x for x in out], 'bound 2L*int|grad|:', '%.3f'%(2*L*(np.hypot(rb_r(Rpp,t),rb_t(Rpp,t)/Rpp)*Rpp).sum()*ht))
