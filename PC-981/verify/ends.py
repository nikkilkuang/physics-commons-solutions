"""STEP X5 (rigorous).  End criterion on the collapse side (Lemma 8.2 of solution.md): from enclosures of the exact solution on one cone it is verified that
a marginally trapped sphere forms on the ingoing ray v1 before r has decreased by the factor e^{-tau1}.   All lengths in units of sigma (r=x), v=eta."""
import numpy as np
from majorant import *
def cs(a): return np.cumsum(a)*(1+1e-11)
def mts(K,w,i1,i0,tau,its=60):
    """v1 in cell i1, v_* = right end of cell i0.  Returns (ok, dict).  Suffix lo/hi: bounds on the cells."""
    s=slice(0,i1+1); w=w[s]; f_=lambda v:(v.lo[s],v.hi[s]); xl,xh=f_(K.x); xl=np.maximum(xl,0); gl,gh=f_(K.g); bl,bh=f_(K.gb); ql,qh=f_(K.q); pa=K.p.sup[s]; y=K.gb[s]*inv(K.g[s]); yl,yh=y.lo,np.minimum(y.hi,1.); hr=(K.Z.sup[s]/ql); bl=np.maximum(bl,1.); gl=np.maximum(gl,1.)
    out=np.arange(i1+1)>i0; r1=xh[i1]; lh,ll=np.minimum(bh/bl[i1],1.),bl/bh[i1]; A0=hr[:i0+1].max(); rs=xh[i0]; pv=pa*qh; a0=lh*pv
    # f=-(1/gb) int gb phi_v dv at time u0, on the cell i1 : interval
    pq=K.p[s]*K.q[s]; I=K.gb[s]*pq; c=cum(Iv(I.m*w,I.r*w)); lastcell=hull(np.minimum(0,I[i1].lo*w[i1])[None],np.maximum(0,I[i1].hi*w[i1])[None]); F=Iv(c.m[i1:i1+1],c.r[i1:i1+1])+lastcell; f1=(F*inv(K.gb[i1:i1+1])).sup[0]; y0=yh[i1]
    if (1+f1*f1)*y0>=.95: return False,dict(crit=(1+f1*f1)*y0)
    ex=1-np.exp(-tau); ro0=np.where(out,1/xl.clip(1e-9),0); lb=lh*1.0005; At=A0*1.01; wl=lh*w; F0=np.where(out,(lh[i0]*A0*rs/2+cs(np.where(out,lh*pv,0)*w))/ll,0); Fb=1.03*F0+1e-3; ok=False; eK0=1.; Z0=qh/yl.clip(1e-9)
    for it in range(its):
        rm=np.where(out,xl-lb*r1*ex,1.)
        if (rm[out]<=.05*xl[out]).any(): return False,dict(crit=(1+f1*f1)*y0,why='rmin')
        # o=2m/r at later times: m<=m0, and do/d(-ln r)=(1+f^2)o-f^2 along the ray (E2): with eq=F^2/(1+F^2), o>=o0 if o0>=eq, otherwise o>=eq-(eq-o0)(r0/r)^(1+F^2);  d_tau ln lam(v)=-int_v^{v1}(r1/r^2)Z lam(2(1-y)-f^2)dv, Z<=Z0
        F2=Fb**2*(1+1e-12); eq=F2/(1+F2); o0=(1-yh)*(1-1e-12)-1e-15; dro=np.maximum(np.log(xh/np.where(out,rm,1.)),0)*(1+1e-10); ol=np.where(o0>=eq,o0,np.maximum(eq-(eq-o0)*np.exp(np.minimum((1+F2)*dro,50.))*(1+1e-11)-1e-12,0)); oh=np.minimum(xh*(1-yl)/rm*(1+1e-12),1); mz=np.where(out,r1/rm**2*np.minimum(lb,1.)*Z0*w,0.); rcs=lambda a:np.cumsum(a[::-1])[::-1]*(1+1e-11); K1=rcs(mz*np.maximum(Fb**2-2*ol,0)); K2=rcs(mz*np.maximum(2*oh,Fb**2-2*ol)); th=lb*np.where(out,r1/rm,0.)
        gs=np.exp(min(At**2*rs**2/8,50.))*(1+1e-12); K3=K1[i0+1]+r1*min(lb[i0]*eK0,1.)*gs*At**2*rs/4
        if not (K3<=50. and At**2*rs**2/8<=50. and (tau*K1<=50.).all()): return False,dict(crit=(1+f1*f1)*y0,why='exponent')        # the caps of the exponentials are never active in an accepted case
        b1=bl[i1]*np.exp(-K3*tau); du=2*r1*ex/b1; den=1/A0**2-2*.1459*gs*rs*du
        if den<=0: return False,dict(crit=(1+f1*f1)*y0,why='inner K1=%.2g K3=%.2g'%(K1[i0+1],K3))
        At1=den**-.5; ph=np.where(out,(xh*pv+qh*Fb*th*tau)/rm,0.); eK=np.exp(np.minimum(tau*K1,50.)); eK0=eK[i0+1]; F1=np.where(out,eK[i0+1]*(lh[i0]*At*rs/2+cs(np.where(out,lh*ph,0)*w))/ll,0); l1=lh*eK; new=[np.maximum(lb,l1),np.maximum(Fb,F1),max(At,At1)]
        if (l1<lb).all() and (F1[out]<Fb[out]).all() and At1<At: ok=True; break        # strict: continuity argument
        lb,Fb,At=np.where(l1>=lb,l1*1.001,lb),np.where(F1>=Fb,F1*1.002,Fb),(At1*1.001 if At1>=At else At)
        if Fb.max()>50 or not np.isfinite(Fb).all(): break
    if not ok: return False,dict(crit=(1+f1*f1)*y0,why='bootstrap',Fb=float(Fb.max()))
    ka=K2+th
    if not (ka<=60.).all(): return False,dict(crit=(1+f1*f1)*y0,why='exponent')
    da=np.where(out,a0*(np.exp(ka*tau)-1)+lb*qh/np.where(out,rm,1)*Fb*th*tau*np.exp(ka*tau),0.); FF=(f1+(da*w).sum()+lb[i0]*At*rs/2+lh[i0]*A0*rs/2)*(1+1e-10); a=(1+FF*FF)*y0; tz=-np.log(1-a)/(1+FF*FF) if a<1 else np.inf
    return bool(tz*(1+1e-9)<=tau),dict(crit=(1+f1*f1)*y0,y0=y0,f1=f1,F1=FF,tz=tz,tau=tau,v1=i1,vs=i0,r1=r1,Fmax=float(Fb[out].max()),At=At,A0=A0,rs=rs)
def search(K,w,taus=(.05,.065,.08,.1,.12,.15,.19,.23,.3),good=.9,vmax=1.):
    """try rays v1<=vmax (small y=1-2m/r and small f) and inner boundaries v_*; returns the first success with tz<=good*tau, otherwise the best one"""
    n=len(w); y=(K.gb*inv(K.g)).hi; best=None; info=None; pq=K.p*K.q; I=K.gb*pq; f=abs(np.cumsum(I.m*w)/K.gb.m); f2=1+(f+.3)**2; i=np.arange(n); nm=int(np.floor(vmax*n/B0-1e-9)); ok_=(i>n//8)&(i<nm)&(y*f2<1); est=np.where(ok_,-np.log(1-np.where(ok_,y*f2,0))/f2,9.); m=int(est.argmin()); cand=[c for c in (m,m+n//40,m+n//16,m-n//40,m+n//10,m-n//16) if n//8<c<nm]; x=K.x.hi
    for i1 in cand:
        for t in [t for t in taus if t>.8*est[i1]][:4]:
            for fr in (.1,.2,.3,.42):
                i0=int(np.searchsorted(x[:i1],fr*x[i1]))
                if i0<2: continue
                ok,d=mts(K,w,int(i1),i0,t)
                if info is None or d['crit']<info['crit']: info=d
                if ok and (best is None or d['tz']/t<best['tz']/best['tau']): best=d
                if best and best['tz']<=good*best['tau']: return best,info
    return best,info
