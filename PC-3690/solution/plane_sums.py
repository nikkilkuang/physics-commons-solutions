"""Positive spectral shell polynomials on two-dimensional determinant-one flats."""
from fractions import Fraction
from itertools import combinations_with_replacement, product
from math import prod
from time import perf_counter
import numpy as np
import sympy as sp
from flint import arb, arb_mat
from numba import njit
from ambient import am,bounds
from box_charges import enumerate_box
from ewald import compound
from kernel_table import phi,down,up,mul,FILE
from certify import PI,X4,X5
from tail_bounds import split_upper

def power_matrices(rblocks,rad):
    def cw(a,b):
        return compound(a)+rad*compound(b),compound(a+b)-compound(a)-compound(b)
    vectors=[tuple(np.array(x.tolist(),dtype=object) for x in v) for v in rblocks]
    diag=[cw(a,b) for a,b in vectors]
    planes=[]
    for i,j in combinations_with_replacement(range(3),2):
        if i==j:planes.append(diag[i])
        else:
            ai,bi=vectors[i];aj,bj=vectors[j]
            val=cw(ai+aj,bi+bj)
            planes.append(tuple(v-d-e for v,d,e in zip(val,diag[i],diag[j])))
    return vectors,planes

def whole(l,r):
    return arb(l).union(arb(r))

def aball(t):
    return arb(t.numerator)/t.denominator

class Flat:
    def __init__(self,model):
        ranks,self.D,raw,lam,_=model
        self.rad=arb(self.D).sqrt()
        self.data=[]
        for du,rr in enumerate(raw):
            s=1/arb(int(sum((a for a,b in rr),sp.zeros(5)).det())).root(5)
            la=[tuple((-v if du else v) for v in e) for e in lam]
            ms=power_matrices(rr,self.D)
            pp=[tuple(t+z for t,z in zip(la[i],la[j])) for i,j in combinations_with_replacement(range(3),2)]
            blocks=[(am(a)+am(b)*self.rad)*s for a,b in rr]
            self.data.append((s,la,pp,ms,blocks))
        self.table=np.load(FILE,mmap_mode='r')

    def metric(self,rect,dual=False,lower=False):
        s,la,_,_,blocks=self.data[int(dual)]
        fs=factors(la,rect)
        return sum((mat*(w.lower() if lower else w) for w,mat in zip(fs,blocks)),arb_mat(5,5))

    def packet(self,rect,vc=8,rc=3.5):
        comp=[];sums=[arb(0),arb(0)]
        for du,(s,la,pp,ms,blocks) in enumerate(self.data):
            lower=self.metric(rect,du,True)
            u,charges=enumerate_box(lower,vc,rc)
            for j,(co,wt) in enumerate(charges):
                es=pp if j else la
                tr=compound(np.array(u,dtype=object)) if j else np.array(u,dtype=object)
                qr=[]
                for forms in ms[j]:
                    for mat in forms[:(2 if self.D else 1)]:
                        m=tr.T@mat@tr
                        d=len(m)
                        assert d*d*int(abs(m).max())*int(abs(co).max())**2<2**62
                        qr.append(((co@np.array(m,dtype=np.int64))*co).sum(axis=1))
                labels,idx=np.unique(np.column_stack(qr),axis=0,return_inverse=True)
                counts=np.zeros(len(labels),np.int64)
                assert int(wt.max())*len(wt)<2**52
                np.add.at(counts,idx,wt)
                low,high=coefficients(labels,s**(j+1),self.D,self.rad)
                fs=factors(es,rect)
                qlo=np.zeros(len(labels))
                for i,f in enumerate(fs):
                    qlo=np.nextafter(qlo+np.nextafter(low[:,i]*bounds(f)[0],-np.inf),-np.inf)
                assert qlo.min()>0
                powers=np.frexp(qlo)[1]-1
                sums[j]+=sum(int(counts[powers==k].sum())*arb(2)**(-3*int(k)) for k in np.unique(powers))
                comp.append((low,high,counts,es,du,j))
        vs,ps=split_upper(*sums,vc,rc)
        v1=6*vs;v2=10*(PI*(vc+1)+1)*vs
        e1=[v1/X5,v2/X5]
        e3=[(arb(5)/4*v1+6*ps)/(X4*X5),(arb(5)/4*v2+250*ps)/(X4*X5)]
        w=[arb(5).zeta()*(a+PI*b/15) for a,b in zip(e1,e3)]
        err=np.array([[bounds(t)[1] for t in u] for u in [e3,w]])
        return comp,err

def coefficients(labels,scale,D,rad):
    # Each physical squared component is nonnegative by the orthogonal
    # exterior decomposition, including when the algebraic coefficient is zero.
    assert int(abs(labels).max())<2**52
    a=labels[:,::2] if D else labels
    if D:
        b=labels[:,1::2];l,r=bounds(rad)
        lo=np.nextafter(a+np.nextafter(b*np.where(b>=0,l,r),-np.inf),-np.inf)
        hi=np.nextafter(a+np.nextafter(b*np.where(b>=0,r,l),np.inf),np.inf)
    else:lo=hi=a
    l,r=bounds(scale)
    lower=np.maximum(0,np.nextafter(lo*l,-np.inf))
    upper=np.maximum(0,np.nextafter(hi*r,np.inf))
    upper[(a==0)&(b==0) if D else a==0]=0.
    return lower,upper

def factors(es,rect):
    x=whole(*rect[:2]);y=whole(*rect[2:])
    return [(aball(a)*x+aball(b)*y).exp() for a,b in es]

@njit(cache=True)
def add_kernel(table,cvec,kinds,wt,order):
    # cvec contains interval Q, Q_x, Q_y, Q_xx, Q_xy, Q_yy for one charge.
    # Columns hold the positive kernels selected on this rank and duality.
    acc=np.zeros((len(kinds),5,2))
    for i in range(len(wt)):
        b=cvec[i]
        for o,kind in enumerate(kinds):
            f1=phi(table,kind,1,b[0,1],False);f2=phi(table,kind,1,b[0,0],True)
            for t in range(2):
                lo,hi=mul(-f2,-f1,b[t+1,0],b[t+1,1])
                acc[o,t,0]=down(acc[o,t,0]+down(wt[i]*lo))
                acc[o,t,1]=up(acc[o,t,1]+up(wt[i]*hi))
            if order==1:continue
            hl=phi(table,kind,2,b[0,1],False)
            hh=phi(table,kind,2,b[0,0],True)
            for t in range(3):
                a=1 if t<2 else 2;c=1 if not t else 2
                el,eh=mul(b[a,0],b[a,1],b[c,0],b[c,1])
                if a==c:el=max(0.,el)
                u,v=mul(el,eh,hl,hh)
                l,h=mul(-f2,-f1,b[3+t,0],b[3+t,1])
                acc[o,t+2,0]=down(acc[o,t+2,0]+down(wt[i]*down(l+u)))
                acc[o,t+2,1]=up(acc[o,t+2,1]+up(wt[i]*up(h+v)))
    return acc

@njit(cache=True)
def norm_intervals(clo,chi,sc,ord):
    out=np.zeros((len(clo),6,2))
    for n in range(len(clo)):
        for k in range(clo.shape[1]):
            l,h=clo[n,k],chi[n,k]
            if h==0.:continue
            for j in range(3 if ord==1 else 6):
                a,b=sc[k,j,0],sc[k,j,1]
                v=down(a*(l if a>=0 else h))
                w=up(b*(h if b>=0 else l))
                out[n,j,0]=down(out[n,j,0]+v)
                out[n,j,1]=up(out[n,j,1]+w)
    return out

def derivative(table,packet,rect,order=2):
    comp,tail=packet
    e1=[arb(0) for _ in range(5)];e3=e1.copy()
    for lo,hi,wt,es,du,p in comp:
        fs=factors(es,rect)
        ext=np.empty((len(es),6,2))
        for i,((a,b),f) in enumerate(zip(es,fs)):
            for j,t in enumerate((Fraction(1),a,b,a*a,a*b,b*b)):
                ext[i,j]=bounds(aball(t)*f) if t else (0.,0.)
        qs=norm_intervals(lo,hi,ext,order)
        kinds=(np.array([5 if du else 4]) if p else np.array([1,2,0 if du else 3]))
        res=add_kernel(table,qs,kinds,wt,order)
        for i in range(2 if order==1 else 5):
            v=[whole(*t[i]) for t in res]
            if p:e3[i]+=v[0]
            else:
                e3[i]+=(v[1]-v[0]/4) if du else (v[0]-v[1]/4)
                e1[i]+=v[2]
    e3=[x/(X4*X5) for x in e3]
    w=[arb(5).zeta()*(a/X5+PI*b/15) for a,b in zip(e1,e3)]
    return np.array([[bounds(t+arb(0,float(tail[o,int(i>=2)]))) for i,t in enumerate(obj[:(2 if order==1 else 5)])] for o,obj in enumerate([e3,w])])

if __name__=='__main__':
    import sys,json
    from planespace import DATA,models
    rows=[r for r in json.loads((DATA/'strata_catalogue.json').read_text()) if r['dim']==2]
    i=int(sys.argv[1]);x,y=map(float,sys.argv[2:4]);w=float(sys.argv[4])
    v=float(sys.argv[5]) if len(sys.argv)>5 else 8
    r=float(sys.argv[6]) if len(sys.argv)>6 else 3.5
    t=perf_counter();f=Flat(models(rows[i]));rect=(x-w,x+w,y-w,y+w)
    pp=f.packet(rect,v,r);t1=perf_counter()
    print([len(c[0]) for c in pp[0]],pp[1],t1-t)
    print(derivative(f.table,pp,rect),perf_counter()-t1)

def direct_gradient(packet,xy):
    """Arb kernel derivatives at a dyadic center, avoiding interpolation width."""
    comp,tail=packet
    e1=[arb(0),arb(0)];e3=e1.copy()
    rect=(xy[0],xy[0],xy[1],xy[1])
    for lo,hi,wt,es,du,p in comp:
        fs=factors(es,rect)
        la=[[aball(v) for v in z] for z in es]
        for lows,highs,w in zip(lo,hi,wt):
            z=[whole(l,h)*s for l,h,s in zip(lows,highs,fs)]
            q=sum(z)
            dq=[int(w)*sum(a*b[j] for a,b in zip(z,la)) for j in range(2)]
            if p:
                y=2*PI*q.sqrt();ex=(-y).exp();b=ex
                if du:b+=5*ex/y*(1+3/y+6/y**2+6/y**3)
                k3=-b/q**arb('1.5')
            else:
                y=PI*q;ex=(-y).exp();j1=ex/y
                j15=(ex+(PI/y).sqrt()*y.sqrt().erfc()/2)/y
                j2=(ex+j1)/y;j25=(ex+arb('1.5')*j15)/y
                k1=-PI*(j1 if du else (ex+arb('2.5')*j25)/y)
                k3=-PI*((j25-j2/4) if du else (j2-j25/4))
                for j in (0,1):e1[j]+=k1*dq[j]
            for j in (0,1):e3[j]+=k3*dq[j]
    e3=[v/(X4*X5) for v in e3]
    wil=[arb(5).zeta()*(a/X5+PI*b/15) for a,b in zip(e1,e3)]
    return np.array([[bounds(t+arb(0,float(tail[o,0]))) for t in obj] for o,obj in enumerate((e3,wil))])
