# (2.4),(2.5) in the smooth family, including the regime d << rho (|e| large): sup |hdot_i/z^2-E_i| / rho^2 must stay bounded
import sys; sys.argv=['x']
exec(open('reviews/scratch_A/s8_smooth.py').read().split("if __name__=='__main__':")[0])
from multiprocessing import Pool
z00=np.array([-0.064453125,0,0.515625,0,-0.05419921875,0,0.21875,0,0,-3.4375,0,0,-0.5,-0.015625,0])
W=np.array(w)
def rho_of(z): return np.sum(np.abs(z[:12])**(1.0/W))     # scaled by d
def job(seed):
    rng=np.random.default_rng(seed); out=[]
    dv=10**rng.uniform(-4,-2); 
    ed=rng.normal(size=3); ed/=np.linalg.norm(ed); top=10**rng.uniform(0,np.log10(0.12/dv)-0.3)
    z=z00.copy(); 
    # continuation in e
    e=np.zeros(3); s=0.0; step=0.2
    zold=z
    while s<top:
        s2=min(top,s+step); zn,res=solve15(dv,s2*ed,z)
        if not np.isfinite(res) or res>1e-7*(1+s2**5) or rho_of(zn)*dv>0.25:
            step/=2
            if step<1e-3: break
            continue
        z=zn; s=s2; step=min(step*1.5,0.25*(1+s))
    e=s*ed; rh=rho_of(z)
    a=z[:12]; xp,yp,sl=z[12:]
    ein=invariants(dv,a,xp,yp,sl)
    # S from e
    X=np.concatenate([np.linspace(-1.5*rh,1.5*rh,400),np.linspace(-0.9,1.9,201)]); X=X[(np.abs(X)>1e-2)&(np.abs(X-1)>1e-2)]
    devs=[]
    for i in range(3):
        Z=X*(X-1); P,Q=gfield(X,c0[i]*Z,dv,a,xp,yp,sl)
        q=(Q-c0[i]*(2*X-1)*P)/Z**2
        devs.append(np.max(np.abs(q-ein[i])))
    p2,q2=second((xp,yp),dv,a,sl); Gpp=np.array([p2[2]/2,-p2[1],p2[0]/2]);Spp=np.array([q2[2]/2,-q2[1],q2[0]/2])
    p2q,q2q=second((xp+1,yp+sl),dv,a,sl); Gqq=np.array([p2q[2]/2,p2q[1],p2q[0]/2]);Sqq=np.array([q2q[2]/2,q2q[1],q2q[0]/2])
    npd=np.max(np.abs(np.polyval(Spp,c0)+c0*np.polyval(Gpp,c0)-ein)); nqd=np.max(np.abs(np.polyval(Sqq,c0)-c0*np.polyval(Gqq,c0)-ein))
    # |s| in the scaled variable: S(c_i)=e_i-c_iG(c_i)
    Sv=ein-c0*np.polyval(Gp0,c0); sabs=np.max(np.abs(np.polyfit(c0,Sv,2)))
    return dv,s,rh,rh*dv,np.max(devs)/(rh**2*dv),rh/(1+sabs),np.max(np.abs(ein-e))/(1+s),npd/(rh**2*dv),nqd/(rh**2*dv)
if __name__=='__main__':
    with Pool(80) as p: R=np.array(p.map(job,range(240),chunksize=1))
    print('      d       |e|      rho/d     rho     sup|dev|/rho^2   rho/(d+|s|)   check')
    for r in R[np.argsort(R[:,3])][::12]: print('%.2e  %.2e  %.2e  %.2e   %.3f          %.3f      %.1e'%tuple(r[:7]))
    print('max of sup|hdot_i/z^2-E_i|/rho^2 : %.3f ; range of rho/(d+|s|): %.3f .. %.3f ; range of rho/d %.2f .. %.1f'%(R[:,4].max(),R[:,5].min(),R[:,5].max(),R[:,2].min(),R[:,2].max()))
    print('max |n_p(c_i)-E_i|/rho^2 = %.3f , max |n_q(c_i)-E_i|/rho^2 = %.3f'%(R[:,7].max(),R[:,8].max()))
