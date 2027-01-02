"""Dense and continuous-parameter diagnostics for the geodesic shell inequalities."""
import argparse
import json
from functools import lru_cache
from pathlib import Path
from time import perf_counter
import numpy as np
from scipy.optimize import minimize
from axis_functional import radial
from geodesic_shell import features,grids,quadrature
from spectral_bound import rel
from stationary_shell import variation


class Lines:
    def __init__(self, record):
        self.z = record
        self.n = record['degree'];self.dg=record['derivative']
        self.flags = record['features'];self.obj=record['objective']
        self.g = np.asarray(record['gradient']);self.co=np.asarray(record['coefficients'])
        self.pol=np.asarray(record['support'])
        self.q=np.array(record['floors'])

    def packet(self,s,r,htw):
        p=1+(s>=2);bp=np.sqrt(p*(5-p)/5)
        h,t,w=htw
        from angular_spectrum import slot_domain
        l,u=slot_domain(self.z,s)
        c=(u+l)/2;d=(u-l)/2
        k,k3,yl,yh,dl,dh=quadrature(h,t,w,bp*r*d)
        if c!=0. or d!=1.:
            fac=np.exp(bp*r*c)
            dl,dh=fac*(d*dl+c*(yl if c>=0 else yh)),fac*(d*dh+c*(yh if c>=0 else yl))
            yl,yh=fac*yl,fac*yh
            h,k,k3=c+d*h,c*c+2*c*d*h+d*d*k,c**3+3*c*c*d*h+3*c*d*d*k+d**3*k3
        V=features(h,k,k3,self.flags)
        return yl,yh,bp*dl,bp*dh,V

    def calc(self,i,args,returnrows=False,all_y=False):
        s,b,N=self.z['shells'][i]
        p=1+(s>=2)
        low=self.q[s%2] if p==1 else max(0. if self.z['sense']=='zero' else 513/512,np.sqrt(3)*self.q[s%2]/2)**2
        yl,yh,dl,dh,v=args
        ok=yh*b>=low-5.e-12
        yl=np.maximum(low/b,yl)
        Y=np.stack([yl,(yl+yh)/2,yh] if all_y else [yl,yh],axis=1)
        rad=(b*Y)**(1/p);shape=rad.shape
        rr=rad.flatten();xx=p*np.pi*rr
        if self.dg:
            mat,D,f,_=radial(xx,s,self.obj,self.n,self.dg-1);D/=p
        else:
            mat,f,_=rel((self.n,self.n),rr,s,self.obj)
            D=variation(s,rr**p,self.obj)[:,None]
        base=((f if self.z['sense']=='energy' else 0.)-mat@self.co).reshape(shape)
        derivative=(D@self.g).reshape(shape)/Y
        dd=np.where(derivative>0,dl[:,None],dh[:,None])
        wt=N*np.exp(-p*np.pi*rad)/rad**(p-1)
        gap=(base+derivative*dd)*wt-(v@self.pol[i])[:,None]
        gap[~ok]=np.inf
        if not returnrows:return gap.min(axis=1)
        at=gap.argmin(axis=1);idx=np.arange(len(at));ch=idx*shape[1]+at
        W=wt[idx,at]
        m=np.column_stack([W[:,None]*mat[ch],-(W*dd[idx,at]/Y[idx,at])[:,None]*D[ch],v])
        rhs=W*(f[ch] if self.z['sense']=='energy' else np.zeros(len(ch)))
        return gap[idx,at],m,rhs

    def test(self,grid,radii,local=False):
        V=grids(*grid);arr=np.column_stack(V)
        result=[]
        for i,(s,b,N) in enumerate(self.z['shells']):
            best=(np.inf,())
            for r in radii:
                vals=self.calc(i,self.packet(s,r,V),all_y=True)
                j=vals.argmin();m=vals[j];x=arr[j]
                if local:
                    def f(z):
                        return float(self.calc(i,self.packet(s,r,np.asarray(z)[:,None]),all_y=True)[0])
                    a=minimize(f,x,bounds=[(-1,1),(0,1),(0,1)],method='Nelder-Mead',
                               options=dict(maxiter=65,xatol=1e-7))
                    if a.fun<m:m=a.fun;x=a.x
                if m<best[0]:best=(m,[r,*x])
            result.append(best)
        return result


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('files',type=Path,nargs='+')
    p.add_argument('--rad',type=float,nargs='+');p.add_argument('--grid',type=int,nargs=3,default=[41,11,5])
    p.add_argument('--local',action='store_true');a=p.parse_args()
    for path in a.files:
        t=perf_counter();z=Lines(json.loads(path.read_text()));radii=a.rad or [z.z['radius']]
        vals=z.test(a.grid,radii,a.local);dd=np.array([v for v,x in vals]);i=dd.argmin()
        print(path.name,z.z['proposed'],dd.min(),np.minimum(0.,dd).sum(),z.z['shells'][i],vals[i],round(perf_counter()-t,1),flush=True)
