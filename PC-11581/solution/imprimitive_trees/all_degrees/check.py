"""Verify the two remaining tree mechanisms by ordinary permutations and signed frames."""
from collections import Counter
from itertools import combinations, permutations, product as tuples
from math import factorial
from pathlib import Path
from sympy.combinatorics import Permutation, PermutationGroup

HERE=Path(__file__).resolve().parent


def mul(p,q):
    return tuple(p[x] for x in q)


def inv(p):
    a=[0]*len(p)
    for i,x in enumerate(p):a[x]=i
    return tuple(a)


def elements(rows):
    a=[tuple(range(len(rows[0])))];seen=set(a)
    for q in a:
        for p in rows:
            x=mul(p,q)
            if x not in seen:seen.add(x);a.append(x)
    return a


def path(n,r=3):
    g=[list(range(n)) for _ in range(r)]
    for i in range(n-1):g[i%2][i],g[i%2][i+1]=i+1,i
    return [tuple(p) for p in g]


def cycle(rows):
    q=tuple(range(len(rows[0])))
    for s in rows:q=mul(s,q)
    cyc=[0]
    while q[cyc[-1]]!=0:cyc.append(q[cyc[-1]])
    assert len(cyc)==len(q)
    return q,cyc


def substitute(base,d,ports):
    return [tuple(p[i]*d+ports.get((i,c),range(d))[x]
                  for i in range(len(p)) for x in range(d)) for c,p in enumerate(base)]


def pair_double(rows,c,x):
    assert rows[c][x]==x
    return [tuple(2*q[i]+(s^(j==c and i==x)) for i in range(len(q)) for s in (0,1))
            for j,q in enumerate(rows)]


def group_order(rows):
    return int(PermutationGroup([Permutation(p) for p in rows]).order())


def ten_and_frames():
    lines=iter((HERE/'ten-models.txt').read_text().splitlines())
    for line in lines:
        d,i,order=map(int,line.split())
        rows=[tuple(map(int,next(lines).split())) for _ in range(int(next(lines)))]
        group=elements(rows);assert len(group)==order
        one=tuple(range(d));cp=[q for q in group if q!=one and mul(q,q)==one]
        costs=sorted({sum(x!=y for x,y in enumerate(q))//2 for q in cp})
        small=[q for q in cp if sum(x!=y for x,y in enumerate(q))==6]
        sub=elements(small or [one]);assert len(sub)<len(group)
        print('ten',i,'order',order,'costs',costs,'cost-three elements',len(small),'generated',len(sub))
    frames=[set(),set()]
    for z in tuples((1,-1),repeat=4):frames[(z.count(-1))%2].add(z)
    num=0
    for q in permutations(range(4)):
        orb={0};i=q[0]
        while i not in orb:orb.add(i);i=q[i]
        if len(orb)!=4:continue
        for v in frames[1]:
            def apply(a):return tuple(v[i]*a[q[i]] for i in range(4))
            assert {apply(a) for a in frames[0]}==frames[1]
            assert {apply(a) for a in frames[1]}==frames[0]
            num+=1
    print('negative four-cycles exchanging the two half-coordinate frames',num)
    assert num==48


def kernel(base,fine):
    one=tuple(range(len(base[0])));identity=tuple(range(len(fine[0])))
    todo=[one];section={one:identity};back={one:identity};kern=set()
    for h in todo:
        for p,s in zip(base,fine):
            u=mul(p,h);g=mul(s,section[h])
            if u not in section:
                section[u]=g;back[u]=inv(g);todo.append(u)
            else:
                w=mul(back[u],g)
                if w!=identity:kern.add(w)
    return sorted(kern) or [identity]


def interdim(left,right):
    d=len(left[0])//2
    unseen=set(range(d*d));dim=0
    while unseen:
        v=min(unseen);unseen.remove(v);sg={v:0};todo=[v];ok=True
        for j in todo:
            x,y=divmod(j,d)
            for p,q in zip(left,right):
                h,l=p[2*x],q[2*y];u=(h//2)*d+l//2;t=sg[j]^((h^l)&1)
                if u not in sg:unseen.remove(u);sg[u]=t;todo.append(u)
                elif sg[u]!=t:ok=False
        dim+=ok
    return dim


def transpositions(d):
    ans=[]
    for i in range(d-1):
        q=list(range(d));q[i],q[i+1]=i+1,i;ans.append(tuple(q))
    return ans


def primitive_tests():
    cases=[]; summary=[]
    for d in (4,6,8,10):
        for t in (1,2,3):
            for marked_inactive in (False,True):
                base=path(t,d+2)
                ports={(j%t,2+j):p for j,p in enumerate(transpositions(d))}
                labels=substitute(base,d,ports)
                c=d+1 if marked_inactive else 2
                x=next(i for i in range(d) if labels[c][i]==i)
                fine=pair_double(labels,c,x);cycle(fine)
                gens=kernel(base,fine);bs=2*d
                locals_=[[tuple(p[j*bs+i]-j*bs for i in range(bs)) for p in gens] for j in range(t)]
                order=group_order(locals_[0]);parts=[tuple(p[2*x]//2 for x in range(d)) for p in locals_[0]]
                qorder=group_order(parts);assert qorder==factorial(d)
                rank=(order//qorder).bit_length()-1;assert order==qorder*(2**rank) and rank>=d-1
                dims=[interdim(a,b) for a in locals_ for b in locals_]
                assert dims==[int(i==j) for i in range(t) for j in range(t)]
                summary.append((d,t,rank));cases.append((fine,d,t,rank,dims))
    print('primitive quotient and signed-kernel tests (degree, blocks, flip dimension)',sorted(Counter(summary).items()))
    return cases


def four_check(rows):
    n=len(rows[0]);_,cyc=cycle(rows);t=n//4
    bl=[cyc[j::t] for j in range(t)];idx={x:(i,j) for i,w in enumerate(bl) for j,x in enumerate(w)}
    # Describe conjugates of C^(n/4) by rotation senses relative to this order.
    types={(1,)*t};todo=[(1,)*t]
    for pat in todo:
        for s in rows:
            new=[None]*t
            for j,b in enumerate(bl):
                i,x=idx[s[b[0]]];h,y=idx[s[b[1]]];assert h==i
                z=(y-x)%4;assert z in (1,3)
                new[i]=pat[j]*(1 if z==1 else -1)
            new=tuple(new)
            if new not in types:types.add(new);todo.append(new)
    # Faithful rational character equality means equality of senses on all
    # conjugates up to simultaneous inversion. C^(n/4) acts as +1 everywhere,
    # so the chosen common order already fixes the simultaneous sign.
    sigs=[tuple(p[j] for p in sorted(types)) for j in range(t)]
    labs=list(dict.fromkeys(sigs));fiber=[j for j,sig in enumerate(sigs) if sig==labs[0]];k=len(fiber)
    which={x:labs.index(sigs[j]) for j,b in enumerate(bl) for x in b}
    base=[[which[s[bl[sigs.index(l)][0]]] for l in labs] for s in rows]
    identity=tuple(range(n));root={0:identity};queue=[0]
    for a in queue:
        for p,s in zip(base,rows):
            v=p[a]
            if v not in root:root[v]=mul(s,root[a]);queue.append(v)
    sheets=[x for j in fiber for x in bl[j]]
    active=0;inverting=0
    for j,p in enumerate(base):
        for a,u in enumerate(p):
            if a!=u:continue
            h=mul(inv(root[a]),mul(rows[j],root[a]))
            active+=any(h[x]!=x for x in sheets)
            first=bl[fiber[0]]
            _,i=idx[h[first[0]]];_,l=idx[h[first[1]]]
            inverting+=(l-i)%4==3
    assert active==inverting==2
    return len(labs),k


def four_tests():
    cases=[]
    for k0 in (1,2,3,4,5,6,8):
        donor=path(4*k0)
        for b in (1,2,3,4):
            base=path(b,5)
            for roles in ((0,0),(0,b-1)):
                fine=substitute(base,4*k0,{(roles[0],2):donor[0],(roles[1],3):donor[1]})
                t,k=four_check(fine);cases.append((fine,t,k))
    print('four-sheet tests (type count, multiplicity)',sorted(Counter((t,k) for _,t,k in cases).items()))
    return cases


if __name__=='__main__':
    ten_and_frames();large=primitive_tests();small=four_tests()
    with (HERE/'test-input.txt').open('w') as f:
        for kind,case in [('P',c) for c in large]+[('R',c) for c in small]:
            rows=case[0];print(kind,len(rows[0]),len(rows),*case[1:3],file=f)
            if kind=='P':print(case[3],*case[4],file=f)
            for p in rows:print(*p,file=f)
