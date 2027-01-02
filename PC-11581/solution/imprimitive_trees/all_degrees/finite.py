"""Direct PΓL_2(9) and signed four-axis checks with no catalogue input."""
from collections import Counter
from itertools import permutations,product
import numpy as np


def compose(a,b):
    return tuple(a[x] for x in b)


def cycles(q):
    unused=set(range(len(q)));lens=[]
    while unused:
        a=min(unused);cur=a;n=0
        while cur in unused:unused.remove(cur);n+=1;cur=q[cur]
        lens.append(n)
    return sorted(lens)


def projective_line():
    # Represent a+b*i by a+3*b, i^2=-1 over F_3; infinity has index nine.
    def add(x,y):return (x%3+y%3)%3+3*((x//3+y//3)%3)
    def mul(x,y):
        a,b=x%3,x//3
        c,d=y%3,y//3
        return (a*c-b*d)%3+3*((a*d+b*c)%3)
    inverses={x:next(y for y in range(1,9) if mul(x,y)==1) for x in range(1,9)}
    def ratio(a,b):return 9 if not b else mul(a,inverses[b])
    group=set()
    frob=tuple(mul(mul(x,x),x) for x in range(9))+(9,)
    for a,b,c,d in product(range(9),repeat=4):
        if mul(a,d)==mul(b,c):continue
        g=tuple(ratio(add(mul(a,x),b),add(mul(c,x),d)) for x in range(9))+(ratio(a,c),)
        group.update((g,compose(g,frob)))
    costs=Counter();small=[]
    for g in group:
        cc=cycles(g)
        if max(cc)==2:
            costs[cc.count(2)]+=1
            if cc.count(2)==3:small.append(g)
    todo=[tuple(range(10))];sub=set(todo)
    for g in todo:
        for h in small:
            k=compose(h,g)
            if k not in sub:sub.add(k);todo.append(k)
    print('full projective semilinear order',len(group),'involution class-size totals by cost',sorted(costs.items()),
          'group from cost three',len(sub),'ten-cycles in that group',sum(cycles(g)==[10] for g in sub))
    assert len(group)==1440 and min(costs)==3 and len(sub)==720 and not any(cycles(g)==[10] for g in sub)


def four_groups():
    elems=[tuple(2*q[i]+(z[i]^j) for i in range(4) for j in (0,1)) for q in permutations(range(4)) for z in product(range(2),repeat=4)]
    idx={g:i for i,g in enumerate(elems)};m=len(elems);identity=idx[tuple(range(8))]
    tab=np.array([[idx[compose(a,b)] for b in elems] for a in elems],dtype=int)
    rho=next(i for i,g in enumerate(elems) if cycles(g)==[8])
    def close(gens):
        group={identity};queue=[identity]
        for a in queue:
            for h in gens:
                k=int(tab[a,h])
                if k not in group:group.add(k);queue.append(k)
        return frozenset(group)
    sub=close([rho]);work=[(sub,(rho,))];seen={sub};tally=Counter();scalar_data=[]
    for H,gens in work:
        qset={tuple(x//2 for x in elems[h][::2]) for h in H}
        if len(qset)==24:
            diagonal=[h for h in H if tuple(x//2 for x in elems[h][::2])==(0,1,2,3)]
            tally[(len(H),len(diagonal))]+=1
            if len(diagonal)==2:
                counts=set()
                for h in H:
                    p=elems[h];q=tuple(x//2 for x in p[::2])
                    if cycles(q)!=[1,1,2] or tab[h,h]!=identity:continue
                    counts.add(sum((p[2*i]&1) for i in range(4) if q[i]==i))
                assert not {0,1}<=counts
                scalar_data.append(sorted(counts))
        # Elements of each double coset generate one overgroup with H.
        rest=set(range(m))-H
        h=np.array(sorted(H))
        while rest:
            j=min(rest);a=gens+(j,);S=close(a)
            if S not in seen:seen.add(S);work.append((S,a))
            rest.difference_update(tab[tab[h,j][:,None],h].ravel().tolist())
    print('subgroups containing fixed negative four-cycle',len(seen),'with full axis action, by order and flip order',sorted(tally.items()))
    print('scalar candidates, possible negative fixed counts above a transposition',sorted(scalar_data))

if __name__=='__main__':
    projective_line();four_groups()
