"""Check projection, angular and Hessian inequalities on a marked-systole interval."""
import argparse
import json
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path

from flint import arb, arb_poly, ctx

from ambient import bounds
from certify import PI,X4,X5,X2,CFP,XI2DER
from check_axis_functional import Radial,combination,ins
from spectral_bound import rational_lag
from verify_spectral import A


def polynomial(coeff,alternating=False):
    p=[F(0)]*len(coeff)
    for j,t in enumerate(coeff):
        for i,r in enumerate(rational_lag(j,F(2))):
            p[i]+=t*r*((-1)**j if alternating else 1)
    return arb_poly([A(z) for z in p])


@lru_cache(128)
def projected_extrema(c):
    import sympy as sp
    X=sp.symbols('X')
    coeff=[F(0)]*len(c)
    for j,t in enumerate(c):
        for i,r in enumerate(rational_lag(j,F(2))):coeff[i]+=t*r
    poly=sp.Poly(sum(sp.Rational(v.numerator,v.denominator)*X**i for i,v in enumerate(coeff)),X)
    if poly.is_zero:return []
    roots=(poly.diff()-poly).intervals(eps=sp.Rational(1,2**96),inf=0)
    pp=polynomial(c)
    vals=[]
    for (a,b),multiplicity in roots:
        u=A(F(a));v=A(F(b));z=u.union(v)
        vals.append((u.lower(),v.upper(),(interval_poly(pp,z)*(-z).exp()).upper()))
    return vals


def trace_coeffs(p):
    a=[F(p*p,20),-F(p,2),F(5,4)];b=[F(0),F(5,4),-F(5,4)]
    c=[F(0),F(2),-F(2)];d=[F(p,2),F(1,2)-p,F(2)]
    return [a,c,[F(p)-F(p*p,5)-a[0]-c[0],-a[1]-c[1],-a[2]-c[2]]],[
            b,d,[F(p*(5-p),2)-b[0]-d[0],-b[1]-d[1],-b[2]-d[2]]]


def interval_poly(poly,x):
    mid=x.mid();z=poly(arb_poly([mid,1]))
    err=arb(0);h=abs(x-mid).upper()
    for i in range(len(z)-1,0,-1):err=(err+abs(z[i]))*h
    return z[0]+arb(0,err.upper())


class Section:
    def __init__(self,data,l=None,h=None,other=None):
        self.r=data;self.o=data['orientation'];self.exclude=bool(data.get('exclude'))
        self.l=A(ins(data['qlo'] if l is None else l));self.h=A(ins(data['qhi'] if h is None else h))
        self.other=A(ins(data['opposite'] if other is None else other));self.q=self.l.union(self.h)
        self.kn=int(data.get('known_multiples',3))
        self.vol=arb(0) if self.exclude else arb(513)/512
        self.aa=max(self.vol,arb(3).sqrt()*self.l/2)
        self.ab=max(self.vol,arb(3).sqrt()*self.other/2)
        self.slots=[self.o,1-self.o,1-self.o,2+self.o,2+self.o,3-self.o]
        self.starts=[PI*self.l,PI*self.other,max(PI*self.other,PI/self.h),
                     2*PI*max(self.aa,min(self.ab/self.h.sqrt(),2*self.aa)),
                     2*PI*self.aa,2*PI*self.ab]
        c=list(map(ins,data['coefficients']));n=data['degree']+1;d=data['derivative_degree']+1
        a,b,aa,bb=c[:n],c[n:2*n],c[2*n:2*n+d],c[2*n+d:2*n+2*d]
        j=2*n+2*d;tau=A(c[j]);k=data['section_degree']+1
        sec=c[j+1:j+1+k];self.pp=polynomial(sec);self.pd=polynomial(sec,True)
        self.extrema=projected_extrema(tuple(sec))
        nf=data.get('fiber_degree',-1)+1
        assert 0<=nf<=3
        fibre=c[j+1+k:j+1+k+nf]
        self.fibre=polynomial(fibre);self.fd=polynomial(fibre,True)
        self.fibre_inv=-A(sum(fibre,F(0)))/2
        self.fibre_const=A(sum((v*(-1)**i for i,v in enumerate(fibre)),F(0)))/2
        bound=2*(-PI/self.h).exp()/(1-(-3*PI/self.h).exp())
        assert bound<1
        self.beta=((1/(1+bound)).lower(),(1/(1-bound)).upper())
        self.eta=c[j+1+k+nf:] if data['hessian'] else [F(0)]*3
        assert len(self.eta)==3 and all(v>=0 for v in self.eta)
        cv,cp=(arb(5).zeta()/X5,arb(5).zeta()*PI/(15*X5*X4)) if data['objective']=='Wilson' else (arb(0),1/(X5*X4))
        self.base=arb(0) if self.exclude else cv*(-arb(1)/5-CFP)+cp*(-arb(5)/8-X2*(arb(1)/5+CFP)-XI2DER)
        self.base-=sum((A(t) for j,t in enumerate(a) if j%2),arb(0))
        self.base+=sum((A(t)*(arb(5)/6-PI/6*(1+arb(2*j)/3)) for j,t in enumerate(b) if j%2),arb(0))
        self.base0=self.base-A(sum(sec,F(0)))/2
        self.basesq=A(sum((v*(-1)**j for j,v in enumerate(sec)),F(0)))/2
        self.co=[]
        for z,s in enumerate(self.slots):
            p=1+(s>=2);sg=1 if s%2==self.o else -1
            rv=combination(s,[-v for v in a],[-v for v in b],(0,0) if self.exclude else (cv,cp))
            deriv=combination(s,aa,bb,(tau*cv,tau*cp)).dilation(p)
            ob=combination(s,[F(0)],[F(0)],(cv,cp));d1=ob.dilation(p);d2=d1.dilation(p)
            rs=[rv.plus(deriv.scale(arb(sg)/5)),deriv.scale(-arb(sg)/p),Radial()]
            tr,ur=trace_coeffs(p)
            for u in range(3):
                x=-sum((a*b[u] for a,b in zip(self.eta,tr)),F(0))/p**2
                y=-sum((a*b[u] for a,b in zip(self.eta,ur)),F(0))/p
                rs[u]=rs[u].plus(d2.scale(A(x))).plus(d1.scale(A(y)))
            if z==1 and len(self.fd):rs[0]=rs[0].plus(Radial(list(self.fd)))
            self.co.append(rs)

    def moments(self,s,l,h):
        lo=arb(l);hi=arb(h)
        if s==0:
            if not hi<(self.kn+1)**2*PI*self.l:return 0.,1.
            r=max(arb(0),min(arb(1),hi/(4*PI*self.l),1-PI*self.aa**2/(self.h*hi)).upper())
            return 0.,min(1.,bounds(r)[1])
        if s==1:return 0.,0.
        if s==2:
            k=int((self.h*hi/PI).sqrt().upper().floor().unique_fmpz())
            return max(0.,bounds(PI/(self.h*hi))[0]),min(1.,bounds(PI*k*k/(self.l*lo))[1])
        if s==3:
            if not hi<4*PI*self.aa:return 0.,1.
            return 0.,max(0.,min(1.,bounds(1-(2*PI*self.ab)**2/(self.h*hi**2))[1]))
        if s==4:return 1.,1.
        return 0.,(0. if hi<2*PI*(self.other/self.h).sqrt() else 1.)

    def combined(self,s,m1,m2):
        a,b,c=self.co[s]
        return a.plus(b.scale(m1)).plus(c.scale(m2))

    def fibre_part(self,m,m2):
        return arb_poly([self.fibre[i]*u for i,u in enumerate([1,1-m,1-2*m+m2])])

    def extra(self,l,h):
        x=arb(l).union(arb(h));z=x*x/(4*PI*self.q)
        a,b=z.lower(),z.upper()
        upp=[(self.pp(t)*(-t).exp()).upper() for t in (a,b)]
        upp.extend(val for u,v,val in self.extrema if not (v<a or u>b))
        # This term is subtracted. Its upper endpoint suffices on all parameters.
        return (x*x.exp()/(2*PI)*max(upp)).upper()

    def extra_tail(self,T):
        t=arb(T);zl=t*t/(4*PI*self.h);zh=t*t/(4*PI*self.l)
        assert 2*zl>t+1+2*self.pp.degree()
        return t/(2*PI)*(t-zl).exp()*sum(abs(v)*zh**j for j,v in enumerate(self.pp))

    def tail(self,s,T,ns=8):
        a,b=self.moments(s,T,T)
        if s in (1,4):dom=(a,b)
        else:dom=(0.,1.)
        ex=self.extra_tail(T) if s==4 and len(self.pp) else arb(0)
        for i in range(ns if dom[0]!=dom[1] else 1):
            l=arb(dom[0])+(arb(dom[1])-dom[0])*i/ns
            h=l+(arb(dom[1])-dom[0])/ns
            for u,v in ((l,l*l),((h+l)/2,l*h),(h,h*h)):
                rr=self.combined(s,u,v).plus(Radial([-ex]))
                if s==1 and len(self.pd):
                    # A single uncertain positive factor multiplies the whole projected polynomial.
                    # Its two endpoints suffice even after translation to the infinite tail.
                    for qt in (self.q.sqrt().lower(),self.q.sqrt().upper()):
                        if not rr.plus(Radial(list(self.pd*qt))).above(T):return False
                elif s==0 and len(self.fibre):
                    fp=self.fibre_part(u,v)
                    for beta in (arb(0),*self.beta):
                        if not rr.plus(Radial(list(-beta*fp))).above(T):return False
                elif not rr.above(T):return False
        return True

    def signs(self):
        out=[]
        for s in range(6):
            for T in (48,64,96,128,256,512,1024):
                if T>self.starts[s] and self.tail(s,T):break
            else:raise ArithmeticError(('tail',s))
            @lru_cache(1024)
            def exact(l,h,i):
                u=arb(l);v=arb(h)
                w,w2=(u,u*u) if i==0 else ((u+v)/2,u*v) if i==1 else (v,v*v)
                r=self.combined(s,w,w2)
                if s!=0 or not len(self.fibre):return (r,)
                fp=self.fibre_part(w,w2)
                return (r,*(r.plus(Radial(list(-beta*fp))) for beta in self.beta))
            stack=[(bounds(self.starts[s])[0],float(T))]
            accepted=0;least=1e50;maxdepth=0
            while stack:
                l,h=stack.pop();a,b=self.moments(s,l,h)
                if b<a:accepted+=1;continue
                sub=[(a,b,0)];passed=True
                ex=self.extra(l,h) if s==4 and len(self.pp) else arb(0)
                if s==1 and len(self.pd):
                    ex=-self.q.sqrt()*interval_poly(self.pd,arb(l).union(arb(h)))
                while sub:
                    u,v,d=sub.pop()
                    probes=[]
                    for j in ((0,) if u==v else (0,1,2)):
                        variants=exact(u,v,j)
                        if len(variants)>1 and arb(h)<(self.kn+1)**2*PI*self.l:variants=variants[1:]
                        probes.append(min(bounds(rr.range(l,h)-ex)[0] for rr in variants))
                    if min(probes)>0:
                        least=min(least,*probes);maxdepth=max(maxdepth,d);continue
                    if len(probes)==3 and probes[0]>0 and probes[2]>0 and d<7:
                        m=(u+v)/2;sub.extend([(u,m,d+1),(m,v,d+1)]);continue
                    passed=False;break
                if passed:accepted+=1;continue
                if h-l<1e-9:raise ArithmeticError(('residual',s,l,h,a,b,probes))
                m=(l+h)/2;stack.extend([(l,m),(m,h)])
            out.append(dict(tail=T,leaves=accepted,minimum=least,angular_subdivisions=maxdepth))
        return out

    def known(self,l,h):
        q=arb(l).union(arb(h));v=self.base0+self.basesq*q.sqrt()+self.fibre_const+self.fibre_inv/q.sqrt()
        ra=self.combined(0,1,1)
        for j in range(1,self.kn+1):
            x=PI*j*j*q
            v+=(-x).exp()*ra.range(*bounds(x))
        return v

    def cert(self,threshold):
        proofs=self.signs();stack=[(bounds(self.l)[0],bounds(self.h)[1])];cells=[]
        while stack:
            l,h=stack.pop();z=self.known(l,h)
            if z>threshold:cells.append([l,h,bounds(z)[0]]);continue
            if h-l<1e-9:raise ArithmeticError(('value',l,h,str(z)))
            m=(l+h)/2;stack.extend([(l,m),(m,h)])
        return dict(signs=proofs,minimum=min(v[2] for v in cells),cells=cells)


if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('path',type=Path);a.add_argument('--interval',nargs=2);a.add_argument('--other')
    a.add_argument('--bound',default='0');a.add_argument('--out',required=True,type=Path)
    p=a.parse_args();ctx.prec=192;r=json.loads(p.path.read_text())
    m=Section(r,*(p.interval or [None,None]),other=p.other)
    z=m.cert(arb(p.bound));p.out.write_text(json.dumps(z,indent=2)+'\n');print(z['minimum'],z['signs'])
