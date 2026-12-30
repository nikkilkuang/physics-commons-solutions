import numpy as np, sys
from glue import *
def J1(cf,nr=40,nt=16,nph=32):
    dirs,W=sphere(nt,nph,cf.P[0])
    xr,wr=np.polynomial.legendre.leggauss(nr); xr=xr.astype(LD); wr=wr.astype(LD)
    def shell(lo,hi,log=False,eta=False):
        if log:
            t=np.exp(np.log(lo)+(xr+1)/2*(np.log(hi)-np.log(lo))); w=wr/2*(np.log(hi)-np.log(lo))*t
        else:
            t=lo+(xr+1)/2*(hi-lo); w=wr/2*(hi-lo)
        X=t[None,:,None]*dirs[:,None,:]
        f=cf.fields(X.reshape(3,-1))
        Et,E=EinP3(f['gt'],f['gs']); Tt,T=Ta(cf,f)
        gt,gs=f['gt'].v,f['gs'].v
        ip=Et*Tt/gt**2+(E*T).sum((0,1))/gs**2
        dv=np.sqrt(gt)*gs**LD(1.5)
        vol=(w*t**2)[:,None]*W[None,:]
        if eta:
            rho=f['rho']; e=chi_jet(rho*(2/(cf.beta*cf.D))).v; ip=ip*e
        return (ip*dv*vol.reshape(-1)).sum()
    ann=shell(cf.r1,2*cf.r1)
    out=shell(2*cf.r1,cf.beta*cf.D/2,log=True)+shell(cf.beta*cf.D/2,cf.beta*cf.D,eta=True)
    return ann,out
if __name__=='__main__':
    for name,P in [('n=3',polygon(3)),('n=4',polygon(4)),('n=7',polygon(7)),('tetra',SOL['tetra']),('cube',SOL['cube'])]:
        for s in (0.5,1.0,2.0):
            for m in (1e-10,1e-12,1e-14):
                cf=Conf(P,m,s)
                if 4*cf.r1>cf.beta*cf.D: 
                    print(name,s,m,'cond violated',cf.conds()); continue
                a,o=J1(cf)
                pred=-16*PI*cf.B*cf.Ms*cf.gam/cf.A
                print('%-6s s=%.1f m=%.0e  annulus/pred=%.8f outer/m^1.5=%.3e  (J1-pred)/m^1.5=%.4e  pred/(mD)=%.4f  16pi(s-1/s^2)=%.4f'%(name,s,m,float(a/pred) if abs(pred)>1e-30 else float('nan'),float(o/cf.m**1.5),float((a+o-pred)/cf.m**1.5),float(pred/(cf.m*cf.D)),float(16*PI*(cf.s-cf.s**-2))),flush=True)
