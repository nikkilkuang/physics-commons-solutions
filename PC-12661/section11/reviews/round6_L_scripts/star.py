# amplitude t* for which a critical point of rho_bar lies ON r=R (handle surface, n=300, N=1)
from ring import *
al=0.9; H=Handle(1.0*np.exp(1j*al),0.5-0.05j,0.2,0.09,np.exp(2j*al),Md=30); H.solve()
R0=1.012*H.rc; R=4.1*R0; Mc=36
def pos(t,n=300):
    E=Ext(H,Ring(R0,R,n,t,5,700),Mc); k,z,mn=E.crit(); w=min(z,key=lambda w:abs(abs(w)-R)); return abs(w)/R-1,w,k,mn
a,b=0.66,0.72; fa=pos(a)[0]; fb=pos(b)[0]
for _ in range(3):
    c=a-fa*(b-a)/(fb-fa); q=pos(c); 
    if q[0]*fa>0: a,fa=c,q[0]
    else: b,fb=c,q[0]
    if abs(q[0])<1e-7: break
print("t* = %.6f: r/R-1 = %.1e, angle %.4f, min |dZbar^e/dZ| on r=R: %.1e"%(c,q[0],np.angle(q[1]),q[3]))
