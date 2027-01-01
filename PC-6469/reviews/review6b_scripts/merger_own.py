"""own extrapolation of the limit strings to the merger with the Kerr membranes (Sec. 6.6).
Data: limit runs, kappa error<4e-3 (or 2e-3), f integrated by me from df=-Se dkappa/2pi with a PCHIP/spline of Se, anchored at the median of f(direct)-f(int).
Models: f=f_K(r*)-Se_K(r*) x/2pi+C x^p+D x^2, Se=-2pi f' , x=kappa-kappa*>=0, (f_K,Se_K,kappa_K)(r*) exact membrane curve at this Omega2 (both branches).
Variants: D=0 or free, p=4/3,3/2,5/3,7/4 or free, n coldest = 5,7,9,12, first 0/1/2 coldest solutions dropped, weights f:Se = 1:1 or 5:1"""
import json,os,sys,numpy as np,itertools
from scipy.optimize import least_squares
from scipy.interpolate import CubicSpline
pi=np.pi; D=sys.argv[1]
USE={0.:('LT4','Y6','Y1','M3'),.5:('Z05',),1.:('Z10i','Z10h'),1.1:('LT11','Z11'),1.15:('LT115',)}
def mem(r,o,sg):
    if o==0: b=0.
    else:
        d=(1+r*r)**2-4*o*o*r*r
        if d<0: return None
        b=2*o*r*r/((1+r*r)+sg*np.sqrt(d))
    if b>=1: return None
    q=r*r+b*b; X=1-b*b
    return r+r*(1+r*r)/q-1/r,pi*q*(1-r*r)**2/(16*r*r*X),pi**2*q*(1-r*r)/(4*r*X),b,pi*b*(1+r*r)*q*(1-r*r)/(8*r*r*X*X)
def data(o,kmax):
    L=[]
    for t in USE[o]:
        for l in open(os.path.join(D,t+'.jsonl')):
            r=json.loads(l)
            if abs(r['O2']-o)<1e-9 and r['kerr']<kmax: L.append((r['kap'],r['Se'],r['f'],r['kerr'],t,r['J2e']))
    L.sort(); out=[]
    for r in L:                       # solutions closer than .4 % in kappa: keep the more accurate one
        if out and r[0]/out[-1][0]-1<4e-3:
            if r[3]<out[-1][3]: out[-1]=r
        else: out.append(r)
    k=np.array([r[0] for r in out]); S=np.array([r[1] for r in out]); fd=np.array([r[2] for r in out]); s=CubicSpline(k,S).antiderivative(); g=-s(k)/(2*pi); w=1/np.array([r[3]+2e-4 for r in out]); i=np.argsort(fd-g); c=np.cumsum(w[i]); m=(fd-g)[i][np.searchsorted(c,c[-1]/2)]; return k,S,g+m,fd,np.array([r[3] for r in out]),np.array([r[5] for r in out])
def fit(o,k,S,f,p,freeD,wf):
    best=None
    for sg in ((1,-1) if o>1 else (1,)):
        for r0 in np.linspace(.3,.8,8):
            if mem(r0,o,sg) is None: continue
            def res(z):
                m=mem(z[0],o,sg)
                if m is None: return np.full(2*len(k),1e3)
                x=k-m[0]; P=p or z[-1]
                if (x<=0).any(): return np.full(2*len(k),1e2)+np.repeat(np.maximum(-x,0),2)*100
                C=z[1]; E=z[2] if freeD else 0.
                return np.r_[((m[1]-m[2]*x/(2*pi)+C*x**P+E*x*x)/f-1)*wf,(m[2]-2*pi*(C*P*x**(P-1)+2*E*x))/S-1]
            z0=[r0,.1]+([0.] if freeD else [])+([] if p else [1.6]); lo=[.05,-5]+([-10] if freeD else [])+([] if p else [1.15]); hi=[.99,20]+([10] if freeD else [])+([] if p else [1.95])
            try: s=least_squares(res,z0,bounds=(lo,hi),xtol=1e-12,ftol=1e-12,max_nfev=400)
            except Exception: continue
            if best is None or s.cost<best[0]: best=(s.cost,s.x,sg)
    c,z,sg=best; m=mem(z[0],o,sg); return m[0],z[0],2*z[0]/(1+z[0]**2),np.sqrt(2*c/(2*len(k))),(p or z[-1]),sg
if __name__=='__main__':
    for o in USE:
        k,S,f,fd,ke,Je=data(o,4e-3); dd=2*f+k*S/(2*pi)+o*Je; rat=S*dd/(pi*(dd**2-Je**2)); print('\nOmega2=%.2f: %d solutions, coldest kappa %.4f ratio %.4f; f direct/integrated max dev %.1e'%(o,len(k),k[0],rat[0],np.abs(fd/f-1).max()))
        V=[]
        for (km,drop,n,p,fD,wf) in itertools.product((4e-3,2e-3),(0,1,2),(5,7,9,12),(4/3,1.5,5/3,1.75,None),(False,True),(1,5)):
            K,SS,F,_,_,_=data(o,km); 
            if len(K)<drop+n: continue
            if n<=5 and fD and p is None: continue
            try: q=fit(o,K[drop:drop+n],SS[drop:drop+n],F[drop:drop+n],p,fD,wf)
            except Exception as e: continue
            V.append((km,drop,n,p,fD,wf)+q)
        A=np.array([[v[6],v[8],v[9],v[10]] for v in V]); 
        for lab,sel in (('all with rms<3e-3',A[:,2]<3e-3),('D=0, rms<3e-3',np.array([not v[4] for v in V])&(A[:,2]<3e-3)),('D free, rms<3e-3',np.array([v[4] for v in V])&(A[:,2]<3e-3)),('free p, rms<3e-3',np.array([v[3] is None for v in V])&(A[:,2]<3e-3)),('rms<1e-3',A[:,2]<1e-3)):
            B=A[sel]
            if len(B): print('   %-20s n=%3d kappa* %.3f-%.3f (16-84%%: %.3f-%.3f)  S/S* %.3f-%.3f (median %.3f, 16-84%%: %.3f-%.3f)  p %.2f-%.2f'%(lab,len(B),B[:,0].min(),B[:,0].max(),*np.quantile(B[:,0],[.16,.84]),B[:,1].min(),B[:,1].max(),np.median(B[:,1]),*np.quantile(B[:,1],[.16,.84]),B[:,3].min(),B[:,3].max()))
        for p in (4/3,1.5,5/3,1.75):
            s=[v for v in V if v[3]==p and not v[4] and v[1]==0 and v[2] in(7,9) and v[5]==1 and v[0]==4e-3]; print('      p=%.2f D=0:'%p,' '.join('n=%d k*=%.3f r=%.3f (branch %+d) %.3f rms %.1e'%(v[2],v[6],v[7],v[11],v[8],v[9]) for v in s))
