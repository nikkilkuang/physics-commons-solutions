"""Check primitive exceptions and flip characters, separately from GAP's group kernels."""
from collections import Counter, deque
from math import gcd
from pathlib import Path
import sys

from sympy.combinatorics import Permutation, PermutationGroup

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[1]))
from benchmark import POINT, LINE, involutions


def product(a,b):
    return tuple(a[x] for x in b)


def inv(p):
    a=[0]*len(p)
    for i,k in enumerate(p):a[k]=i
    return tuple(a)


def generated(gens):
    one=tuple(range(len(gens[0])));work=[one];seen={one}
    for q in work:
        for s in gens:
            z=product(s,q)
            if z not in seen:work.append(z);seen.add(z)
    return seen


def exception_checks():
    lines=iter((HERE/'models.txt').read_text().splitlines())
    for header in lines:
        d,i,order=map(int,header.split())
        def load():
            return [tuple(map(int,next(lines).split())) for _ in range(int(next(lines)))]
        base=load();sy=load()
        g=PermutationGroup([Permutation(q) for q in base])
        assert g.order()==order and g.is_primitive()
        assert all(g.contains(Permutation(q)) for q in sy)
        elements=generated(sy);one=tuple(range(d))
        assert len(elements)==order&(-order)
        invols=[q for q in elements if q!=one and product(q,q)==one]
        costs=sorted({sum(i!=v for i,v in enumerate(q))//2 for q in invols})
        if d in (7,13):
            start=invols[0];conj={start};todo=[start]
            for q in todo:
                for h in base:
                    v=product(h,product(q,inv(h)))
                    if v not in conj:conj.add(v);todo.append(v)
            assert set(invols)<=conj
            note='one involution class'
        elif d==15:
            h=g.stabilizer(0)
            assert h.derived_subgroup().order()==h.order()
            note='perfect axis stabilizer'
        else:
            assert order>2*d and 3*min(costs)>d-1
            note='three involutions exceed tree budget'
        print('primitive',d,i,'Sylow2',len(elements),'costs',costs,note)


def path(n,colors=3):
    rows=[list(range(n)) for _ in range(colors)]
    for i in range(n-1):rows[i%2][i],rows[i%2][i+1]=i+1,i
    return [tuple(p) for p in rows]


def substitute(base,d,ports):
    return [tuple(q[v]*d+ports.get((v,c),range(d))[j]
                  for v in range(len(q)) for j in range(d)) for c,q in enumerate(base)]


def canonical(rows):
    n=len(rows[0])
    def rooted(v,parent):
        return tuple((c,rooted(p[v],v)) for c,p in enumerate(rows) if p[v]!=v and p[v]!=parent)
    return min(rooted(v,-1) for v in range(n))


def quotients():
    layer={():[tuple([0])]*3}
    for n in range(1,8):
        if n in (1,3,5,7):
            for rows in layer.values():yield 'small',rows
        if n==7:break
        nt={}
        for rows in layer.values():
            for c,p in enumerate(rows):
                for v,u in enumerate(p):
                    if v!=u:continue
                    new=[list(q)+[n] for q in rows];new[c][v]=n;new[c][n]=v
                    code=canonical(new)
                    if code not in nt:nt[code]=[tuple(q) for q in new]
        layer=nt
    for d in (3,5,7,9,12,15,21):
        if d>=9:yield 'path',path(d)
        a,b,_=path(d)
        yield 'two-block',substitute(path(2),d,{(0,1):a,(1,2):b})
    for donor in (POINT,LINE):
        yield 'primitive seven',[tuple(p) for p in involutions(7,donor)]


def odd_divisors(n):
    return [i for i in range(3,n+1,2) if n%i==0]


def blocks(rows,sizes):
    n=len(rows[0]);one=tuple(range(n));q=one
    for s in rows:q=product(s,q)
    cyc=[0]
    while q[cyc[-1]]!=0:cyc.append(q[cyc[-1]])
    assert len(cyc)==n
    index=inv(cyc)
    return [d for d in sizes if all(
        all(len({index[p[x]]%(n//d) for x in cyc[i::n//d]})==1 for i in range(n//d))
        for p in rows)]


def actions(rows):
    n=len(rows[0]);one=tuple(range(n))
    points=[one];indices={one:0};arcs=[]
    for g in points:
        here=[]
        for s in rows:
            h=product(s,g)
            if h not in indices:indices[h]=len(points);points.append(h)
            here.append(indices[h])
        arcs.append(here)
    return points,arcs


def measure(rows,c,x,table):
    b=len(rows[0]);points,arcs=table
    signs=[None]*len(points);signs[0]=0
    basis={}
    for j,(g,edges) in enumerate(zip(points,arcs)):
        flip=1<<g.index(x)
        for s,k in enumerate(edges):
            v=signs[j]^(flip if s==c else 0)
            if signs[k] is None:signs[k]=v
            else:
                w=v^signs[k]
                while w:
                    i=w.bit_length()-1
                    if i not in basis:basis[i]=w;break
                    w^=basis[i]
    types=Counter(tuple((v>>j)&1 for v in basis.values()) for j in range(b))
    assert len(set(types.values()))==1
    return len(basis),len(types),next(iter(types.values()))


def examples():
    records=[];stats=Counter();examples=Counter();casefile=[]
    for tag,rows in quotients():
        b=len(rows[0]);table=actions(rows)
        qo=blocks(rows,odd_divisors(b))
        for c,s in enumerate(rows):
            for x,u in enumerate(s):
                if u!=x:continue
                # A named central-edge extension, in chronological pair/sheet order.
                fine=[tuple(2*p[v]+(a^(j==c and v==x)) for v in range(b) for a in (0,1))
                      for j,p in enumerate(rows)]
                fo=blocks(fine,odd_divisors(2*b))
                rank,t,k=measure(rows,c,x,table)
                if qo and not fo:assert k<=2 and (b%2==0 or k==1)
                record=(b,c,x,rank,t,k,int(bool(qo)),int(bool(fo)))
                records.append(record);examples[tag]+=1;stats[(int(bool(qo)),int(bool(fo)),k)]+=1
                if x==next(v for v,u in enumerate(s) if v==u) or tag!='small':
                    casefile.append((rows,c,x,record))
    (HERE/'python-table.txt').write_text(''.join(' '.join(map(str,r))+'\n' for _,_,_,r in casefile))
    with (HERE/'cases.txt').open('w') as f:
        for rows,c,x,_ in casefile:
            print(len(rows[0]),len(rows),c,x,file=f)
            for row in rows:print(*row,file=f)
    print('donor/marked ports',dict(examples),'total',len(records),'GAP comparison rows',len(casefile))
    print('nonempty odd quotient and no odd fine block, by sign multiplicity',
          {k:n for (q,f,k),n in sorted(stats.items()) if q and not f})
    print('odd fine block present, sign multiplicities',sorted({k for q,f,k in stats if f}))


def cyclic_check():
    # Integrally rotate the four changed coordinates, including cancellations mod 2.
    tested=0
    for n in range(3,129):
        if n&(-n)==n:continue
        for a in range(10):
            bit=0
            for j in (0,1,2**a,1+2**a):bit^=1<<(j%n)
            assert bit and all(((bit>>i)|(bit<<(n-i)))&((1<<n)-1)!=bit for i in range(1,n))
            tested+=1
    print('nonperiodic binary commutator supports',tested)


if __name__=='__main__':
    exception_checks();cyclic_check();examples()
