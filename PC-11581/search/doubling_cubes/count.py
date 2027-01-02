"""Count addressed binary reflection-doubling diagrams before character tests."""
from collections import Counter
from itertools import product

def faces(depth):
    for signs in product((0,1,2),repeat=depth):
        if depth and signs[-1]==1:
            continue
        yield sum(1<<x for x in range(1<<depth)
                  if all(s==2 or ((x>>j)&1)==s for j,s in enumerate(signs)))

def run(cap):
    by=[Counter() for _ in range(cap+1)]
    masks=[list(faces(h)) for h in range(cap)]
    def visit(fixed,h):
        n=1<<h
        by[h][len(fixed)]+=1
        if h==cap:return
        all_fixed=(1<<n)-1
        for j,t in enumerate((*fixed,all_fixed)):
            for m in masks[h]:
                if m&t!=m:continue
                f=list(fixed)
                if j==len(f):f.append(all_fixed)
                f[j]^=m
                child=tuple(i|(i<<n) for i in f)
                if child.count(0)>2:continue
                if n>=2 and sum(n-x.bit_count()//2 for x in child)>4*n-4:continue
                visit(child,h+1)
    visit((),0)
    for h,v in enumerate(by):print(h,sorted(v.items()),sum(v.values()))
if __name__=='__main__':
    import sys
    run(int(sys.argv[1]))
