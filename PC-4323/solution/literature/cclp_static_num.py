"""Numerical version: k^i = d/dr N^i at the horizon of the extremal g=0 CCLP black hole, for both extremal branches."""
import mpmath as mp
mp.mp.dps=40
def met(r,th,a,b,q,m):
    s2,c2=mp.sin(th)**2,mp.cos(th)**2; rho2=r*r+a*a*c2+b*b*s2; f=2*m*rho2-q*q
    nu=[0,b*s2,a*c2]; om=[0,a*s2,b*c2]; dt=[1,0,0]; G=mp.matrix(3,3)
    for i in range(3):
        for j in range(3):
            d=lambda u,v:(u[i]*v[j]+v[i]*u[j])/2
            w=[dt[k]-om[k] for k in range(3)]; t1=[rho2*dt[k]+2*q*nu[k] for k in range(3)]
            G[i,j]=-d(t1,dt)/rho2+2*q*d(nu,om)/rho2+f/rho2**2*d(w,w)
    G[1,1]+=(r*r+a*a)*s2; G[2,2]+=(r*r+b*b)*c2; return G
def N(r,th,a,b,q,m):
    G=met(r,th,a,b,q,m); L=mp.matrix([[G[1,1],G[1,2]],[G[2,1],G[2,2]]]); g=mp.matrix([G[0,1],G[0,2]]); return mp.lu_solve(L,g)
def k(a,b,q,eps,th=mp.mpf('0.7')):
    r0=mp.sqrt(eps*(a*b+q)); m=(a*a+b*b+2*r0**2)/2; d=lambda i:mp.diff(lambda r:N(r,th,a,b,q,m)[i],r0,h=mp.mpf(10)**-12); Dr=((r0**2+a*a)*(r0**2+b*b)+q*q+2*a*b*q)/r0**2-2*m
    return [d(0),d(1)],[v for v in N(r0,th,a,b,q,m)],Dr,m,r0
if __name__=='__main__':
    for eps,a,b,q in ((1,.3,.5,1.2),(1,.3,-.5,1.2),(-1,.3,.5,-1.2),(-1,.3,-.5,-1.2),(1,.3,-.3,1.2),(1,.4,.4,1.),(1,2.,1.5,-.7),(1,.4,0,1.)):
        a,b,q=[mp.mpf(str(v)) for v in (a,b,q)]
        for th in ('0.4','1.1'):
            kk,O,Dr,m,r0=k(a,b,q,eps,mp.mpf(th)); print(eps,a,b,q,'th',th,'k',[mp.nstr(v,12) for v in kk],'Omega',[mp.nstr(-v,10) for v in O],'Dr',mp.nstr(Dr,3),'pred Omega',mp.nstr((a+b)/((a+b)**2+q),10) if eps==1 else '')
