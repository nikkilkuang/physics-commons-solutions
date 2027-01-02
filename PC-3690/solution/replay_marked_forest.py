"""Regenerate marked-tree records using a separate build from each frozen source archive."""
import argparse
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait
from functools import lru_cache
from hashlib import file_digest
import json
from pathlib import Path
import shlex
import subprocess
import tarfile
from tempfile import TemporaryDirectory
from time import perf_counter

from marked_production import BUILDS, DATA, DOMAIN, ROOT

REPLAY=ROOT/'.build'/'marked_replay'


def digest(f):
    with Path(f).open('rb') as h:return file_digest(h,'sha256').hexdigest()


@lru_cache(16)
def executable(tag):
    meta=json.loads((BUILDS/(tag+'.json')).read_text())
    archive=BUILDS/(tag+'.tar.gz')
    assert digest(archive)==meta['archive_sha256']
    dest=REPLAY/tag;dest.mkdir(parents=True,exist_ok=True)
    ex=dest/'tree'
    compiler=ROOT/'.build/compiler/ziglang/zig'
    with tarfile.open(archive) as tar:
        assert set(tar.getnames())==set(meta['files'])
        for name,h in meta['files'].items():
            assert Path(name).name==name and file_digest(tar.extractfile(name),'sha256').hexdigest()==h
            p=dest/name
            if not p.exists() or digest(p)!=h:
                p.write_bytes(tar.extractfile(name).read())
    assert subprocess.check_output([compiler,'version'],text=True).strip()==meta['compiler']
    flags=meta['flags'];assert '-UNDEBUG' in flags and '-ffp-contract=off' in flags
    ident=dest/'build.json'
    if not ident.exists() or not ex.exists() or digest(ex)!=json.loads(ident.read_text())['executable']:
        subprocess.run([compiler,'c++',*flags,dest/meta.get('entry','pivot_marked_tree.cpp'),'-o',ex],check=True)
        ident.write_text(json.dumps(dict(executable=digest(ex),archive=digest(archive)))+'\n')
    doc=json.loads(ident.read_text());assert doc['archive']==digest(archive)
    return ex,doc['executable']


def examine(job):
    path,forest,ex,exe_hash=job
    record=json.loads(path.read_text())
    store=forest/'replay'/path.relative_to(forest)
    signature=[digest(path),exe_hash,digest(path.with_suffix('.tsv')),digest(path.with_suffix('.bin'))]
    if record['source']!='ROOT':signature.append(digest(record['source']))
    assert signature[2:4]==[record['report_sha256'],record['frontier_sha256']]
    if store.exists():
        saved=json.loads(store.read_text())
        if saved['digests']==signature:return record['nodes'],True
    with TemporaryDirectory(dir=REPLAY,prefix='traverse_') as work:
        target=Path(work)/'replayed'
        cmd=[ex,DOMAIN,record['source'],record['first'],record['stop'],record['depth'],record['cap'],
             target,*record['params']]
        result=subprocess.run(list(map(str,cmd)),capture_output=True,check=True)
        assert result.stdout.decode().strip()==record['summary'],path
        for ext in ('.tsv','.bin'):
            assert target.with_suffix(ext).read_bytes()==path.with_suffix(ext).read_bytes(),(path,ext)
    store.parent.mkdir(parents=True,exist_ok=True)
    tmp=store.with_suffix('.pending')
    tmp.write_text(json.dumps(dict(digests=signature,nodes=record['nodes']),separators=(',',':'))+'\n')
    tmp.replace(store)
    return record['nodes'],False


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--third',action='store_true');p.add_argument('--require',action='store_true')
    p.add_argument('--jobs',type=int,default=2);p.add_argument('--limit',type=int)
    a=p.parse_args();forest=DATA/'third' if a.third else DATA
    stage=forest/'continuation'
    ident=json.loads((stage/'input_identity.json').read_text())
    assert all(digest(DATA.parent/k)==h for k,h in ident['inputs'].items())
    if a.require:
        saved=json.loads((stage/'joined_records.json').read_text())
        files=[DATA/k for k,h in saved];assert all(digest(f)==z[1] for f,z in zip(files,saved))
    else:
        files=[*(forest/'root').glob('part*.json'),*(forest/'first_sweep').glob('part*.json'),
               *(stage/'parts').rglob('part*.json')]
    files=sorted(files,key=lambda f:(len(f.parts),str(f)))
    if a.limit:files=files[:a.limit]
    tags=sorted({json.loads(f.read_text())['tag'] for f in files})
    builders={t:executable(t) for t in tags}
    worker_file=forest/'replay'/'workers.txt'
    worker_file.parent.mkdir(parents=True,exist_ok=True)
    if not worker_file.exists():worker_file.write_text(str(a.jobs)+'\n')
    queue=iter(files);live={};done=nodes=cached=0;t0=perf_counter()
    with ThreadPoolExecutor(max_workers=16) as pool:
        while True:
            jobs=int(worker_file.read_text());assert 1<=jobs<=16
            while len(live)<jobs:
                f=next(queue,None)
                if f is None:break
                tag=json.loads(f.read_text())['tag']
                future=pool.submit(examine,(f,forest,*builders[tag]));live[future]=f
            if not live:break
            for future in wait(live,return_when=FIRST_COMPLETED).done:
                n,was=future.result();del live[future];nodes+=n;done+=1;cached+=was
                if done%100==0:print(done,len(files),nodes,cached,round(perf_counter()-t0,1),flush=True)
    if a.require and not a.limit:
        census=json.loads((stage/'census.json').read_text())
        assert done==census['records'] and nodes==census['nodes'] and census['terminal_unjoined']==0
        (forest/'replay'/'final.json').write_text(json.dumps(dict(nodes=nodes,records=done,
            inputs=ident['inputs'],builds={k:v[1] for k,v in builders.items()}),indent=2)+'\n')
    print('finished',done,nodes,cached,flush=True)


if __name__=='__main__':main()
