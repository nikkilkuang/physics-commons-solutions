"""Independent lattice-index, chart, box, D-ball, and direct energy checks for real blocks."""
import argparse
import gzip
import json
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from itertools import combinations,product
from math import gcd,prod
from pathlib import Path

import numpy as np
import sympy as sp
from flint import arb,arb_mat,ctx
from sympy.matrices.normalforms import hermite_normal_form

from ambient import bounds,wedge
from binary_support import am
from box_charges import enumerate_box
from check_four import coord_bounds
from check_higher_comparisons import tangent
from certify import X2,X4,X5,PI,CFP,XI2DER
from ewald import compound
from flat_support import DATA,REF,STABLE
from four_charts import missing
from lines import ball
from real_block_charts import RealChart,centering,factor_file


def verify_family(row,cat):
    blocks=list(map(sp.Matrix,row['blocks'])); groups=row['groups'];starts=np.cumsum([0]+[b.rows for b in blocks]);B=centering(cat)
    basis=[]
    for i,K in enumerate(blocks):
        p=sp.zeros(5);p[starts[i]:starts[i+1],starts[i]:starts[i+1]]=K;basis.append(p)
    pairs=[(i,j) for g in groups for i,j in combinations(g,2)]
    for i,j in pairs:
        # Square of the sum of two coordinate functionals supplies the cross term.
        v=sp.zeros(5,1);v[starts[i]]=v[starts[j]]=1;basis.append(v*v.T)
    span=sp.Matrix.hstack(*[(B.T*m*B).reshape(25,1) for m in basis]);orig=sp.Matrix.hstack(*[sp.Matrix(m).reshape(25,1) for m in cat['forms']]);dim=cat['dim']
    assert span.rank()==orig.rank()==span.row_join(orig).rank()==dim+1
    orb=list(map(sp.Matrix,row['orbit']));assert orb[0]==hermite_normal_form(B) and len(set(map(tuple,orb)))==len(orb)
    gens=list(map(sp.Matrix,row['generators']));n=5
    for ii,jj in pairs:
        i,j=starts[ii],starts[jj];g=sp.eye(n);g[i,j]=1
        s=sp.eye(n);s[i,i]=s[j,j]=0;s[i,j]=-1;s[j,i]=1
        f=sp.eye(n);f[i,i]=-1;k=sp.eye(n);k[j,j]=-1
        assert all(a in gens for a in (s,g,f,k))
    for a,col in zip(gens,zip(*row['transitions']),strict=True):
        assert set(col)==set(range(len(orb)))
        for v,j in zip(orb,col,strict=True):
            u=(a*v).inv()*orb[j];assert abs(u.det())==1 and all(q.is_Integer for q in u)
    for j,d in enumerate(row['maps']):
        g=sp.Matrix(d['physical']);u=sp.Matrix(d['integral']);i=d['rep'];assert i in row['representatives']
        assert abs(g.det())==abs(u.det())==1 and orb[j]==g*orb[i]*u and all(q.is_Integer for q in [*g,*u])
        per=[basis[:len(blocks)].index(g.T*K*g) for K in basis[:len(blocks)]]
        assert sorted(per)==list(range(len(blocks)))
        assert set(tuple(per[v] for v in group) for group in groups)==set(map(tuple,groups))
        for k,(i0,j0) in enumerate(pairs):
            a,b=per[i0],per[j0];assert (a,b) in pairs
            assert g.T*basis[len(blocks)+k]*g==basis[len(blocks)+pairs.index((a,b))]
    return len(orb),sum(len(col) for col in row['transitions'])


def compare_constraints(m):
    B=m.b;rows=list(range(5));st=np.cumsum([0]+list(m.ranks));j=0
    for ds in product(*(range(len(g)+1) for g in m.groups)):
        active={i for d,g in zip(ds,m.groups) for i in g[:d]};coords=[k for i in active for k in range(st[i],st[i+1])];k=len(coords)
        if k in (0,5):continue
        other=[i for i in rows if i not in coords];gcd_minor=0
        for ids in combinations(rows,len(other)):gcd_minor=gcd(gcd_minor,abs(int(B[other,ids].det())))
        index=abs(int(B.det()))//gcd_minor;assert index*gcd_minor==abs(int(B.det()))
        raw=index**2*prod(m.blocks[i].det() for i in active)
        coef=sum((m.slopes[i]*m.ranks[i] for i in active),np.zeros(m.n,int));a,b=m.bounds_poly[j];j+=1
        assert np.array_equal(coef,a) and arb(b)<(STABLE**2/(m.scale**k*ball(raw))).log()
    for gp in m.groups:
        for l,h in zip(gp,gp[1:]):
            a,b=m.bounds_poly[j];j+=1;assert np.array_equal(a,m.slopes[h]-m.slopes[l]) and arb(b)<(arb(3)/4).log()
    assert j==len(m.bounds_poly)
    return coord_bounds(m)


class Audit:
    def __init__(self,m,marks):
        self.m=m;self.r=m.ranks;self.n=m.n;self.loglam=[tuple(map(int,x)) for x in m.slopes]
        D=sp.eye(5)
        for i in range(4):D[i+1,i]=-1
        D[:,4]=sp.Matrix([0,0,0,1,1]);self.marks=[]
        for c in marks:
            T=sp.Matrix(c['basis']);raw=sp.Matrix(c['raw']);assert abs(T.det())==1 and T.T*raw*T==D.T*D
            self.marks.append([raw,int(c['dual'])]);assert c['dual'] in (0,1)

    @lru_cache(2500)
    def exps(self,logs):
        return [(sum((int(c)*arb(x) for c,x in zip(l,logs)),arb(0))).exp() for l in self.loglam]

    @lru_cache(1700)
    def sector(self,shear,du):
        m=self.m;X=sp.eye(5)
        for (i,j),v in zip(m.axes,shear):X[i,j]=sp.Rational(float(v))
        v=X*m.b
        if du:v=v.inv().T
        out=[];off=0
        for K in m.blocks:
            y=v[off:off+K.rows,:];off+=K.rows
            out.append(y.T*(K.inv() if du else K)*y)
        return out

    @lru_cache(8000)
    def trace_sector(self,shear,idx):
        C,rev=self.marks[idx];out=[]
        for du in (0,1):
            a=C.inv() if du==rev else C;sc=arb(4).root(5)**(1 if du==rev else -1)*self.m.scale**(1-2*du)
            # Whole scalar contractions in exact rational arithmetic, including both trace signs of off-diagonals.
            out.extend(bounds(sc*ball((a*v).trace()))[1] for v in self.sector(shear,du))
        assert min(out)>=0
        return out

    @lru_cache(30000)
    def positive_log(self,x):
        E=self.exps(x);return [bounds(v)[1] for v in E]+[bounds(1/v)[1] for v in E]

    def distance(self,lo,hi,i):
        V=np.array([self.positive_log(z) for z in product(*zip(lo[:self.n],hi[:self.n]))]);Y=np.array([self.trace_sector(z,i) for z in product(*zip(lo[self.n:],hi[self.n:]))]);u=float((V@Y.T).max())
        cap=arb(u)*(1+arb(2)**-42)-10;assert cap < (arb(51)/256)**2
        return bounds(cap)[1]

    def gram(self,w,u,du):
        ex=self.exps(tuple(w));c=self.m.scale**(1-2*du)
        return sum((am(M)*(c*(e if not du else 1/e)) for e,M in zip(ex,self.sector(tuple(u),du))),arb_mat(5,5))

    def lower(self,lo,hi):
        # Fresh exact Pluecker packet and direct complete Gram matrices at corners.
        mid=(lo+hi)/2;terms=[];one=(-arb(1)/5-CFP)/X5;three=(-arb(5)/8-X2*(arb(1)/5+CFP)-XI2DER)/(X4*X5)
        const=[three,arb(5).zeta()*(one+PI*three/15)]
        for du in (0,1):
            m=self.gram(mid[:self.n],mid[self.n:],du);U,sets=enumerate_box(m,10,4.5)
            for p,(z,wt) in enumerate(sets,1):
                a=U if p==1 else compound(U);mat=m if p==1 else wedge(m)
                assert z.shape[1]*int(abs(z).max())*int(abs(a).max())<2**38
                v=z@a.T;midmat=np.array([[float(x.mid()) for x in row] for row in mat.tolist()]);q=((v@midmat)*v).sum(axis=1)
                ids=np.maximum(256 if p==1 else 128,np.rint(256*q)).astype(int)
                k=2*(p-1)+du;pieces=[arb_mat(mat.nrows(),mat.nrows()) for _ in range(2)]
                for n in np.unique(ids):
                    ix=ids==n;ww=wt[ix];xx=v[ix];mass=int(ww.sum());assert mass*int(abs(xx).max())**2<2**53
                    A=am(sp.Matrix((xx.T*ww)@xx))
                    for o,(alpha,negative) in enumerate(tangent(k,int(n))):
                        const[o]+=alpha*mass;pieces[o]+=negative*A
                terms.append((du,p,pieces))
        low=np.full(2,np.inf)
        for w in product(*zip(lo[:self.n],hi[:self.n])):
            for x in product(*zip(lo[self.n:],hi[self.n:])):
                H=[self.gram(w,x,du) for du in (0,1)];v=list(const)
                for du,p,ps in terms:
                    G=H[du] if p==1 else wedge(H[du])
                    for o in (0,1):v[o]+=sum((G[i,j]*ps[o][j,i] for i in range(G.nrows()) for j in range(G.nrows())),arb(0))
                low=np.minimum(low,[bounds(z)[0] for z in v])
        return low


def halves(m,lo,hi):
    length=(hi-lo)**2*np.r_[m.ranks[:-1]+m.ranks[:-1]**2,np.full(m.t,2)]
    k=np.argmax(length);x=(lo[k]+hi[k])/2;a=hi.copy();b=lo.copy();a[k]=b[k]=x
    return (lo,a),(b,hi)


def check_task(task):
    dim,i,j,row,folder,ns,*prefixopt=task;m=RealChart(row,j);cert=compare_constraints(m)
    prefix=prefixopt[0] if prefixopt else ''
    f=folder/f'chart_{i:02d}_{j:02d}_{prefix or "root"}.json.gz'
    with gzip.open(f,'rt') as src:z=json.load(src)
    assert z['id']==m.name and z['chart']==j and z['prefix']==prefix and np.array_equal(m.box,z['box'])
    audit=Audit(m,z['centers']);leaves={r[0]:r[1:] for r in z['leaves']};assert len(leaves)==len(z['leaves'])
    strict=[(min(np.array(v[1:])-REF),k) for k,v in leaves.items() if v[0]=='value'];strict.sort();samples=set()
    if strict:
        samples.update(k for a,k in strict[:ns]);samples.update(strict[int(t*(len(strict)-1))][1] for t in (.31,.81))
    count=Counter();nn=0;cells=[];maxrad=0.;minv=np.full(2,np.inf);starts=m.box
    def visit(path,lo,hi):
        nonlocal nn,maxrad,minv
        nn+=1
        if path not in leaves:
            assert len(path)<61
            for bit,(l,h) in enumerate(halves(m,lo,hi)):visit(path+str(bit),l,h)
            return
        v=leaves[path];k=v[0];count[k]+=1
        if k=='stable':
            a,t=m.bounds_poly[v[1]];u=sum((b*arb(h if b>0 else l) for b,l,h in zip(a,lo[:m.n],hi[:m.n])),arb(0));assert u<=arb(t)
        elif k=='pivot':
            t=v[1];a,b=m.pairs[t];l=m.slopes[b]-m.slopes[a];ex=sum((int(c)*arb(h if c>0 else l0) for c,l0,h in zip(l,lo,hi)),arb(0))
            assert ex.exp()+max(arb(lo[m.n+t])**2,arb(hi[m.n+t])**2)<1
        elif k=='D':
            assert v[2]<(51/256)**2;maxrad=max(maxrad,audit.distance(lo,hi,v[1]))
        else:
            assert k=='value' and np.all(np.array(v[1:])>REF);minv=np.minimum(minv,v[1:])
            if path in samples:cells.append((lo.copy(),hi.copy(),path))
    if np.all(starts[1]>=starts[0]):
        for bit in prefix:starts=halves(m,*starts)[int(bit)]
        visit(prefix,*starts)
    assert nn==z['nodes'] and count==Counter(z['stats']) and sum(count.values())==len(leaves)
    external=[]
    for lo,hi,path in cells:
        queue=[(lo,hi,0)];parts=0;lower=np.full(2,np.inf)
        while queue:
            l,h,dep=queue.pop();a=audit.lower(l,h)
            if np.all(a>REF):parts+=1;lower=np.minimum(lower,a)
            else:
                assert dep<8,(i,j,path,a);queue.extend((ll,hh,dep+1) for ll,hh in halves(m,l,h))
        external.append(dict(path=path,parts=parts,lower=lower.tolist()))
    return dict(family=i,chart=j,prefix=prefix,nodes=nn,counts=dict(count),centers=len(z['centers']),coordinate_bounds=cert,minimum_recorded=list(minv) if strict else [],
                maximum_D_squared=maxrad,alternate=external)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--dim',type=int,default=6);p.add_argument('--jobs',type=int,default=2);p.add_argument('--samples',type=int,default=1);p.add_argument('--available',action='store_true');a=p.parse_args();ctx.prec=150
    families=json.loads(factor_file(a.dim).read_text());cats=missing(a.dim);folder=DATA/('six_real_covers' if a.dim==6 else f'real_covers_{a.dim}')
    outdir=DATA/f'real_check_{a.dim}';outdir.mkdir(exist_ok=True);jobs=[];total=0
    for i,(row,cat) in enumerate(zip(families,cats,strict=True)):
        verify_family(row,cat)
        for j in row['representatives']:
            total+=1;target=outdir/f'{i}_{j}.json'
            if target.exists():continue
            if (folder/f'chart_{i:02d}_{j:02d}_root.json.gz').exists():jobs.append((a.dim,i,j,row,folder,a.samples))
            elif not a.available:raise RuntimeError(('missing',i,j))
    with ProcessPoolExecutor(a.jobs) as pool:
        for d in pool.map(check_task,jobs):
            (outdir/f"{d['family']}_{d['chart']}.json").write_text(json.dumps(d,separators=(',',':'))+'\n');print(d['family'],d['chart'],d['nodes'],len(d['alternate']),flush=True)
    print('records',len(list(outdir.glob('*.json'))),'expected',total,flush=True)
