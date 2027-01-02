"""Independently isolate three-dimensional chart roots and certify their ambient inertia."""
import argparse
from concurrent.futures import ProcessPoolExecutor,as_completed
from functools import lru_cache
from pathlib import Path
from time import perf_counter

from flint import arb,arb_mat,ctx
import numpy as np
import sympy as sy

from ambient import bounds,certificate
from binary_support import am
from critical_flat_cover import newton
from critical_three_cover import OUT,jobs,key,read,setup,write
from critical_three_jets import Fast
from flat_derivatives import exact_logs
from lines import ball
from optimize import integer_reduce
from validated_value import evaluate_ball

NAMES=('E3','Wilson')


def inside(box,outer):
    a,b=np.asarray(box);l,h=np.asarray(outer)
    return bool(np.all(a>=l) and np.all(b<=h))


def separated(x,y):
    a,b=np.asarray(x);l,h=np.asarray(y)
    return bool(np.any(b<l) or np.any(h<a))


class Coordinates:
    """Basis for the four unnormalized forms and the inverse coordinate map."""
    def __init__(self,space):
        self.space=space
        c=space.c
        if space.mode=='flat':
            self.matrices,self.scale=c.raw[0][:2]
        else:
            B=c.lattice;K=c.K
            q=sy.zeros(5);a=c.s;b=c.r
            q[a:a+b,a+b:]=K;q[a+b:,a:a+b]=K
            self.matrices=[B.T*f*B for f in (sy.diag(c.K0,sy.zeros(b),sy.zeros(b)),
                         sy.diag(sy.zeros(a),K,sy.zeros(b)),q,sy.diag(sy.zeros(a),sy.zeros(b),K))]
            self.scale=c.scale
        A=sy.Matrix.hstack(*(m.reshape(25,1) for m in self.matrices))
        self.piv=list(A.T.rref()[1]);assert len(self.piv)==4
        self.inverse=A[self.piv,:].inv();self.project=A*self.inverse

    def weights(self,box):
        l,h=box
        z=[arb(a).union(arb(b)) for a,b in zip(l,h)]
        if self.space.mode=='flat':return [v.exp()*self.scale for v in exact_logs(self.space.c,z)]
        a,b,x=z;c=self.space.c
        e0=(-int(c.r)*(a+b)/int(c.s)).exp();p=a.exp()
        return [q*self.scale for q in (e0,p,p*x,b.exp()+p*x*x)]

    def metric(self,box,u=None):
        m=self.matrices if u is None else [u.T*g*u for g in self.matrices]
        return sum((am(g)*w for g,w in zip(m,self.weights(box))),arb_mat(5,5))

    def contains(self,matrices):
        for g in matrices:
            v=g.reshape(25,1)
            if self.project*v[self.piv,:]!=v:return False
        return True

    def pars(self,h):
        v=[h[j//5,j%5] for j in self.piv]
        q=[sum(ball(self.inverse[i,j])*v[j] for j in range(4))/self.scale for i in range(4)]
        if self.space.mode=='flat':t=[u.log() for u in q[:3]]
        else:t=[q[1].log(),(q[3]-q[2]*q[2]/q[1]).log(),q[2]/q[1]]
        z=np.array(list(map(bounds,t)))
        if not np.isfinite(z).all():return None
        return z.T.tolist()


@lru_cache(5)
def coordinate(mode,i,j):
    return Coordinates(setup(mode,i,j))


def chart_roots(mode,i,j,target):
    folder=target/key(mode,i,j);manifest=read(folder.with_suffix('.json.gz'))
    files={r[0]:folder/((r[0] or 'root')+'.json.gz') for r in manifest['records'] if r[1]=='patch'}
    complete=all(f.exists() for f in files.values())
    roots=[[],[]];open_count=0;patches=0
    for path,f in sorted(files.items()):
        if not f.exists():continue
        z=read(f);patches+=1
        assert (z['mode'],z['i'],z['j'],z['head'])==(mode,i,j,path)
        open_count+=z['open']
        for o in (0,1):
            for k,r in enumerate(z['roots'][o]):
                q=next((a for a in roots[o] if inside(r['refined'],[a['lo'],a['hi']])),None)
                if q is None:
                    assert all(separated(r['refined'],a['refined']) for a in roots[o])
                    q=dict(r);q['members']=[];roots[o].append(q)
                q['members'].append([path,k])
    return roots,complete,open_count,patches,len(files)


def re_isolate(sp,r,o):
    origin=np.array([r['lo'],r['hi']]);center=np.mean(r['refined'],axis=0)
    for radius in (None,1/1024,1/4096,1/16384,1/65536):
        l,h=origin if radius is None else (center-radius,center+radius)
        if not inside((l,h),origin):continue
        fine=sp.packet(l,h,14,6)
        m=(l+h)*.5;dg=sp.eval(fine,m,m,1)[o];jet=sp.eval(fine,l,h,2)[o]
        im=newton(l,h,dg,jet)
        if im is None:continue
        a,b,norm,C=im
        if np.any(a<=l) or np.any(b>=h) or norm>=1:continue
        rec=dict(box=[l.tolist(),h.tolist()],C=C,norm=norm,image=[a.tolist(),b.tolist()])
        for _ in range(6):
            m=(a+b)/2;dg=sp.eval(fine,m,m,1)[o];jet=sp.eval(fine,a,b,2)[o]
            z=newton(a,b,dg,jet)
            if z is None:break
            nl,nh,k,_=z;prev=max(b-a);a=np.maximum(a,nl);b=np.minimum(b,nh)
            assert np.all(a<=b)
            if max(b-a)<1.e-8 or max(b-a)>.9*prev:break
        return rec,[a.tolist(),b.tolist()]
    raise ArithmeticError(('direct re-isolation',sp.mode,sp.id,sp.chart,o,r))


def reduced(coord,box):
    h=coord.metric(box);m=np.array([[float(h[i,j].mid()) for j in range(5)] for i in range(5)])
    u=sy.Matrix(integer_reduce(m)[1]);assert abs(u.det())==1
    return coord.metric(box,u),u


def work(args):
    mode,i,j,o,r,target,*flags=args
    ctx.prec=160
    start=perf_counter();sub=target/'roots'/key(mode,i,j)
    path,jj=r['members'][0];out=sub/f'{o}_{path or "root"}_{jj}.json.gz'
    if out.exists() and not (flags and flags[0]):return 'saved',mode,i,j,o,path,jj
    sp=setup(mode,i,j);coord=coordinate(mode,i,j)
    inclusion,other=re_isolate(sp,r,o)
    l=np.maximum(other[0],r['refined'][0]);h=np.minimum(other[1],r['refined'][1])
    assert np.all(l<=h)
    extra=[]
    if max(h-l)>1.e-10:
        g=Fast(sp);pack=g.packet(l,h,17,7.5)
        for _ in range(5):
            m=(l+h)/2;image=newton(l,h,g.eval(pack,m,m,1)[o],g.eval(pack,l,h,2)[o])
            if image is None:break
            sl,sh,k,_=image;old=max(h-l)
            l=np.maximum(l,sl);h=np.minimum(h,sh)
            assert np.all(l<=h)
            extra.append([l.tolist(),h.tolist(),k])
            if max(h-l)<1.e-11 or max(h-l)>.9*old:break
    z,u=reduced(coord,(l,h));cert=None
    for vc,rc in ((12,5.25),(14,6.25),(16,7.25)):
        cert=certificate(z,NAMES[o],vc,rc,binned=True)
        if cert['negative_interval'][0]==cert['negative_interval'][1]:break
    v,counts=evaluate_ball(z,14,6.)
    value=bounds(v[1+o])
    # Evaluate at the point and use its distance to a stationary zero.
    m=(l+h)/2;point=coord.metric((m,m),u)
    a,_=evaluate_ball(point,17,7.)
    pack=sp.packet(l,h,12,5.)
    jjbox=sp.eval(pack,l,h,2)[o,3:]
    rad=[max(abs(arb(x)-arb(y)).upper(),abs(arb(x)-arb(z)).upper()) for x,y,z in zip(m,l,h)]
    delta=arb(0);k=0
    for p in range(3):
        for t in range(p,3):
            delta+=max(abs(arb(jjbox[k,0])).upper(),abs(arb(jjbox[k,1])).upper())*rad[p]*rad[t]*(1 if p!=t else arb(1)/2)
            k+=1
    vl,vh=bounds(a[1+o]+arb(0,delta.upper()))
    best=[max(vl,value[0]),min(vh,value[1])];assert best[0]<=best[1]
    rec=dict(mode=mode,i=i,j=j,o=o,name=sp.name,anchor=r['members'][0],unique=[r['lo'],r['hi']],refined=[l.tolist(),h.tolist()],
             independent=inclusion,extra_refinements=extra,gram_basis=np.array(u,int).tolist(),value=best,generic=value,center_value=bounds(a[1+o]),
             second_order_error=bounds(delta)[1],hessian=cert,cutoffs=[vc,rc],seconds=perf_counter()-start)
    write(out,rec)
    return mode,i,j,o,path,jj,best,cert['negative_interval'],round(rec['seconds'],2)


if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('mode',choices=['flat','binary']);a.add_argument('ids',type=int,nargs='*')
    a.add_argument('--jobs',type=int,default=2);a.add_argument('--out',type=Path,default=OUT)
    a.add_argument('--partial',action='store_true');a.add_argument('--limit',type=int,default=0)
    a.add_argument('--repair',action='store_true')
    p=a.parse_args();todo=[]
    for m,i,j in jobs(p.mode,p.ids):
        if not (p.out/(key(m,i,j)+'.json.gz')).exists():continue
        roots,done,op,n,N=chart_roots(m,i,j,p.out)
        if (not done or op) and not p.partial:continue
        for o in (0,1):
            for r in roots[o]:
                path,k=r['members'][0]
                file=p.out/'roots'/key(m,i,j)/f'{o}_{path or "root"}_{k}.json.gz'
                retry=False
                if p.repair and file.exists():
                    rec=read(file);lo,hi=rec['hessian']['negative_interval']
                    retry=lo!=hi and 'extra_refinements' not in rec
                if not file.exists() or retry:todo.append((m,i,j,o,r,p.out,retry))
        print('chart',m,i,j,n,N,list(map(len,roots)),op,flush=True)
    if p.limit:todo=todo[:p.limit]
    with ProcessPoolExecutor(p.jobs) as pool:
        for f in as_completed([pool.submit(work,x) for x in todo]):print(f.result(),flush=True)
