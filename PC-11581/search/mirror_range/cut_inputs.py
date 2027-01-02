"""Export in a different involution order, independently verify which elements are central."""
from concurrent.futures import ThreadPoolExecutor,as_completed
from subprocess import run
from proper import HERE,residual,get_maximals,closures
from geometry_export import involutions
import sys
def one(row):
    n,i,o,a=row;dest=HERE/'maximals'/f'cuts-{n}-{i}.in'
    inv=involutions(o,a);first=[p[:n] for p in inv]
    cen=[j for j,p in enumerate(first)
         if all(all(p[g[x]]==g[p[x]] for x in range(n)) for g in a[0])]
    assert len(cen)<=1;central=next(iter(cen),-1)
    proper=closures(n,get_maximals(n,i,o,a),o)
    cuts={tuple(j for j,p in enumerate(first) if p not in g) for g in proper}
    with dest.open('w') as f:
        print(n,len(inv),len(a),central,len(cuts),file=f)
        for h in range(len(a)):
            for p in inv:print(*p[h*n:(h+1)*n],file=f)
        for c in sorted(cuts):print(len(c),*c,file=f)
    out=run([HERE/'cut_search',dest],check=True,capture_output=True)
    assert not out.stderr
    target=dest.with_suffix('.txt');target.write_bytes(out.stdout)
    rows=out.stdout.decode().splitlines()
    assert len(rows)==len(a)*(len(a)-1)*(len(a)-2)//6 and all(z.endswith(' ends 0') for z in rows)
    return n,i,len(rows),sum(int(z.split()[5]) for z in rows),sum(int(z.split()[7]) for z in rows)
if __name__=='__main__':
    with ThreadPoolExecutor(int(sys.argv[1])) as pool:
        jobs=[pool.submit(one,a) for a in residual()]
        for job in as_completed(jobs):print(*job.result(),flush=True)
