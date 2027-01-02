"""Rebuild the degree-31 catalogue bound and check its full certificates."""
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from tempfile import TemporaryDirectory
import argparse
import os
import shutil
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
CATALOGUE_TOTAL = {1:38806, 2:1403, 3:22, 4:4, 6:2}

def execute(args, cwd, env=None):
    p = subprocess.run(args,cwd=cwd,env=env,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    if p.returncode or any(w in p.stdout for w in ('Error,','Syntax error','Error occurred')):
        raise RuntimeError((list(map(str,args)),p.returncode,p.stdout[-4000:]))
    return p.stdout

def gap_command():
    cmd = shutil.which('gap')
    if cmd:return [cmd]
    base = ROOT/'.software'/'gapsite'/'gap'
    if not (base/'gap').is_file():raise SystemExit('GAP with the TransGrp package is required.')
    return [base/'gap','-l',base]

def compile_at(work):
    cc=shutil.which('c++')
    env=os.environ.copy()
    if cc:compiler=[cc]
    else:
        zig=ROOT/'.software'/'zigstore'/'ziglang'/'zig'
        if not zig.exists():raise SystemExit('A C++17 compiler is required.')
        compiler=[zig,'c++']
        env.update(ZIG_GLOBAL_CACHE_DIR=str(ROOT/'.software/zigcache'),ZIG_LOCAL_CACHE_DIR=str(work/'zigcache'),TMPDIR=str(work))
    for name,source in [('actions',HERE/'actions.cpp'),('fixed_word',HERE/'fixed_word.cpp'),
                        ('connectivity',ROOT/'solution/small_groups/check_geometry.cpp')]:
        execute(compiler+['-O3','-std=c++17',source,'-o',work/name],work,env)

def natural_models(path,n):
    order={};generators={}
    with path.open() as f:
        for j,line in enumerate(f,1):
            nn,i,o,k,*p=map(int,line.split())
            assert nn==n and i==j and len(p)==k*n
            rows=tuple(bytes(p[t*n:(t+1)*n]) for t in range(k))
            assert all(sorted(s)==list(range(n)) for s in rows)
            order[i]=o;generators[i]=rows
    return order,generators

def read_matches(path,n):
    with path.open() as f:
        for line in f:
            i,o,t,k,nn=map(int,line.split())
            assert nn==n and t>=2
            acts=[tuple(bytes(map(int,next(f).split())) for _ in range(k)) for j in range(t)]
            assert all(sorted(p)==list(range(n)) for a in acts for p in a)
            yield i,o,acts

def canonical(group):
    n=len(group[0]);keys=[]
    for root in range(n):
        nums={root:0};todo=[root];word=bytearray()
        for x in todo:
            for p in group:
                y=p[x]
                if y not in nums:nums[y]=len(todo);todo.append(y)
                word.append(nums[y])
        assert len(todo)==n
        keys.append(bytes(word))
    return min(keys)

def run(work,jobs):
    gap=gap_command()
    # All paths constructed by the verifier have ordinary local directory names.
    gapread=lambda p:f'Read("{p.as_posix()}");'
    raw=execute(gap+['-A','-q','-c','DEGREES:=[2..31];OUTDIR:=".";'+gapread(HERE/'export.g')],work)
    catalogue_sizes=dict(tuple(map(int,line.split())) for line in raw.splitlines() if line.strip())
    assert set(catalogue_sizes)==set(range(2,32))
    compile_at(work)
    ranges=[];models={};degree_counts={}
    for n in range(2,32):
        models[n]=natural_models(work/f'degree-{n}.txt',n)
        size=len(models[n][0]);degree_counts[n]=size
        assert size==catalogue_sizes[n]
        for lo in range(1,size+1,300):
            ranges.append((n,lo,min(size,lo+299)))
    def block(task):
        n,lo,hi=task;both=[]
        for program in ['actions','fixed_word']:
            file=work/f'{program}-{n}-{lo}.txt'
            s=execute([work/program,work/f'degree-{n}.txt',file,str(lo),str(hi)],work)
            assert s.split()[:2]==['groups',str(hi-lo+1)]
            seen={}
            for i,o,acts in read_matches(file,n):
                assert lo<=i<=hi and i not in seen
                assert o==models[n][0][i] and acts[0]==models[n][1][i]
                keys={canonical(a) for a in acts};assert len(keys)==len(acts)
                seen[i]=keys
            both.append(seen)
        assert both[0]==both[1],(n,lo)
        return n,{i:len(keys) for i,keys in both[0].items()}
    multiplicities={n:{} for n in degree_counts}
    with ThreadPoolExecutor(jobs) as pool:
        for n,entries in pool.map(block,ranges):multiplicities[n].update(entries)
    total=Counter();cases=[]
    for n,size in degree_counts.items():
        hist=Counter(multiplicities[n].values());hist[1]=size-len(multiplicities[n])
        total.update(hist)
        print('degree',n,'catalogue',size,'family sizes',dict(sorted(hist.items())),flush=True)
        cases.extend([n,i,t] for i,t in sorted(multiplicities[n].items()) if t>=3)
    assert dict(total)==CATALOGUE_TOTAL and len(cases)==28
    print('catalogue total',sum(total.values()),'family sizes',dict(sorted(total.items())),flush=True)
    (work/'candidates.g').write_text('Cases:='+str(cases)+';;\n')
    # Compute genuine stabilizer classes and build the common involutions as
    # permutations of independent ordinary right-coset actions.
    call='CASESFILE:="candidates.g";OUTDIR:=".";'+gapread(HERE/'subgroups.g')
    check=execute(gap+['-A','-q','-c',call],work)
    rows=[s for s in check.splitlines() if s.startswith('action ')]
    assert len(rows)==len(cases)
    expected=[f'{n}T{i}' for n,i,t in cases]
    assert [s.split()[1] for s in rows]==expected
    print('\n'.join(rows),flush=True)
    files=sorted(work.glob('gap-*.txt'));assert {p.stem for p in files}=={'gap-16-83','gap-16-98','gap-16-1080'}
    cuts=execute([sys.executable,HERE/'cuts.py',*files],work)
    assert 'CANDIDATE' not in cuts
    assert cuts.count('of three cuts 0')==12
    assert cuts.count('of two cuts 120 of three cuts 0')==4
    assert cuts.count('of two cuts 0 of three cuts 0')==8
    assert 'action 16 1080 960 maximal cuts generating the group [360, 360, 360, 360]' in cuts
    for ident in (83,98):
        assert f'action 16 {ident} 64 maximal cuts generating the group [0, 0, 0, 0]' in cuts
    print(cuts,end='',flush=True)
    for p in files:
        s=execute([work/'connectivity',p,'2','orders'],work)
        assert 'families 1 triples 4' in s
        if p.stem=='gap-16-1080':
            assert 'connected subsets 17280 ' in s
            assert 'generated order 96 subsets 2880' in s and 'generated order 160 subsets 14400' in s
            assert 'nonempty admissible subsets 34200 ' in s
        else:
            assert 'nonempty admissible subsets 1464 connected subsets 0' in s
        print(p.stem,s.strip(),flush=True)
    print('Exact agreement on every nontrivial labeled family. No generating planar triple through degree 31.')

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--jobs',type=int,default=6)
    args=parser.parse_args()
    with TemporaryDirectory(dir=ROOT,prefix='.degree-proof-') as d:
        run(Path(d),max(1,args.jobs))
