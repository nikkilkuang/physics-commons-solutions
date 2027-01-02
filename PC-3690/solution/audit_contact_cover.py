"""Exact contact-face conings and Arb sign checks for the projective comparison."""
import argparse
from collections import Counter,defaultdict
from concurrent.futures import ProcessPoolExecutor,as_completed
from fractions import Fraction
from functools import lru_cache
from itertools import combinations,permutations,product
import json
from math import gcd
from time import perf_counter

from flint import arb,ctx,fmpq,fmpq_mat,fmpz_mat
import numpy as np

from area_affine import packet
from certify import PI,X2,X4,X5,CFP,XI2DER
from check_higher_comparisons import tangent
from contact_sections import BASIS,FOLDER,EDGES
from ewald import compound


FLOOR=fmpq(39,32);TOP=fmpq(11313,8000);AREA=fmpq(151,128)
UNIT=1<<55
REF=(arb('68.831070127'),arb('26.231529092'))
OUT=FOLDER/'checked'


def qmat(M):
    return fmpq_mat([[fmpq(int(x)) if isinstance(x,(int,np.integer)) else fmpq(x) for x in row] for row in M])


def exact_points():
    d=np.load(BASIS/'vertices.npz')
    raw=d['points'];labs=d['orbits']
    rr=json.loads((BASIS/'domain.json').read_text())
    return raw,[rr['orbits'][i]['type'] for i in labs]


def getmat(v):
    M=np.eye(5,dtype=np.int64)*4
    for (i,j),c in zip(EDGES,v):M[i,j]=M[j,i]=c
    return qmat(M)/4


def facet_rows():
    # Completeness of these five absolute patterns is independently checked
    # by enumerating every possible integral coordinate in [-2,2].
    rs=json.loads((BASIS/'domain.json').read_text())
    rows=[]
    for e in rs['absolute_facets']:
        for t in set(permutations(e['vector'])):
            v=np.array(t,dtype=np.int64);nz=np.flatnonzero(v)
            for signs in product((-1,1),repeat=len(nz)-1):
                w=v.copy();w[nz[1:]]*=signs;rows.append(w)
    return np.array(rows)


def check_domain(vs,simp):
    norm=facet_rows()
    cross=np.array([[u[i]*u[j] for i,j in EDGES] for u in norm])
    meets=4*(norm*norm).sum(1)[:,None]+2*cross@vs.T==4
    masks=[sum(1<<int(k) for k in np.flatnonzero(row)) for row in meets]
    X=np.column_stack([vs,np.ones(len(vs),dtype=np.int64)])
    @lru_cache(None)
    def rank(m):
        return int(fmpz_mat(X[[i for i in range(len(vs)) if m>>i&1]].tolist()).rank())
    def branch(m,ss):
        d=rank(m);assert ss and all(len(s)==d for s in ss)
        a=ss[0][0];assert m>>a&1 and all(s[0]==a for s in ss)
        if d==1:
            assert len(ss)==1 and m.bit_count()==1
            return 1
        kids={m&h for h in masks if not h>>a&1}
        valid={n for n in kids if n and rank(n)==d-1}
        groups=defaultdict(list)
        for s in ss:
            q=s[1:];mask=sum(1<<p for p in q);assert len(q)==mask.bit_count()
            who=[h for h in valid if h&mask==mask];assert len(who)==1
            groups[who[0]].append(q)
        assert set(groups)==valid
        return sum(branch(k,rows) for k,rows in groups.items())
    return branch((1<<len(vs))-1,simp)


def close_z(z):
    return int(z.upper().ceil().unique_fmpz())


def low_z(z):
    return int(z.lower().floor().unique_fmpz())


class Proposal:
    def floating_metric(self,H,d):return np.linalg.inv(H) if d else H


def physical_support(v,d):
    # The floating metric is only a proposal for integral charges and proxies.
    H=np.array(v);H=H/np.linalg.det(H)**.2
    if d:H=np.linalg.inv(H)
    finite=packet(Proposal(),H,8.0,3.65)
    c0=(-arb(1)/5-CFP)/X5
    c3=(-arb(5)/8-X2*(arb(1)/5+CFP)-XI2DER)/(X4*X5)
    cs=[c3,arb(5).zeta()*(c0+PI*c3/15)]
    cost=[[fmpq_mat(5,5),fmpq_mat(5,5)] for _ in range(2)]
    for du in (0,1):
        sample=H if not du else np.linalg.inv(H)
        r=np.rint(64*np.linalg.cholesky(sample).T).astype(np.int64)
        K=r.T@r
        assert min(r.diagonal())>0 and np.max(abs(K))<2**28
        for k in (1,2):
            raw,w=finite[2*du+k-1]
            E=K if k==1 else compound(K.astype(object))
            by=defaultdict(list);seen=set()
            for z,mu in zip(raw,w):
                v=tuple(map(int,z))
                assert next(i for i in v if i)>0 and v not in seen
                seen.add(v);g=gcd(*v)
                if k==1:
                    assert mu==1
                else:
                    assert mu==sum(j for j in range(1,g+1) if g%j==0)
                    zz=dict(zip(EDGES,v))
                    for a,b,c,e in combinations(range(5),4):
                        assert zz[a,b]*zz[c,e]-zz[a,c]*zz[b,e]+zz[a,e]*zz[b,c]==0
                q=int(z.astype(object)@E@z.astype(object))
                index=max(256 if k==1 else 128,round(Fraction(q*256,64**(2*k))))
                if index<=36*256:by[(q,index)].append((v,int(mu)))
            csum=[0,0]
            tensors=[np.zeros((5,5),dtype=object),np.zeros((5,5),dtype=object)]
            for (q,index),lines in by.items():
                mat=np.zeros((5,5),dtype=object);count=0
                for v,w0 in lines:
                    if k==1:
                        mv=np.outer(v,v).astype(object)
                    else:
                        Z=np.zeros((5,5),dtype=object)
                        for j,(a,b) in enumerate(EDGES):Z[a,b]=v[j];Z[b,a]=-v[j]
                        mv=Z@K.astype(object)@Z.T
                    mat+=w0*mv;count+=w0
                knot=arb(index)/256
                for o,(a,b) in enumerate(tangent(2*(k-1)+du,index)):
                    assert b<0
                    if k==1:al,be=a,-b
                    else:al,be=a-b*knot,-b*(knot/q).sqrt()
                    csum[o]+=count*low_z(al*UNIT)
                    tensors[o]+=close_z(be*UNIT)*mat
            for o in range(2):
                cs[o]+=arb(fmpq(csum[o],UNIT))
                cost[o][du^d]+=qmat(tensors[o])/UNIT
    return [(cs[o],cost[o][0],cost[o][1]) for o in range(2)]


def traces(A,B):
    C=A*B
    return sum((C[j,j] for j in range(C.nrows())),fmpq(0))


class Audit:
    def __init__(self,rec,center,levels):
        self.rec=rec;self.C=center;self.U=[t.inv() for t in center];self.levels=levels
        Z=[]
        for p in product(range(-2,3),repeat=5):
            if any(p) and next(x for x in p if x)>0 and gcd(*p)==1 and sum(x*x for x in p)<=7:Z.append(p)
        # This stable order is part of the index convention.
        self.tests=[qmat(np.outer(p,p)) for p in sorted(Z,key=lambda p:sum(t*t for t in p))]
        self.pool=[];self.keys={}
        self.n=0;self.counts=Counter();self.minimum=None
    def vertex(self,M):
        key=tuple(M.entries())
        if key not in self.keys:
            i=len(self.pool);self.keys[key]=i
            assert all(M[k,k]==1 for k in range(5)) and all(fmpq_mat([[M[u,v] for v in range(k)] for u in range(k)]).det()>0 for k in range(1,6))
            self.pool.append((M,M.inv(),arb(M.det()).root(5)))
        return self.keys[key]
    @lru_cache(150000)
    def tangent(self,i,j):
        return self.pool[i][2]*arb(traces(self.pool[i][1],self.pool[j][0]))/5
    @lru_cache(100000)
    def center(self,k,j):
        M,N,g=self.pool[j]
        return arb(self.levels[k])/arb(traces(self.C[k],N))-arb(traces(self.U[k],M))
    @lru_cache(100000)
    def inverse(self,k,j):return arb(FLOOR)/arb(traces(self.tests[k],self.pool[j][1]))
    @lru_cache(1800)
    def support(self,i,d):
        return physical_support(self.rec['supports'][i],d)
    @lru_cache(100000)
    def energy(self,o,d,ix,i):
        c,T,U=self.support(ix,d)[o]
        return c-REF[o],arb(traces(T,self.pool[i][0])),arb(traces(U,self.pool[i][1]))
    def leaf(self,verts,code):
        n=len(verts);C=sum((self.pool[i][0] for i in verts),fmpq_mat(5,5))/n
        c=self.vertex(C)
        origins=[*verts,c]
        lower=max(arb(1/TOP).lower(),min(self.pool[i][2].lower() for i in verts))
        upper=min(arb(1/FLOOR).upper(),min(max(self.tangent(b,i).upper() for i in verts) for b in origins))
        if code[0]=='scale':assert lower>upper;return
        if lower>upper:return
        z=code[0]
        if z=='geometry':
            assert len(code)==2
            selection=[(0,0,[],code[1])]
        else:
            assert z=='value' and len(code[2])==4
            selection=[(o,d,code[1],code[2][2*d+o]) for d in (0,1) for o in (0,1)]
        for o,d,extra,weights in selection:
            assert weights and len({k for k,w in weights})==len(weights)
            totals=[[arb(0),arb(0)] for _ in range(n)]
            for k,w in weights:
                assert type(k) is int and k>=0 and type(w) is int and w>0
                for j,i in enumerate(verts):
                    M,N,g=self.pool[i];mode=k
                    linear=arb(0);invu=arb(0)
                    if mode==0:base=g;linear=arb(-1)
                    elif mode<=len(origins):base=-self.tangent(origins[mode-1],i);linear=arb(1)
                    else:
                        mode-=len(origins)+1
                        if mode<len(self.C):base=self.center(mode,i)
                        elif mode<len(self.C)+len(self.tests):
                            base=self.inverse(mode-len(self.C),i);linear=arb(-1)
                        elif mode<len(self.C)+len(self.tests)+10:
                            a,b=EDGES[mode-len(self.C)-len(self.tests)]
                            cc=C[a,b]
                            base=-arb(1-cc*M[a,b])/arb(1-cc*cc).sqrt();linear=arb(AREA)
                        else:
                            idx=mode-len(self.C)-len(self.tests)-10
                            assert idx<len(extra)
                            base,u,l=self.energy(o,d,extra[idx],i);linear=-l;invu=-u
                    for h,t in enumerate((lower,upper)):
                        totals[j][h]+=w*(base+linear*t+invu/t)
            least=min(x.lower() for row in totals for x in row)/sum(w for k,w in weights)
            assert least>0,(self.rec['section'],verts,z,o,d,weights,least)
            val=float(least.lower())
            self.minimum=val if self.minimum is None else min(self.minimum,val)
    def visit(self,ids,code):
        self.n+=1
        if isinstance(code[0],str):
            self.counts[code[0]]+=1;self.leaf(ids,code);return
        a,b,L,R=code;assert 0<=a<len(ids) and 0<=b<len(ids) and a!=b
        m=self.vertex((self.pool[ids[a]][0]+self.pool[ids[b]][0])/2)
        c=ids.copy();c[a]=m;self.visit(c,L)
        c=ids.copy();c[b]=m;self.visit(c,R)


def replay(i):
    target=OUT/f'{i:03d}.json'
    if target.exists():return i,'saved'
    start=perf_counter();ctx.prec=135
    r=json.loads((FOLDER/'covers'/f'{i:03d}.json').read_text())
    sec=json.loads((FOLDER/'sections_7.json').read_text())['sections'][i]
    raw,types=exact_points()
    Z=np.array(sec['vectors']);D=np.array([[t[a]*t[b] for a,b in EDGES] for t in Z])
    V=np.flatnonzero((4*(Z*Z).sum(1)[:,None]+2*D@raw.T==4).all(0))
    assert np.array_equal(V,r['vertices']) and r['open']==0 and r['section']==i
    centers=[];levels=[]
    for entry in r['centers']:
        if entry[0]=='extra':
            from dual_peak import integral_match
            import sympy as sp
            _,kind,d,m=entry
            tag=integral_match(sp.Matrix(m))['lattice']
            assert tag in (('A5plus2','A5plus3') if kind else ('D5','D5dual'))
            p=qmat(m)
        else:
            j,d=entry
            assert types[j] in ('D5','A5plus2')
            p=getmat(raw[j]);kind=types[j]!='D5'
        assert d in (0,1)
        centers.append(p.inv() if d else p)
        levels.append(fmpq(6725,256) if kind else fmpq(463,16))
    a=Audit(r,centers,levels);ids=[a.vertex(getmat(raw[j])) for j in V]
    if r['whole']:
        a.visit(ids,r['whole']);simplices=0
    else:
        simplices=check_domain(raw[V],r['simplices'])
        assert simplices==len(r['simplices'])==len(r['trees'])
        for s,t in zip(r['simplices'],r['trees']):a.visit([ids[j] for j in s],t)
    assert a.n==r['nodes'] and a.counts==Counter(r['counts'])
    out=dict(section=i,lines=sec['lines'],nodes=a.n,leaves=dict(a.counts),vertices=len(ids),simplices=simplices,
             vertex_cache=len(a.pool),least_normalized_margin=a.minimum,seconds=perf_counter()-start)
    OUT.mkdir(exist_ok=True);temp=target.with_suffix('.part');temp.write_text(json.dumps(out)+'\n');temp.replace(target)
    return i,out


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--ids',nargs='*',type=int);p.add_argument('--jobs',type=int,default=1);p.add_argument('--integer-support',action='store_true');a=p.parse_args()
    if a.integer_support:
        from contact_integer_support import support as physical_support
    ids=a.ids if a.ids is not None else sorted(int(f.stem) for f in (FOLDER/'covers').glob('*.json'))
    with ProcessPoolExecutor(a.jobs) as pool:
        for f in as_completed([pool.submit(replay,j) for j in ids]):print(f.result(),flush=True)
