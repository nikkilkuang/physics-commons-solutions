"""Run both imprimitive-tree exhaustions, compare their pairs and check exact transplantability."""
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

import sympy as sp

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
DEGREES = [n for n in range(4,26) if any(n%d == 0 for d in range(2,n))]
COUNTS = re.compile(r'n (\d+) blocks (\d+) quotient trees (\d+) fiber trees (\d+) presentations (\d+)')


def free_trees(n,d):
    # Planted branches satisfy B=x(1+B)^(d-1). The root of a vertex-rooted
    # tree has d slots. Count coefficients by finite convolution.
    branch = [0]*(n+1)

    def slots(count,degree):
        values = [1]+[0]*degree
        for _ in range(count):
            values = [values[k]+sum(values[k-i]*branch[i] for i in range(1,k+1))
                      for k in range(degree+1)]
        return values[degree]

    for k in range(1,n+1):
        branch[k] = slots(d-1,k-1)
    rooted = slots(d,n-1)
    symmetric = d*branch[n//2] if n%2 == 0 else 0
    total, remainder = divmod(2*rooted+n*symmetric,2*n)
    assert remainder == 0
    return total


def decode(bits,n,reverse_colors):
    actions = [list(range(n)) for _ in range(3)]
    parents = [None]
    colors = (2,1,0) if reverse_colors else (0,1,2)
    for tile,parent in enumerate(parents):
        for c in colors:
            if c==parent:
                continue
            if bits&1:
                neighbor = len(parents)
                parents.append(c)
                actions[c][tile],actions[c][neighbor] = neighbor,tile
            bits >>= 1
    assert len(parents)==n and not bits
    return actions


def cyclic_key(actions):
    n = len(actions[0])
    order = []
    vertex = 0
    while vertex not in order:
        order.append(vertex)
        for color in (0,1,2):
            vertex = actions[color][vertex]
    assert len(order)==n and vertex==0
    loc = {v:i for i,v in enumerate(order)}
    data = bytes((loc[row[v]]-i)%n for i,v in enumerate(order) for row in actions)
    return min(data[3*k:]+data[:3*k] for k in range(n))


def integer_transplantation(source,target):
    """Give the first column of an invertible circulant, or return None."""
    n = len(source)//3
    assert len(source)==len(target)
    parent = list(range(n))

    def root(i):
        while i!=parent[i]:
            i=parent[i]
        return i

    for i in range(n):
        for j in range(n):
            for c in range(3):
                u = (i+target[3*i+c])%n
                v = (j+source[3*j+c])%n
                parent[root((i-j)%n)] = root((u-v)%n)
    parts = defaultdict(list)
    for i in range(n):
        parts[root(i)].append(i)
    groups = list(parts.values())
    z=sp.Symbol('z')
    cycle = sp.Poly(z**n-1,z)
    orbit_sums = [sp.Poly(sum(z**d for d in group),z) for group in groups]
    # The determinant at coefficients 1,t,t²,... has degree at most n(r-1).
    # It vanishes identically only if some root of unity kills every orbit sum.
    for t in range(1,n*(len(groups)-1)+2):
        weights = [t**i for i in range(len(groups))]
        polynomial = sum(weight*row for weight,row in zip(weights,orbit_sums))
        if sp.gcd(polynomial,cycle).degree()==0:
            values = [int(polynomial.nth(d)) for d in range(n)]
            for c in range(3):
                for i in range(n):
                    for j in range(n):
                        assert values[(i-j)%n] == values[(i+target[3*i+c]-j-source[3*j+c])%n]
            return values
    return None


def groups_file(path,n,reverse):
    groups=set()
    for line in path.read_text().splitlines():
        group=tuple(sorted(cyclic_key(decode(int(s),n,reverse)) for s in line.split()))
        assert len(set(group))==len(group) and len(group)>1
        assert group not in groups
        groups.add(group)
    return groups


def compile_programs(work):
    compiler=shutil.which('c++')
    build_env=os.environ.copy()
    if compiler:
        args=[compiler]
    else:
        zig=ROOT/'.software/zigstore/ziglang/zig'
        if not zig.is_file():
            raise SystemExit('A C++17 compiler is required.')
        args=[str(zig),'c++']
        build_env.update(ZIG_GLOBAL_CACHE_DIR=str(ROOT/'.software/zigcache'),
                         ZIG_LOCAL_CACHE_DIR=str(work/'compiler-cache'),TMPDIR=str(work))
    for program in ('scan','audit'):
        subprocess.run(args+['-O3','-std=c++17',str(HERE/(program+'.cpp')),'-o',str(work/program)],
                       check=True,env=build_env)


def run_degree(work,n,program):
    path=work/f'{program}-{n}.txt'
    result=subprocess.run([work/program,str(n),path],capture_output=True,text=True,check=True)
    per_block={}
    lines = result.stdout.splitlines()
    for line in lines[:-1]:
        match=COUNTS.fullmatch(line)
        assert match,line
        degree,b,q,r,total=map(int,match.groups())
        assert degree==n and n%b==0 and b not in per_block
        assert q==free_trees(b,3) and r==free_trees(n//b,b+2) and total==q*r
        per_block[b]=total
    assert sorted(per_block)==[b for b in range(2,n) if n%b==0]
    total = sum(per_block.values())
    groups = groups_file(path,n,program=='audit')
    prefix = f'n {n} total presentations {total} final candidate bucket sizes/counts'
    assert lines[-1].startswith(prefix)
    counts = dict(tuple(map(int,pair.split('/'))) for pair in lines[-1][len(prefix):].split())
    assert counts == Counter(len(group) for group in groups)
    return total,groups


def main():
    presentations=pairs=0
    with tempfile.TemporaryDirectory(prefix='verify-trees-',dir=HERE) as temporary:
        work=Path(temporary)
        compile_programs(work)
        print('tiles  presentations  exactly transplantable pairs  three-member buckets',flush=True)
        with ThreadPoolExecutor(max_workers=2) as pool:
            for n in DEGREES:
                jobs=[pool.submit(run_degree,work,n,program) for program in ('scan','audit')]
                (count,groups),(other_count,other_groups)=[job.result() for job in jobs]
                assert count==other_count and groups==other_groups
                # All candidate buckets contain two abstract diagrams at most.
                assert all(len(group)==2 for group in groups)
                for p,q in groups:
                    assert integer_transplantation(p,q) is not None
                assert len(groups)=={14:42,21:210}.get(n,0)
                print(n,count,len(groups),0,flush=True)
                presentations+=count
                pairs+=len(groups)
    print('total',presentations,pairs,0,flush=True)


if __name__=='__main__':
    main()
