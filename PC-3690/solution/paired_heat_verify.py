"""Continuous sign and marked-value checks for the two shortest-vector heat identities."""
import argparse
from fractions import Fraction
from functools import lru_cache
from math import ceil
from pathlib import Path
from time import perf_counter
import json

from flint import arb,arb_mat,arb_poly,ctx

from ambient import bounds
from check_axis_functional import Radial
from polar_cells import angular,radial_controls
from polar_heat import Polar
from verify_spectral import A,PI,scaled


def number(value):
    return A(Fraction(str(value)))


def segments(l,h,n):
    xs=[l]+[l+(h-l)*j/n for j in range(1,n)]+[h]
    return zip(xs,xs[1:])


def clipped(l,h):
    if l>1 or h<0 or l>h:return []
    return [(max(0.,bounds(l)[0]),min(1.,bounds(h)[1]))]


class Witness:
    def __init__(self,z):
        self.z=z;self.k=z['dot'];assert self.k in (0,1)
        self.l=list(map(number,z['lo']));self.h=list(map(number,z['hi']))
        self.polar=Polar(z['obj'],0,*[float(self.l[0]),float(self.h[0]),float(self.l[1])],z['heat'],z['order'],z['mixed'])
        m=self.polar;self.S=m.S
        self.area=[max(arb(151)/128,arb(3).sqrt()*t/2) for t in self.l]
        self.cl=self.k/(self.h[0]*self.h[1]).sqrt()
        self.ch=self.k/(self.l[0]*self.l[1]).sqrt()
        self.sh=(1-self.cl**2).sqrt()
        n=sum(k==0 for k,t,j in m.tags);h=len(m.labels)-n
        co=list(map(number,z['coeff']))
        assert len(co)==n+2*h
        parts=[co[n:n+h],co[n+h:]]
        assert all(a>=0 for c in parts for a in c[-3:])
        self.constant=m.base+sum((a*v for a,v in zip(co[:n],m.rhs[:n])),arb(0))
        assert all(t.is_zero() for t in m.rhs[n:])
        self.residual=[]
        for s in range(4):
            sl=[]
            for d in (0,1):
                r=[(m.physical[s] if d==0 and j==0 else Radial()) for j in range(self.S+1)]
                for k,u in enumerate(([co[j] if d==0 else arb(0) for j in range(n)]+parts[d])):
                    if not u.is_zero():r=[a.plus(v.scale(-u)) for a,v in zip(r,m.features[s][k])]
                sl.append(r)
            self.residual.append(sl)

    def domains(self,slot,l,h,n=3):
        p=1+slot//2;o=slot%2;b=1-o
        tl=arb(l)/(p*PI);th=arb(h)/(p*PI)
        if p==1:
            mx=(1-self.area[o]**2/(self.h[o]*th)).upper()
            for i in range(1,5):
                def at(u):return (u+i*i-1)**2/(4*i*i*u)
                mx=min(mx,max(at(tl/self.h[o]).upper(),at(th/self.l[o]).upper()))
            own=clipped(arb(0),mx)
            if not th<16*self.l[o]:own.append((1.,1.))
            opp=[]
            top=int((self.h[b]*th).sqrt().upper().ceil().unique_fmpz())
            for k in range(top+1):opp+=clipped(k*k/(self.h[b]*th),k*k/(self.l[b]*tl))
        else:
            own=[(1.,1.)]+clipped(arb(0),1-self.area[b]**2/(self.h[o]*th*th))
            opp=[(0.,0.)]
            for L,H in clipped(self.l[o]/(self.h[b]*th*th),arb(1)):
                opp+=list(segments(L,H,n))
        for l1,h1 in opp:
            L,H=arb(l1),arb(h1)
            ll=max(arb(0),(self.cl*L.sqrt()-self.sh*(1-L).sqrt()).lower())**2
            if p==1:
                hh=(self.ch*H.sqrt()+self.sh*(1-L).sqrt())**2
            else:hh=1-max(arb(0),(self.cl*(1-H).sqrt()-self.sh*H.sqrt()).lower())**2
            for x,y in own:
                u=max(x,bounds(ll)[0]);v=min(y,bounds(hh)[1])
                if u<=v:yield (u,v,l1,h1) if o==0 else (l1,h1,u,v)

    def tail(self,s,T):
        # Positive powers of x-T and a lower constant on both angular intervals.
        record=[]
        for fun in self.residual[s]:
            d=max(0,max(v.p.degree() for v in fun))
            low=[None]*(d+1)
            for j in range(15):
                C=angular(float(Fraction(j,15)),float(Fraction(j+1,15)),self.S)
                for k in range(C.nrows()):
                    f=Radial()
                    for j1 in range(self.S+1):f=f.plus(fun[j1].scale(C[k,j1]))
                    z=f.p(arb_poly([T,1]))
                    vals=[z[h] for h in range(d+1)]
                    vals[0]+=sum((min(a.lower(),arb(0))*scaled(b,T) for b,a in f.k.items()),arb(0))
                    for a,v in enumerate(vals):low[a]=v.lower() if low[a] is None else min(low[a],v.lower())
            record.append(low)
        for j in range(max(map(len,record))):
            a=sum((r[j] for r in record if j<len(r)),arb(0))
            if not (a>0 if j==0 else a>=0):return False
        return True

    def signs(self,s):
        for T in (78,96,120,160,220,360,720,1300):
            if self.tail(s,T):break
        else:raise ArithmeticError(('infinite',s))
        p=1+s//2;lo=bounds(PI*p*(self.l[s] if s<2 else self.area[s%2]))[0]
        rows=self.residual[s];todo=[(l,h,0) for l,h in segments(lo,float(T),ceil((T-lo)/1.0))]
        cells=pairs=0;least=1.e100
        while todo:
            l,h,d=todo.pop()
            pol=[radial_controls(z,l,h) for z in rows]
            nr=max(v.nrows() for v in pol)
            # Both blocks must use the same radial Bernstein degree. Degree elevation
            # is applied explicitly when the last nonzero polynomials have different degrees.
            for k,v in enumerate(pol):
                while v.nrows()<nr:
                    n=v.nrows();v=arb_mat([[((n-j)*v[j,i] if j<n else 0)/arb(n)+(j*v[j-1,i] if j else 0)/arb(n)
                                             for i in range(v.ncols())] for j in range(n+1)])
                pol[k]=v
            @lru_cache(None)
            def mins(side,a,b):
                block=pol[side]*angular(a,b,self.S).transpose()
                return [min(block[i,j].lower() for j in range(block.ncols())) for i in range(nr)]
            ok=True;local=1.e100;nang=0
            for a,b,c,e in self.domains(s,l,h,5):
                stack=[(a,b,c,e,0)]
                while stack:
                    a0,b0,c0,e0,j=stack.pop()
                    v=min(x+y for x,y in zip(mins(0,a0,b0),mins(1,c0,e0)))
                    if v>0:
                        local=min(local,bounds(v)[0]);nang+=1;continue
                    if j>=5 or b0==a0 and c0==e0:
                        ok=False;break
                    if b0-a0>=e0-c0:
                        mid=(a0+b0)/2;stack.extend([(a0,mid,c0,e0,j+1),(mid,b0,c0,e0,j+1)])
                    else:
                        mid=(c0+e0)/2;stack.extend([(a0,b0,c0,mid,j+1),(a0,b0,mid,e0,j+1)])
                if not ok:break
            if ok:
                cells+=1;pairs+=nang;least=min(least,local)
            elif d<32:
                mid=(l+h)/2;todo.extend([(l,mid,d+1),(mid,h,d+1)])
            else:raise ArithmeticError(('finite',s,l,h,a,b,c,e,local))
        return dict(tail=T,radial=cells,angular=pairs,least=least)

    def marked(self,goal):
        endpoints=[(bounds(l)[0],bounds(h)[1]) for l,h in zip(self.l,self.h)]
        todo=[(endpoints[0],endpoints[1],0)];least=1.e100;n=0
        while todo:
            (la,ha),(lb,hb),d=todo.pop();q=[arb(la).union(arb(ha)),arb(lb).union(arb(hb))]
            mu=self.k**2/(q[0]*q[1]);val=self.constant
            for s in range(2):
                dual=self.residual[s][1-s];own=self.residual[s][s]
                mu_p=[mu**k for k in range(self.S+1)]
                for k in (1,2,3):
                    x=PI*k*k*q[s];l,h=bounds(x);v=arb(0)
                    for j in range(self.S+1):
                        v+=own[j].range(l,h)+mu_p[j]*dual[j].range(l,h)
                    val+=(-x).exp()*v
            if val>goal:n+=1;least=min(least,bounds(val)[0]);continue
            if d>=30:raise ArithmeticError(('mark',la,ha,lb,hb,bounds(val)))
            if ha-la>=hb-lb:
                mid=(la+ha)/2;todo.extend([((la,mid),(lb,hb),d+1),((mid,ha),(lb,hb),d+1)])
            else:
                mid=(lb+hb)/2;todo.extend([((la,ha),(lb,mid),d+1),((la,ha),(mid,hb),d+1)])
        return n,least


def run(file,goal):
    z=json.loads(file.read_text());m=Witness(z)
    st=perf_counter();mark=m.marked(number(goal));print('marked',mark,perf_counter()-st,flush=True)
    ss=[]
    for s in range(4):
        ss.append(m.signs(s));print(s,ss[-1],perf_counter()-st,flush=True)
    return dict(file=file.name,goal=goal,marked=mark,signs=ss,seconds=perf_counter()-st)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('file',type=Path);p.add_argument('--goal',required=True)
    p.add_argument('--out',type=Path);a=p.parse_args();ctx.prec=180
    res=run(a.file,a.goal)
    if a.out:a.out.write_text(json.dumps(res)+'\n')
