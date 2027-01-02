"""Replay reflection-chart records as they close, retaining independently rebuilt results."""
import argparse
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait
from functools import lru_cache
import hashlib
import json
from pathlib import Path
from time import perf_counter

import replay_pivot_coverage as replay_module
from replay_pivot_coverage import BUILD, FLAGS, OUT, compile, replay



@lru_cache(12000)
def content(path, size, mtime):
    with path.open('rb') as fp:
        return hashlib.file_digest(fp, 'sha256').hexdigest()


def digest(path):
    path=Path(path);stat=path.stat()
    return content(path,stat.st_size,stat.st_mtime_ns)


def fingerprint(f, record):
    cmd=record['command'];exe=Path(cmd[0]).name
    paths=[f,f.with_suffix('.log'),BUILD/exe]
    if exe.startswith('batch'):
        inp,pack,table,src=cmd[1:5]
        base=Path(cmd[9])
        paths += [inp,pack,table,base.with_suffix('.bin'),base.with_suffix('.txt'),base.with_suffix('.samples')]
        if src!='ROOT':paths.append(src)
        if exe in ('batch_rational','batch_vertices'):
            t=Path(inp).parent/'physical_charges.txt'
            if not t.exists():t=t.parent.parent/t.name
            paths.append(t)
    else:paths += [cmd[1],*cmd[5:8]]
    return [digest(p) for p in paths]


def check(f):
    f=Path(f).resolve()
    rec=json.loads(f.read_text())
    dest=OUT/('ten_replay_parts_pinned' if BUILD.name.endswith('_pinned') else 'ten_replay_parts')/f.relative_to(OUT)
    marks=fingerprint(f,rec)
    if dest.exists():
        x=json.loads(dest.read_text())
        if x['digests']==marks and x['nodes']==rec['nodes']:return x['nodes'],True
    n=replay(f)
    assert n==rec['nodes']
    dest.parent.mkdir(exist_ok=True,parents=True)
    tmp=dest.with_suffix('.new')
    tmp.write_text(json.dumps(dict(nodes=n,digests=marks,command=rec['command']),separators=(',',':'))+'\n')
    tmp.replace(dest)
    return n,False


def paths(provisional, radius):
    c=json.loads((OUT/f'census_10_{radius}.json').read_text())
    accepted={Path(f).resolve() for t in c['closed'] if t['nodes'] for f in t['files']}
    if provisional:
        for i,j in c['incomplete']:
            root=OUT/f'10_{i}_{j}_all_cert'
            for subdir in (f'rational_{radius}', f'vertices_{radius}'):
                for f in (root/subdir).glob('*.json'):
                    rec=json.loads(f.read_text())
                    if isinstance(rec,dict) and 'command' in rec:accepted.add(f.resolve())
            coarse=root/f'fronts_{radius}'/'coarse.json'
            if coarse.exists():accepted.add(coarse.resolve())
    else:assert not c['incomplete']
    return c,sorted(accepted)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--radius',type=int,default=300)
    p.add_argument('--build',action='store_true');p.add_argument('--provisional',action='store_true')
    p.add_argument('--pinned',action='store_true',help='use the source-identified reflection replay build')
    p.add_argument('--jobs',type=int,default=2);p.add_argument('--limit',type=int)
    p.add_argument('--workers-file',type=Path)
    p.add_argument('--long-first',action='store_true')
    a=p.parse_args()
    if a.pinned:
        from pivot_replay_build import identify, TARGET
        BUILD = replay_module.BUILD = TARGET
        identify(a.build)
    elif a.build:
        for exe in FLAGS:compile(exe)
    c,files=paths(a.provisional,a.radius)
    if a.limit:files=files[:a.limit]
    if a.long_first:
        def remaining_time(f):
            folder='ten_replay_parts_pinned' if a.pinned else 'ten_replay_parts'
            if (OUT/folder/f.relative_to(OUT)).exists():return -1
            return json.loads(f.read_text()).get('seconds',0.)
        files.sort(key=remaining_time,reverse=True)
    n=k=stored=0;at=perf_counter()
    queued=iter(files)
    with ThreadPoolExecutor(16) as pool:
        pending=set()
        while True:
            jobs=int(a.workers_file.read_text()) if a.workers_file else a.jobs
            assert 1<=jobs<=16
            while len(pending)<jobs:
                path=next(queued,None)
                if path is None:break
                pending.add(pool.submit(check,path))
            if not pending:break
            for future in wait(pending,return_when=FIRST_COMPLETED).done:
                pending.remove(future)
                num,from_cache=future.result()
                n+=num;k+=1;stored+=int(from_cache)
                if k%40==0:print(k,len(files),n,stored,round(perf_counter()-at,2),flush=True)
    if not a.provisional and not a.limit:
        assert n==c['nodes']
        z=dict(dimension=10,radius=a.radius,closed_charts=len(c['closed']),total_nodes=n,matching_records=k)
        if a.pinned:z['build']='ten_replay_build.json'
        (OUT/f'full_replay_10_{a.radius}.json').write_text(json.dumps(z)+'\n')
    print('finished',k,n,stored,round(perf_counter()-at,2),flush=True)
