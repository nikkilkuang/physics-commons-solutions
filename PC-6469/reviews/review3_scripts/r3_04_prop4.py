"""Prop. 4, table in 4.2, corollary (monotonicity in eps), amplification factor in 4.3 -- own formulas."""
import numpy as np, sys
sys.path.insert(0,'reviews/review3_scripts/code_snapshot'); from gg_entropy import sstar_d
np.seterr(all='ignore'); pi=np.pi
def ring(R,eps,ch):
    u=R*R; mu=eps*R/(2*np.sqrt(1+u)); w=(1+3*u)*(2+3*u); J1=pi*mu*u*np.sqrt(w); M=3*pi*mu*R*(1+u)**1.5
    dl=pi*mu*R*(9*(1+u)**3-u*w)/(3*(1+u)**1.5+R*np.sqrt(w)); J2=2*pi*R*mu**2*ch*np.sqrt(2+3*u); S=4*pi**2*mu**2*R*np.sqrt(2+3*u)*(1+np.sqrt(1-ch**2)); return M,J1,J2,dl-J2,S
rng=np.random.default_rng(5)
# numerator identity 9(1+u)^3-u(1+3u)(2+3u)=9+25u+18u^2
print('check numerator: ',np.max(np.abs([(9*(1+u)**3-u*(1+3*u)*(2+3*u))/(9+25*u+18*u*u)-1 for u in (1e-3,.1,1,10,100)])))
R=np.logspace(-6,6,481)[:,None]; ch=np.concatenate([np.linspace(0,.999,60),[.99999,1]])[None,:]
print(' eps   sup(R,chi) S/S*   at R, chi     bound(4.2) ok   Jhat ok')
prev=0
for e in (1e-4,.001,.01,.03,.05,.1,.15,.2,.25,.3,1/3):
    M,J1,J2,d,S=[x*np.ones((R.size,ch.size)) for x in np.broadcast_arrays(*ring(R,e,ch))]; st=sstar_d(d.ravel(),J1.ravel(),J2.ravel()).reshape(d.shape); q=S/st; j=np.unravel_index(np.nanargmax(q),q.shape)
    b=np.sqrt((2.29*e+6.31*e*e*R[:,0]**2)/(1+R[:,0]**2)); k=8*d/pi; w=np.sqrt((3+k)**2+4*k); a=2*k/((3+k)+w); e1=8/((5+k)+w); Jh=pi*a*a/(4*e1**2)
    print('%.4f  %.4f   R=%.3g chi=%.3f   max q/bound %.4f   min J1/Jhat %.3f  nan %d'%(e,q[j],R[j[0],0],ch[0,j[1]],np.nanmax(q[:,0]/b),(J1/Jh).min(),np.isnan(q).sum()))
# monotonic in eps at fixed (R,chi)
ee=np.linspace(.002,1/3,120); worst=9
for _ in range(400):
    r=10**rng.uniform(-3,3); c=rng.choice([0,rng.uniform(0,1),1]); M,J1,J2,d,S=[x*np.ones_like(ee) for x in ring(r,ee,c)]; q=S/sstar_d(d,J1,J2); worst=min(worst,np.nanmin(np.diff(np.log(q))/np.diff(np.log(ee))))
print('min d ln(S/S*)/d ln eps at fixed (R,chi), eps<=1/3: %.4f'%worst)
# amplification factor
R=np.logspace(-6,6,20001); u=R*R; K2=(1+u)/(2+3*u); Om=np.sqrt((1+u)*(1+3*u)/(u*(2+3*u))); om1=(1+2*u)/(u*(2+3*u))/(Om+1); K=np.sqrt(K2); lu=(1-om1*u)/K; ut=1/K; zt=Om*R/(np.sqrt(1+u)*K); lz2=lu**2-1; print('L^2=-1 => lu^2-lz^2=1; min lz^2',lz2.min()); lz=np.sqrt(np.maximum(lz2,0)); p,q=lu*ut,lz*zt/2; f=(p+q)/(p-q)
print('amplification factor range %.4f .. %.4f, ends %.5f %.5f (5/3=%.5f)'%(f.min(),f.max(),f[0],f[-1],5/3))
print('sign check: -L.z sign: l_z=-(L.z), with z=(gamma v,gamma): L.z = -(1+u) z^t + u z^phi; value at R=1:',(lambda R:(lambda u:(lambda K,O:-(-(1+u)*(O*R/(np.sqrt(1+u)*K))+u*(np.sqrt(1+u)/(K*R))))(np.sqrt((1+u)/(2+3*u)),np.sqrt((1+u)*(1+3*u)/(u*(2+3*u)))))(R*R))(1.0),' lz=',np.interp(1,R,lz))
