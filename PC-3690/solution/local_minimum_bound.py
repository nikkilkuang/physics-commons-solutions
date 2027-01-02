"""Small rational separation certificates for the possible systoles of ambient local minima."""
import argparse
import json
from pathlib import Path
from functools import lru_cache

import numpy as np
from scipy.optimize import linprog, minimize_scalar

from axis_functional import radial
from section_functional import traces,objective_second
from spectral_bound import rel,laguerres,CONST1,CONST2,X4,X5,Z5


@lru_cache(32)
def tail_parts(obj,o,n,d,k,fk,T):
    from check_section_functional import Section
    from flint import arb_poly
    N=2*(n+1)+2*(d+1)+1+(k+1)+(fk+1)+3
    degree=max(n,d+1,k,1)
    ordinary=np.zeros((6,3,degree+1,N));projection=np.zeros((degree+1,N));fibre=np.zeros((3,degree+1,N))
    at=arb_poly([T,1])
    for i in range(N):
        c=[0]*N;c[i]=1
        s=Section(dict(objective=obj,orientation=o,degree=n,derivative_degree=d,section_degree=k,
                       hessian=True,exclude=True,coefficients=c,fiber_degree=fk,qlo=1,qhi=1,opposite=1))
        for j,co in enumerate(s.co):
            for a,v in enumerate(co):
                p=v.p(at)
                for b,t in enumerate(p):ordinary[j,a,b,i]=float(t.mid())
        for b,t in enumerate(s.pd(at)):projection[b,i]=float(t.mid())
        for j,poly in enumerate([s.fibre_part(0,0),s.fibre_part(1,0)-s.fibre_part(0,0),
                                 s.fibre_part(0,1)-s.fibre_part(0,0)]):
            for b,t in enumerate(poly(at)):fibre[j,b,i]=float(t.mid())
    return ordinary,projection,fibre


class Proposal:
    def __init__(self,obj,orient,l,h,n=7,d=3,k=-1,opposite=None,fiber=-1,comparison=None):
        self.obj=obj;self.o=orient;self.l=l;self.h=h;self.n=n;self.d=d;self.k=k
        self.fiber=fiber
        self.comparison=comparison
        self.opp=l if opposite is None else opposite
        self.N=max(3,int(np.ceil(np.sqrt(9/l))));self.slots=(orient,1-orient,1-orient,2+orient,2+orient,3-orient)
        area_floor=513/512 if comparison is not None else 0.
        self.al=max(area_floor,np.sqrt(3)*l/2);self.bl=max(area_floor,np.sqrt(3)*self.opp/2)
        v=np.pi*l;p=2*np.pi*self.al
        self.starts=np.array([v,np.pi*self.opp,max(np.pi*self.opp,np.pi/h),2*np.pi*max(self.al,min(2*self.al,self.bl/np.sqrt(h))),p,2*np.pi*self.bl])
        self.starts=np.floor(self.starts*65536)/65536
        self.breakpoints=[[(self.N+1)**2*np.pi*l],[],list(np.arange(1,14)**2*np.pi/h),
                          [4*np.pi*self.al],[],[2*np.pi*np.sqrt(self.opp/h)]]
        # k=-1 suppresses projection. The verifier accepts an empty projection list.
        self.size=2*(n+1)+2*(d+1)+1+(k+1)+(fiber+1)+3

    def bounds(self,x,sector,known):
        u=np.zeros(len(x));v=np.ones(len(x));l=self.l;h=self.h
        if known or sector==4:u[:]=1
        elif sector==0:
            Q=x/np.pi
            v=np.where(Q>=(self.N+1)**2*l,1.,
                       np.maximum(0.,np.minimum.reduce([np.ones(len(x)),Q/(4*l),1-self.al**2/(h*Q)])))
        elif sector==1:v[:]=0
        elif sector==2:
            Q=x/np.pi;u=np.minimum(1.,1/(h*Q))
            v=np.minimum(1.,np.floor(np.sqrt(h*Q)+1e-12)**2/(l*Q))
            v=np.maximum(u,v)
        elif sector==3:
            A=x/(2*np.pi);v=np.where(A>=2*self.al,1.,np.maximum(0.,1-self.bl**2/(h*A**2)))
        else:v=np.where(x>=2*np.pi*np.sqrt(self.opp/h),1.,0.)
        return u,v

    def rows(self,x,sector,which=None,known=False,q=None):
        s=self.slots[sector];p=1+(s>=2);ss=1 if s%2==self.o else -1
        a,da,_,_=radial(x,s,self.obj,self.n,self.d);df=da[:,-1];d2=objective_second(x,s,self.obj)
        l,r=self.bounds(x,sector,known)
        num=8 if sector not in (1,4) and not known else 0
        indices=range(num+1) if which is None else [which]
        qq=(self.l,self.h,(self.l+self.h)/2) if self.k>=0 and sector in (1,4) and q is None else [q or (self.l+self.h)/2]
        extra=[]
        for par in qq:
            if self.k<0:e=np.zeros((len(x),0))
            elif sector==1:e=-np.sqrt(par)*laguerres(x,self.k,2)*(-1)**np.arange(self.k+1)
            elif sector==4:
                z=x*x/(4*np.pi*par)
                e=(x/(2*np.pi)*np.exp(x-z))[:,None]*laguerres(z,self.k,2)
            else:e=np.zeros((len(x),self.k+1))
            extra.append(e)
        groups=[]
        for j in indices:
            m=l+(r-l)*(j/num if num else 0.)
            m2=m*m-((r-l)/num)**2 if num and j%2 else m*m
            t,u=traces(p,m,m2)
            H=np.column_stack([dd*d2/p**2+uu*df/p for dd,uu in zip(t,u)])
            fibre=self.fiber
            delta=2*np.exp(-np.pi/self.h)/(1-np.exp(-3*np.pi/self.h))
            bl=1/(1+delta);bh=1/(1-delta)
            if fibre<0:ff=[np.zeros((len(x),0))]
            elif sector==0 and not known:
                pp=np.column_stack([np.ones(len(x)),1-x*(1-m),
                                    1-2*x*(1-m)+(2./3)*x*x*(1-2*m+m2)])[:,:fibre+1]
                ff=[pp*bl,pp*bh,pp*np.where(x>=(self.N+1)**2*self.l*np.pi,0.,bl)[:,None]]
            elif sector==1:ff=[-laguerres(x,fibre,2)*(-1.)**np.arange(fibre+1)]
            else:ff=[np.zeros((len(x),fibre+1))]
            for e in extra:
                for z in ff:groups.append(np.column_stack([a,da*(ss*(m-p/5)/p)[:,None],e,z,H]))
        return np.stack(groups)

    def constant(self,q):
        _,_,rhs=rel((self.n,self.n),np.array([1.]),0,self.obj)
        c=np.r_[rhs,np.zeros(2*(self.d+1)+1),((np.sqrt(q)*(-1.)**np.arange(self.k+1))-1)/2,
                ((-1.)**np.arange(self.fiber+1)-1/np.sqrt(q))/2,np.zeros(3)]
        x=np.pi*q*np.arange(1,self.N+1)**2
        m=self.rows(x,0,known=True,q=q)[0]
        return c-np.exp(-x)@m

    def objective_kernel(self,x,sector):
        if self.comparison is None:
            return np.zeros(len(x))
        slot=self.slots[sector]
        return rel((0,0),x/(np.pi if slot<2 else 2*np.pi),slot,self.obj)[1]

    def constant_offset(self,q):
        if self.comparison is None:
            return 0.
        base=CONST2/(X4*X5) if self.obj=='E3' else Z5/X5*(CONST1+np.pi*CONST2/(15*X4))
        x=np.pi*q*np.arange(1,self.N+1)**2
        return base+np.exp(-x)@self.objective_kernel(x,0)

    def tail_rows(self):
        co,pd,fibre=tail_parts(self.obj,self.o,self.n,self.d,self.k,self.fiber,96)
        delta=2*np.exp(-np.pi/self.h)/(1-np.exp(-3*np.pi/self.h))
        terms=[]
        for s in range(6):
            domain=(0.,0.) if s==1 else (1.,1.) if s==4 else (0.,1.)
            for j in range(8 if domain[0]!=domain[1] else 1):
                a=domain[0]+(domain[1]-domain[0])*j/8
                b=a+(domain[1]-domain[0])/8
                for m,m2 in [(a,a*a),((a+b)/2,a*b),(b,b*b)]:
                    P=co[s,0]+m*co[s,1]+m2*co[s,2]
                    for q in ([self.l,self.h] if s==1 and self.k>=0 else [None]):
                        mat=P+np.sqrt(q)*pd if q is not None else P
                        for beta in ([0.,1/(1-delta),1/(1+delta)] if s==0 and self.fiber>=0 else [0.]):
                            val=(mat-beta*(fibre[0]+m*fibre[1]+m2*fibre[2]))[1:]
                            mag=np.max(abs(val),axis=1);ok=mag>0
                            terms.extend(-val[ok]/mag[ok,None])
        return np.unique(np.array(terms),axis=0)

    def solve(self,margin=.008,more=None,required=1.,stationary_only=False):
        hi=4*max(self.n+1,self.d+1,self.k+1)+30
        points=[]
        for s,l in enumerate(self.starts):
            br=np.array([v for v in self.breakpoints[s] if l<=v<hi])
            ys=np.r_[l,np.arange(l,hi,.24),hi,np.geomspace(hi+1,1500,28),br,np.maximum(l,br-1e-8),br+1e-8]
            if more:ys=np.r_[ys,[v for v in more.get(s,[]) if v>=l]]
            points.append(np.unique(ys))
        bmat=[];bz=[]
        for q in np.linspace(self.l,self.h,7):
            bmat.append(-self.constant(q));bz.append(self.constant_offset(q)-required)
        tail=self.tail_rows()
        if stationary_only:
            tail=tail[np.max(abs(tail[:,:-3]),axis=1)>1.e-14]
        bmat.extend(tail);bz.extend([-2.e-9]*len(tail))
        n=self.size
        groups=[];rhs=[]
        def scaled(x,s):
            a=self.rows(x,s);sc=np.maximum(1,np.amax(abs(a),axis=2))
            # Preserve an absolute physical margin plus a scale-relative roundoff reserve.
            return a/sc[:,:,None],(self.objective_kernel(x,s)-margin/(1+x))[None,:]/sc-3e-8
        for it in range(18):
            groups=[];rhs=[]
            for s,xx in enumerate(points):
                a,b=scaled(xx,s);groups.append(a.reshape(-1,n));rhs.append(b.flatten())
            G=np.vstack(groups+[bmat]);b=np.r_[np.hstack(rhs),bz]
            # L1 norm, with nonnegative multipliers for all Hessian traces.
            ident=np.eye(n)
            full=np.vstack([np.column_stack([G,np.zeros_like(G)]),np.column_stack([ident,-ident]),
                            np.column_stack([-ident,-ident])])
            variable_bounds=[(None,None)]*(n-3)+([(0,0)]*3 if stationary_only else [(0,None)]*3)+[(0,None)]*n
            res=linprog(np.r_[np.zeros(n),np.ones(n)],A_ub=full,b_ub=np.r_[b,np.zeros(2*n)],
                        bounds=variable_bounds,method='highs',
                        options=dict(dual_feasibility_tolerance=1e-10,primal_feasibility_tolerance=1e-10))
            if not res.success:
                res=linprog(np.r_[np.zeros(n),np.ones(n)],A_ub=full,b_ub=np.r_[b,np.zeros(2*n)],
                            bounds=variable_bounds,method='highs-ipm',
                            options=dict(presolve=False,ipm_optimality_tolerance=1e-10))
            if not res.success:raise ArithmeticError(res.message)
            coeff=res.x[:n]
            if stationary_only:
                assert np.all(coeff[-3:]==0)
            count=0
            for s,l in enumerate(self.starts):
                grid=np.unique(np.r_[np.arange(l,hi,.059),points[s][points[s]<=hi],hi])
                a,b=scaled(grid,s)
                gaps=b-np.einsum('gxn,n->gx',a,coeff)
                fresh=[]
                for which,rr in enumerate(gaps):
                    mm=np.flatnonzero((rr[1:-1]<rr[:-2])&(rr[1:-1]<=rr[2:])&(rr[1:-1]<2e-4))+1
                    def target(z):
                        x=np.array([z]);m=self.rows(x,s)
                        sc=max(1.,np.max(abs(m[which,0])))
                        return (self.objective_kernel(x,s)[0]-margin/(1+z)-m[which,0]@coeff)/sc-3e-8
                    for i in mm:
                        if rr[i]<-1e-9:fresh.append(grid[i])
                        w=minimize_scalar(target,bounds=(grid[i-1],grid[i+1]),method='bounded')
                        if w.fun<-1e-9:fresh.append(w.x)
                points[s]=np.unique(np.r_[points[s],fresh]);count+=len(fresh)
            if not count:break
        return dict(objective=self.obj,orientation=self.o,qlo=self.l,qhi=self.h,opposite=self.opp,
                    degree=self.n,derivative_degree=self.d,section_degree=self.k,fiber_degree=self.fiber,hessian=True,
                    coefficients=coeff.tolist(),exclude=self.comparison is None,known_multiples=self.N,angular_ranges=2,
                    bernstein=True,norm1=float(res.fun),minimum_grid_constant=min(self.constant(q)@coeff+self.constant_offset(q) for q in np.linspace(self.l,self.h,21)),
                    iterations=it+1,margin=margin)


if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('--objective',default='E3');a.add_argument('--orientation',type=int,default=0)
    a.add_argument('--lo',type=float,required=True);a.add_argument('--hi',type=float,required=True)
    a.add_argument('--degree',type=int,default=7);a.add_argument('--angular',type=int,default=3);a.add_argument('--section',type=int,default=-1)
    a.add_argument('--margin',type=float,default=.008);a.add_argument('--out',type=Path,required=True)
    a.add_argument('--opposite',type=float)
    a.add_argument('--fiber',type=int,choices=[-1,0,1,2],default=-1)
    p=a.parse_args();m=Proposal(p.objective,p.orientation,p.lo,p.hi,p.degree,p.angular,p.section,p.opposite,p.fiber)
    z=m.solve(p.margin);p.out.write_text(json.dumps(z,indent=2)+'\n');print(z['norm1'],z['minimum_grid_constant'],z['iterations'])
