"""Exact flat black Saturn (Elvang-Figueras, hep-th/0701035, Secs. 3.3-3.6) in thermal equilibrium T_BH=T_BR, Omega_BH=Omega_BR.
flat(w): the solution with kappa/Omega=w; returns S_r kappa^3, S_c kappa^3, J_r kappa^3 Omega ... in units with kappa=w, Omega=1 (G=1, L eliminated)."""
import numpy as np
from scipy.optimize import least_squares, brentq
pi=np.pi
def ef(k1,k2,k3):
    c=((k1-k2)/np.sqrt(k1*(1-k2)*(1-k3)*(k1-k3))-1)/k2; n=1+k2*c; b=k3*(1-k1)+k1*k2*(1-k2)*(1-k3)*c*c; r=k3-k3*(k1-k2)*c+k1*k2*(1-k3)*c*c
    Oh=n*np.sqrt(k2*k3/(2*k1))*(k3*(1-k1)-k1*(1-k2)*(1-k3)*c)/b; Or=n*np.sqrt(k1*k3/(2*k2))*(k3-k2*(1-k3)*c)/r
    Th=np.sqrt((1-k2)*(1-k3)/(2*(1-k1)))*n*n/(2*pi)*k3*(1-k1)/b; Tr=np.sqrt(k1*(1-k3)*(k1-k3)/(2*k2*(k2-k3)))*n*n/(2*pi)*k3/r
    Sh=pi/2*(1-k1)/Th; Sr=pi/2*(k2-k3)/Tr; Jh=-pi*np.sqrt(k1*k2/(2*k3))*c*b/(k3*n*n); Jr=pi*np.sqrt(k2/(2*k1*k3))*(k3-k2*(k1-k3)*c+k1*k2*(1-k2)*c*c)*r/(k3*n**3)
    M=3*pi/4*(k3*(1-k1+k2)-2*k2*k3*(k1-k2)*c+k2*(k1-k2*k3*(1+k1-k2))*c*c)/(k3*n*n)
    return dict(Oh=Oh,Or=Or,Th=Th,Tr=Tr,Sh=Sh,Sr=Sr,Jh=Jh,Jr=Jr,M=M)
def par(p): u=1/(1+np.exp(-np.asarray(p,float))); k1=u[0]; k2=k1*u[1]; return k1,k2,k2*u[2]
def eq(p,w): q=ef(*par(p)); return [np.log(q['Th']/q['Tr']),np.log(abs(q['Oh']/q['Or'])) if q['Oh']>0 else 5.,np.log(2*pi*q['Tr']/q['Or']/w)]
def flat(w,seeds=60,rng=np.random.default_rng(1)):
    """all thermal-equilibrium Saturns with kappa/Omega=w, scaled to Omega=1"""
    out=[]
    for _ in range(seeds):
        s=least_squares(eq,rng.normal(0,3,3),args=(w,),xtol=1e-14,ftol=1e-14,gtol=1e-14)
        if np.abs(s.fun).max()<1e-10:
            q=ef(*par(s.x)); O=q['Or']; z=dict(kap=w,Sr=q['Sr']*O**3,Sh=q['Sh']*O**3,Jr=q['Jr']*O**3,Jh=q['Jh']*O**3,M=q['M']*O**2,k=par(s.x)); z['S']=z['Sr']+z['Sh']; z['J']=z['Jr']+z['Jh']
            z['j']=np.sqrt(27*pi/32*z['J']**2/z['M']**3); z['a']=3/16*np.sqrt(3/pi)*4*z['S']/z['M']**1.5
            if not any(abs(z['S']/o['S']-1)<1e-7 for o in out): out.append(z)
    return out
if __name__=='__main__':
    print('Smarr check: ',[round(2/3*q['M']/(q['Tr']*q['Sr']+q['Or']*q['Jr']+q['Th']*q['Sh']+q['Oh']*q['Jh'])-1,14) for q in [ef(*np.sort(np.random.default_rng(i).uniform(0,1,3))[::-1]) for i in range(5)]])
    for w in (.3,.5,.7,1,1.5,2,2.5,3,3.5,4,5,6,8,10,15): 
        for z in flat(w): print('kappa/Omega %5.2f  S_r %.6g S_h %.6g J_r %.6g J_h %.6g M %.6g  j %.5f a %.5f'%(w,z['Sr'],z['Sh'],z['Jr'],z['Jh'],z['M'],z['j'],z['a']),np.round(z['k'],4))
