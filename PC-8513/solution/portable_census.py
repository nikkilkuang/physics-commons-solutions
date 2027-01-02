"""Build the signed C reference and regenerate complete finite comparisons using standard Python."""
from argparse import ArgumentParser
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
import ctypes
from functools import cache
from hashlib import sha256
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tarfile
from zipfile import ZipFile

from finite_reference import (DATA, INNER, analyze, comparator, decode, strict_disk)
from finite_bipartite_reference import inventory as bipartite_inventory


HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
DEFAULT_BUILD=ROOT/'work/portable-reference'
SOURCE=ROOT/'sources/pynauty-2.8.8.1.tar.gz'


def build(dest,compiler):
    resolved=shutil.which(compiler)
    if resolved is None and Path(compiler).is_file():
        resolved=compiler
    if resolved is None:
        raise FileNotFoundError(f'C compiler {compiler!r}; give its path with --cc')
    cc=str(Path(resolved).resolve())
    dest.mkdir(parents=True,exist_ok=True)
    prefix='pynauty-2.8.8.1/src/nauty2_8_8/'
    with tarfile.open(SOURCE) as archive:
        members=[m for m in archive.getmembers() if m.name.startswith(prefix)]
        assert members and any(x.name==prefix+'geng.c' for x in members)
        archive.extractall(dest,members=members,filter='data')
    src=dest/prefix
    with (dest/'build.log').open('w') as log:
        def execute(args,where):
            log.write(' '.join(map(str,args))+'\n');log.flush()
            subprocess.run(args,cwd=where,stdout=log,stderr=subprocess.STDOUT,check=True)
        execute(['/bin/sh','./configure','CC='+cc],src)
        for word,names in ((32,('geng','genbg')),(64,('genquarticg',))):
            flags=[cc,'-O3',f'-DWORDSIZE={word}']
            obj=[]
            for name in ('gtools','nauty','nautil','naugraph','schreier','naurng'):
                out=dest/f'{name}-{word}.o'
                single=['-DMAXN=WORDSIZE'] if name in ('nauty','nautil','naugraph') else []
                execute([*flags,*single,'-c',name+'.c','-o',out],src)
                obj.append(out)
            for name in names:
                # genquarticg fixes its own order and word size in its source.
                single=['-DMAXN=WORDSIZE'] if word==32 else []
                execute([*flags,*single,name+'.c',*obj,'-o',dest/name],src)
        execute([cc,'-O3','-std=c11','-fPIC','-shared',HERE/'chromatic.c',HERE/'disks.c',
                 '-o',dest/'signed.so'],dest)
    print('Built geng, genbg, genquarticg and signed.so in',dest,flush=True)


@cache
def library(dest,kernel_path=None):
    lib=ctypes.CDLL(str(kernel_path or dest/'signed.so'))
    vector=ctypes.POINTER(ctypes.c_int64)
    lib.chrom_batch.argtypes=[ctypes.c_char_p,ctypes.c_int,ctypes.c_int,vector]
    lib.chrom_batch.restype=ctypes.c_int
    lib.disk_batch.argtypes=[vector,ctypes.c_int,ctypes.c_int,ctypes.POINTER(ctypes.c_uint8)]
    lib.disk_batch.restype=ctypes.c_int
    return lib


@cache
def benchmark():
    return comparator()


def check_block(raw,n,dest,exact,allow_repeated=False,coefficient_digest=None,kernel_path=None):
    lib=library(dest,kernel_path)
    stride=(n*(n-1)//2+5)//6+2
    count,rest=divmod(len(raw),stride)
    assert not rest and count
    coeff=(ctypes.c_int64*(count*(n+1)))()
    if lib.chrom_batch(raw,n,count,coeff):
        raise ArithmeticError('signed graph6 polynomial calculation failed')
    if coefficient_digest is not None:
        if sys.byteorder == 'little':
            coefficient_digest.update(bytes(coeff))
        else:
            for value in coeff:
                coefficient_digest.update(value.to_bytes(8,'little',signed=True))
    flags=(ctypes.c_uint8*count)()
    if not exact and lib.disk_batch(coeff,n,count,flags):
        raise ArithmeticError('native strict disk calculation failed')
    hist=Counter(-v for v in coeff[n-1::n+1])
    referrals=range(count) if exact else (i for i,v in enumerate(flags) if v)
    exceptions={}
    for i in referrals:
        p=tuple(coeff[i*(n+1):(i+1)*(n+1)])
        if all(strict_disk(p,*c) for c in INNER):
            continue
        code=raw[i*stride:(i+1)*stride-1].decode('ascii')
        g=decode(code)
        assert all(2<=r.bit_count()<=4 for r in g)
        try:
            whole,copies,_=analyze(g,benchmark())
        except ValueError as exc:
            raise ArithmeticError(f'Compare this graph with the isolated biclique root: {code!r}, {p}') from exc
        assert copies and whole==p
        if code in exceptions:
            assert allow_repeated and exceptions[code] == list(p)
        exceptions[code]=list(p)
    return hist,exceptions


@cache
def signature(program,lib,exact):
    h=sha256()
    for path in (program,lib,Path(__file__),HERE/'finite_reference.py'):
        h.update(path.read_bytes())
    h.update(bytes([exact]))
    return h.hexdigest()


def replay(job):
    family,n,a,i,parts,dest,out,exact,kernel_path=job
    program={'all':'geng','quartic':'genquarticg','bipartite':'genbg'}[family]
    generator=dest/program
    sig=signature(generator,kernel_path or dest/'signed.so',exact)
    prefix=f'{family}-{n}'+(f'-shore-{a}' if a else '')
    path=out/f'{prefix}-r{i}-of-{parts}.json'
    if path.is_file():
        row=json.loads(path.read_bytes())
        assert (row['family'],row['n'],row['a'],row['residue'],row['parts'],row['signature'])==(family,n,a,i,parts,sig)
        return row
    args=['-qg',str(n)] if family=='quartic' else ['-qd2D4',*([str(a),str(n-a)] if a else [str(n)])]
    stride=(n*(n-1)//2+5)//6+2
    histogram=Counter(); cases={}; graph_hash=sha256()
    with subprocess.Popen([generator,*args,f'{i}/{parts}'],stdout=subprocess.PIPE) as gen:
        while raw:=gen.stdout.read(stride*2048):
            edges,exceptional=check_block(raw,n,dest,exact,kernel_path=kernel_path)
            histogram.update(edges)
            assert not cases.keys()&exceptional.keys()
            cases.update(exceptional);graph_hash.update(raw)
        if gen.wait():
            raise ArithmeticError(('generator failed',family,n,a,i,parts))
    row=dict(family=family,n=n,a=a,residue=i,parts=parts,signature=sig,graph6_sha256=graph_hash.hexdigest(),
             by_edges={str(k):v for k,v in sorted(histogram.items())},exceptions=cases)
    tmp=path.with_suffix(f'.tmp-{os.getpid()}')
    tmp.write_text(json.dumps(row,separators=(',',':'))+'\n');tmp.replace(path)
    return row


def verify_order(family,n,a,parts,rows):
    assert sorted(r['residue'] for r in rows)==list(range(parts))
    histogram=Counter();cases={}
    for row in rows:
        assert (row['family'],row['n'],row['a'],row['parts'])==(family,n,a,parts)
        histogram.update(row['by_edges'])
        assert not cases.keys()&row['exceptions'].keys()
        cases.update(row['exceptions'])
    if family=='bipartite':
        bins,_=bipartite_inventory(a,n-a)
        expected={str(k):v for k,v in bins.items()}
        x,y=a-4,n-a-4
        if x==y==0:
            companions=1
        else:
            companions=sum(bipartite_inventory(x,y)[0].values()) if x>=2 and y>=2 else 0
        assert len(cases)==companions
    else:
        if family=='all':
            old=json.loads((DATA/'census'/f'{n:02d}.json').read_bytes())
            expected=old['by_edges']
        else:
            oldfile=DATA/'structured'/f'quartic-{n}.json'
            old=json.loads(oldfile.read_bytes()) if n>=16 else None
            counts=json.loads((DATA/'structured/quartic-counts.json').read_bytes())
            expected={str(2*n):counts[str(n)]['unlabeled']}
            companions=1 if n==8 else counts.get(str(n-8),{}).get('unlabeled',0)
            assert len(cases)==companions
        if old is not None:
            assert cases=={r['g6']:r['coeff'] for r in old['exceptions']}
    assert histogram==expected,(family,n,a,histogram,expected)
    print(family,n,(f'shore {a}' if a else ''),sum(histogram.values()),'graphs,',len(cases),'component cases.',flush=True)


def run(opt):
    first,last=opt.first,opt.last or opt.first
    upper=16 if opt.family=='all' else 19
    minimum=5 if opt.family=='quartic' else (4 if opt.family=='bipartite' else 3)
    if not minimum<=first<=last<=upper or min(opt.workers,opt.parts)<1:
        raise ValueError('invalid order interval, worker count or residue count')
    if opt.shore is not None and (opt.family!='bipartite' or first!=last):
        raise ValueError('a prescribed shore requires a single bipartite order')
    dest=opt.build_dir.resolve(); out=opt.out.resolve();out.mkdir(parents=True,exist_ok=True)
    with ProcessPoolExecutor(max_workers=opt.workers) as pool:
        for n in range(first,last+1):
            shores=[None]
            if opt.family=='bipartite':
                shores=[a for a in range(2,n//2+1) if n-a<=2*a]
                if opt.shore is not None:
                    if opt.shore not in shores:
                        raise ValueError('infeasible smaller shore')
                    shores=[opt.shore]
            for a in shores:
                parts=opt.parts if n>=10 and (opt.family!='quartic' or n>=16) else 1
                jobs=((opt.family,n,a,i,parts,dest,out,opt.exact_schur,opt.library) for i in range(parts))
                verify_order(opt.family,n,a,parts,list(pool.map(replay,jobs)))


def verify_one_residue(opt):
    """Regenerate one complete original residue, including each unflagged polynomial."""
    n, a = opt.order, opt.shore
    if opt.family == 'all' and n in (15, 16) and a is None:
        parts = 128 if n == 15 else 2048
        archive_path = DATA / 'census' / f'{n}-residues.zip'
        filename = f'd2D4-{n}-{opt.index}-of-{parts}.json'
    elif opt.family == 'quartic' and n in (16, 17, 18, 19) and a is None:
        parts = {16:48, 17:192, 18:192, 19:1024}[n]
        archive_path = DATA / 'structured' / 'quartic-residues-through-19.zip'
        if not archive_path.exists() and n <= 18:
            archive_path = DATA / 'structured' / 'quartic-residues-through-18.zip'
        filename = f'quartic-{n}-{opt.index}-of-{parts}.json'
    elif opt.family == 'bipartite' and n in (17, 18, 19) and a is not None and 7 <= a <= n-a <= 2*a:
        parts = 128 if a == 9 else 16
        archive_path = None
        filename = f'{a}-{n-a}-r{opt.index:03d}-{parts:03d}.json'
    else:
        raise ValueError('No ordinary archived residue for this family, order and shore.')
    if not 0 <= opt.index < parts:
        raise ValueError(f'Residue index must be in [0, {parts}).')
    if archive_path is None:
        expected = json.loads((DATA / 'structured/rectangular-bipartite/residues' / filename).read_bytes())
    else:
        with ZipFile(archive_path) as archive:
            expected = json.loads(archive.read(filename))
    directory = opt.out.resolve()
    directory.mkdir(parents=True, exist_ok=True)
    row = replay((opt.family, n, a, opt.index, parts, opt.build_dir.resolve(), directory, opt.exact_schur, opt.library))
    edges = {str(k): v for k,v in enumerate(expected['by_edges']) if v}
    assert row['by_edges'] == edges
    if opt.family == 'bipartite':
        assert not expected['exceptional']
        assert sorted(row['exceptions']) == sorted(expected['components'])
    else:
        assert row['exceptions'] == {e['g6']: e['coeff'] for e in expected['exceptional']}
    print(opt.family, n, f'{opt.index}/{parts}', sum(edges.values()),
          'graphs,', len(row['exceptions']), 'biclique-component cases.', flush=True)


if __name__=='__main__':
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('--build-dir',type=Path,default=DEFAULT_BUILD)
    sub=parser.add_subparsers(dest='mode',required=True)
    setup=sub.add_parser('build')
    setup.add_argument('--cc',default='cc')
    check=sub.add_parser('run')
    check.add_argument('family',choices=('all','quartic','bipartite'))
    check.add_argument('first',type=int)
    check.add_argument('last',nargs='?',type=int)
    check.add_argument('--shore',type=int)
    check.add_argument('--workers',type=int,default=1)
    check.add_argument('--parts',type=int,default=16)
    check.add_argument('--out',type=Path,required=True)
    check.add_argument('--exact-schur',action='store_true')
    check.add_argument('--library',type=lambda s:Path(s).resolve(),help='Select a source-built chrom_batch and disk_batch library.')
    one = sub.add_parser('residue', help=verify_one_residue.__doc__)
    one.add_argument('family', choices=('all', 'quartic', 'bipartite'))
    one.add_argument('order', type=int)
    one.add_argument('index', type=int)
    one.add_argument('--shore', type=int)
    one.add_argument('--out', type=Path, required=True)
    one.add_argument('--exact-schur', action='store_true')
    one.add_argument('--library',type=lambda s:Path(s).resolve(),help='Select a source-built chrom_batch and disk_batch library.')
    opt=parser.parse_args()
    if not __debug__:
        parser.error('run with assertions enabled')
    if opt.mode=='build':
        build(opt.build_dir.resolve(),opt.cc)
    elif opt.mode=='residue':
        verify_one_residue(opt)
    else:
        run(opt)
