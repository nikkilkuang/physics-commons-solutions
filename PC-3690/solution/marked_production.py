"""Build, traverse, and independently index the conditional Wilson least-plane comparison."""
import argparse
from concurrent.futures import ThreadPoolExecutor,as_completed
import hashlib
import json
from pathlib import Path
import re
import subprocess
import tarfile
from tempfile import TemporaryDirectory
from time import perf_counter

import numpy as np

from pivot_chart import OUT

ROOT=OUT.parents[2]
DATA=OUT.parent/'marked_tree'
BUILDS=DATA/'builds'
TARGET=ROOT/'.build'/'marked_release'
DOMAIN=OUT/'14_0_0_least'
FLAGS=['-O3','-std=c++17','-UNDEBUG','-ffp-contract=off','-march=native']


def digest(path):
    with Path(path).open('rb') as fp:return hashlib.file_digest(fp,'sha256').hexdigest()


def source_list(name,found):
    if name in found:return
    found.add(name)
    src=(ROOT/'solution'/name).read_text()
    for other in re.findall(r'^#include\s+"([^"]+)"',src,flags=re.MULTILINE):
        source_list(other,found)


def compile_build(tag,rebuild=False,entry='pivot_marked_tree.cpp'):
    assert re.fullmatch(r'[a-z0-9_]+',tag)
    assert entry in ('pivot_marked_tree.cpp','pivot_fixed_tree.cpp','pivot_pooled_tree.cpp','pivot_shifted_tree.cpp','pivot_heatshift_tree.cpp')
    BUILDS.mkdir(exist_ok=True,parents=True);dest=TARGET/tag;dest.mkdir(exist_ok=True,parents=True)
    manifest=BUILDS/(tag+'.json');pack=BUILDS/(tag+'.tar.gz')
    if not manifest.exists():
        assert not rebuild
        names=set();source_list(entry,names);names=sorted(names)
        with tarfile.open(pack,'w:gz') as tar:
            for name in names:tar.add(ROOT/'solution'/name,arcname=name,recursive=False)
        meta=dict(files={n:digest(ROOT/'solution'/n) for n in names},archive_sha256=digest(pack),flags=FLAGS)
        if entry!='pivot_marked_tree.cpp':meta['entry']=entry
    else:
        meta=json.loads(manifest.read_text());assert digest(pack)==meta['archive_sha256'] and meta['flags']==FLAGS
        assert meta.get('entry','pivot_marked_tree.cpp')==entry
    with tarfile.open(pack,'r:gz') as tar:
        assert sorted(tar.getnames())==sorted(meta['files'])
        for n in tar.getnames():
            assert re.fullmatch(r'[a-zA-Z0-9_.]+',n);b=tar.extractfile(n).read()
            assert hashlib.sha256(b).hexdigest()==meta['files'][n];(dest/n).write_bytes(b)
    exe=dest/('batch_fixed' if entry=='pivot_fixed_tree.cpp' else 'tree');compiler=ROOT/'.build/compiler/ziglang/zig'
    version=subprocess.check_output([compiler,'version'],text=True).strip()
    subprocess.run([compiler,'c++',*FLAGS,str(dest/entry),'-o',exe],check=True)
    actual=digest(exe)
    if manifest.exists():assert meta['compiler']==version and meta['original_executable']==actual
    else:
        meta.update(compiler=version,original_executable=actual)
        manifest.write_text(json.dumps(meta,indent=2)+'\n')
    print(tag,len(meta['files']),actual,flush=True)


def run_one(tag,src,start,stop,where,depth,cap,params,redo=False):
    manifest=json.loads((BUILDS/(tag+'.json')).read_text());exe=TARGET/tag/'tree'
    assert digest(exe)==manifest['original_executable']
    final=where.with_suffix('.json')
    if final.exists() and not redo:return json.loads(final.read_text())
    where.parent.mkdir(exist_ok=True,parents=True)
    with TemporaryDirectory(dir=where.parent,prefix='pending_') as td:
        tmp=Path(td)/'result'
        cmd=[str(v) for v in (exe,DOMAIN,src,start,stop,depth,cap,tmp,*params)]
        before=perf_counter();msg=subprocess.check_output(cmd,text=True);dt=perf_counter()-before
        arr=np.loadtxt(tmp.with_suffix('.tsv'),dtype=np.int64,ndmin=2)
        assert arr.shape==(stop-start,15) and np.array_equal(arr[:,0],np.arange(start,stop))
        assert np.all(arr[:,1]==2*arr[:,6:].sum(1)-1) and arr[0,4]==0 and np.array_equal(arr[1:,4],arr[:-1,5])
        assert np.array_equal(arr[:,5]-arr[:,4],arr[:,-1])
        assert tmp.with_suffix('.bin').stat().st_size==244*arr[-1,5]
        assert np.all(arr[:,4]<=arr[:,5]) and np.all(arr[:,2]<=arr[:,3])
        info=dict(tag=tag,source=str(src),first=start,stop=stop,depth=depth,cap=cap,params=params,
            nodes=int(arr[:,1].sum()),open=int(arr[-1,5]),roots_complete=int(np.count_nonzero(arr[:,-1]==0)),
            maxlevel=int(arr[:,3].max()),elapsed=dt,summary=msg.strip(),
            frontier_sha256=digest(tmp.with_suffix('.bin')),report_sha256=digest(tmp.with_suffix('.tsv')))
        if redo:
            old=json.loads(final.read_text())
            assert all(info[k]==old[k] for k in info if k!='elapsed')
            assert digest(where.with_suffix('.bin'))==info['frontier_sha256'] and digest(where.with_suffix('.tsv'))==info['report_sha256']
        else:
            for ext in ('.bin','.tsv'):tmp.with_suffix(ext).replace(where.with_suffix(ext))
            new=tmp.with_suffix('.json');new.write_text(json.dumps(info,separators=(',',':'))+'\n');new.replace(final)
        return info


def sweep(args):
    src='ROOT' if args.source=='ROOT' else Path(args.source).resolve()
    total=1 if src=='ROOT' else divmod(src.stat().st_size,244)[0]
    assert src=='ROOT' or src.stat().st_size%244==0
    end=total if args.stop is None else args.stop
    assert 0<=args.first<end<=total
    params=[args.mask,args.rounds,1,args.split,args.period,1,args.linear,args.area,args.tolerance,int(args.warm)]
    if args.vertices or args.bank:
        params.extend([int(args.vertices),args.bank])
    jobs=[(i,min(i+args.batch,end)) for i in range(args.first,end,args.batch)]
    # Disperse early measurements across the initial reduced domain.
    if args.shuffle:np.random.default_rng(369067).shuffle(jobs)
    where=DATA/args.stage
    def go(ab):
        i,j=ab
        return run_one(args.tag,src,i,j,where/f'part_{i:06d}',args.depth,args.cap,params,args.replay)
    nodes=opened=complete=done=0
    with ThreadPoolExecutor(args.jobs) as ex:
        for f in as_completed([ex.submit(go,t) for t in jobs]):
            q=f.result();nodes+=q['nodes'];opened+=q['open'];complete+=q['roots_complete'];done+=q['stop']-q['first']
            if done==end-args.first or done%max(8,8*args.batch)==0:
                print(done,end-args.first,nodes,opened,complete,flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();cmd=p.add_subparsers(dest='action',required=True)
    b=cmd.add_parser('build');b.add_argument('tag');b.add_argument('--rebuild',action='store_true')
    group=b.add_mutually_exclusive_group()
    group.add_argument('--fixed',action='store_true')
    group.add_argument('--pooled',action='store_true')
    group.add_argument('--shifted',action='store_true')
    group.add_argument('--heat',action='store_true')
    z=cmd.add_parser('run');z.add_argument('tag');z.add_argument('source');z.add_argument('stage')
    z.add_argument('--first',type=int,default=0);z.add_argument('--stop',type=int)
    z.add_argument('--depth',type=int,default=46);z.add_argument('--cap',type=int,default=2200)
    z.add_argument('--jobs',type=int,default=4);z.add_argument('--batch',type=int,default=8)
    z.add_argument('--rounds',type=int,default=22);z.add_argument('--split',type=int,default=3)
    z.add_argument('--period',type=int,default=2);z.add_argument('--linear',type=int,default=2)
    z.add_argument('--area',type=float,default=2.5);z.add_argument('--tolerance',type=float,default=.2)
    z.add_argument('--warm',action='store_true');z.add_argument('--replay',action='store_true');z.add_argument('--shuffle',action='store_true')
    z.add_argument('--vertices',action='store_true')
    z.add_argument('--mask',type=int,choices=(3,12,15),default=12)
    z.add_argument('--bank',type=int,choices=(0,1,2),default=0)
    a=p.parse_args()
    if a.action=='build':compile_build(a.tag,a.rebuild,'pivot_fixed_tree.cpp' if a.fixed else 'pivot_heatshift_tree.cpp' if a.heat else 'pivot_shifted_tree.cpp' if a.shifted else 'pivot_pooled_tree.cpp' if a.pooled else 'pivot_marked_tree.cpp')
    else:sweep(a)
