# two-sheeted surface X_pm = S +- s w N ; exact H for the normal pointing into the gap ; tube injectivity
import numpy as np, sympy as sp
u,v,s=sp.symbols('u v s',real=True)
r2=u**2+v**2
S=sp.Matrix([u-u**3/3+u*v**2, -v+v**3/3-v*u**2, u**2-v**2])
N=sp.Matrix([2*u,2*v,r2-1])/(1+r2)
c=(1-r2)/(1+r2)
w=(c+sp.Rational(1,3))**2*(6-4*c+c**2)
def meancurv(X):
    Xu,Xv=X.diff(u),X.diff(v)
    Xuu,Xuv,Xvv=Xu.diff(u),Xu.diff(v),Xv.diff(v)
    return [sp.lambdify((u,v,s),list(m),'numpy',cse=True) for m in (X,Xu,Xv,Xuu,Xuv,Xvv)]
def H_for(fs,uu,vv,ss,sgn):
    X,Xu,Xv,Xuu,Xuv,Xvv=[np.array([np.broadcast_to(np.asarray(t,float),uu.shape) for t in f(uu,vv,ss)]) for f in fs]
    n=np.cross(Xu,Xv,axis=0); n/=np.linalg.norm(n,axis=0)     # ~ +N_S
    nu=-sgn*n                                                   # points into the gap: upper sheet -> -N, lower -> +N
    E=(Xu*Xu).sum(0);F=(Xu*Xv).sum(0);G=(Xv*Xv).sum(0)
    # A(X,Y)=<d nu(X),dX(Y)> = -<nu, X_{ij}>
    e=-(nu*Xuu).sum(0);f=-(nu*Xuv).sum(0);g=-(nu*Xvv).sum(0)
    return (e*G-2*f*F+g*E)/(E*G-F*F), X
fp=meancurv(S+s*w*N); fm=meancurv(S-s*w*N)
rr=np.sqrt(np.linspace(0,7/3,400)); pp=np.linspace(0,2*np.pi,361)
R,PH=np.meshgrid(rr,pp,indexing='ij'); U,V=R*np.cos(PH),R*np.sin(PH)
# leading term
C=(1-R**2)/(1+R**2)
P=-18*C**4+100*C**3/3-16*C**2/9-20*C+74/9
lead=4/(1+R**2)**4*P
print('min of L w on the disc:',lead.min(),' at r^2 =',(R**2).flat[lead.argmin()])
for ss in (0.1,0.05,0.02,0.01,0.001):
    Hp,_=H_for(fp,U,V,ss,+1); Hm,_=H_for(fm,U,V,ss,-1)
    print('s=%g  min H upper/s = %.5f  min H lower/s = %.5f ;  on r<=sqrt2: %.5f %.5f ; sup|H/s-Lw| = %.4f'%(ss,Hp.min()/ss,Hm.min()/ss,Hp[R**2<=2].min()/ss,Hm[R**2<=2].min()/ss,max(abs(Hp/ss-lead).max(),abs(Hm/ss-lead).max())))
# sanity check of the sign convention : unit sphere, outward normal -> H=2
th,ph=sp.symbols('th ph')
# tube injectivity: sample pairs, smallest rho = |p-q|^2/(2 |<p-q,N_q>|)
rr=np.sqrt(np.linspace(1e-6,7/3,60)); pp=np.linspace(0,2*np.pi,120,endpoint=False)
R,PH=np.meshgrid(rr,pp,indexing='ij'); U,V=(R*np.cos(PH)).ravel(),(R*np.sin(PH)).ravel()
SS=np.array([U-U**3/3+U*V**2,-V+V**3/3-V*U**2,U**2-V**2]).T
NN=np.array([2*U,2*V,U**2+V**2-1]).T/(1+U**2+V**2)[:,None]
best=(9e9,None)
mind=(9e9,None)
par=np.array([U,V]).T
for i in range(len(U)):
    d=SS-SS[i]; q=(d*d).sum(1); a=2*abs((d*NN).sum(1))
    with np.errstate(divide='ignore',invalid='ignore'): t=np.where(q>1e-14,q/np.maximum(a,1e-300),9e9)
    k=t.argmin()
    if t[k]<best[0]: best=(t[k],(par[i],par[k]))
    far=((par-par[i])**2).sum(1)>1.0
    dd=np.where(far,np.sqrt(q),9e9); k=dd.argmin()
    if dd[k]<mind[0]: mind=(dd[k],(par[i],par[k]))
print('min |p-q|^2/(2|<p-q,N_q>|) over sampled pairs ~ normal tube radius:',best)
print('smallest space distance of points with parameter distance > 1:',mind)
print('--- threshold in s')
rr=np.sqrt(np.linspace(0,7/3,400)); pp=np.linspace(0,2*np.pi,361)
R,PH=np.meshgrid(rr,pp,indexing='ij'); U,V=R*np.cos(PH),R*np.sin(PH)
for ss in (0.002,0.003,0.004,0.005,0.006,0.007,0.008):
    Hp,_=H_for(fp,U,V,ss,+1); Hm,_=H_for(fm,U,V,ss,-1)
    print('s=%g  min H/s upper %.4f lower %.4f'%(ss,Hp.min()/ss,Hm.min()/ss))
