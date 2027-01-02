"""Reproduce both five-fold searches and the exact check of the sole abstract pair."""
from pathlib import Path
from subprocess import run
from shutil import which
from tempfile import TemporaryDirectory
import os,sys

ROOT=Path(__file__).resolve().parents[3]
WORK=ROOT/'search'/'doubling_cubes'
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(WORK))
from angles import read_families,solve

def command(args):
    proc=run(list(map(str,args)),cwd=ROOT,capture_output=True,text=True,check=True)
    return proc.stdout
def compile_cpp(name,dest):
    cxx=which('c++')
    cc=[cxx] if cxx else [ROOT/'.software/zigstore/ziglang/zig','c++']
    env=os.environ.copy()
    env.update(ZIG_GLOBAL_CACHE_DIR=str(ROOT/'.software/zigcache'),ZIG_LOCAL_CACHE_DIR=str(ROOT/'.software/zig-local'))
    run([*cc,'-std=c++17','-O3','-UNDEBUG',WORK/(name+'.cpp'),'-o',dest],cwd=ROOT,env=env,capture_output=True,check=True)
def group_check(path,stage):
    (k,fam),=read_families(path)
    assert k==3 and len(fam)==2
    assert all(solve([h],k) is None for h,_ in fam)
    rows=[v for _,v in fam]
    gens=[[x+1 for x in a]+[x+33 for x in b] for a,b in zip(*rows)]
    source=stage/'check.g'
    source.write_text('g:=Group(List('+str(gens)+',PermList));;\n'
        'classes:=ConjugacyClasses(g);;R:=List(classes,Representative);;\n'
        'a:=List(R,p->Number([1..32],x->x^p=x));;b:=List(R,p->Number([33..64],x->x^p=x));;\n'
        'l:=Stabilizer(g,1);;if a<>b or ForAny([33..64],x->ForAll(GeneratorsOfGroup(l),s->x^s=x)) then Error("pair");fi;\n'
        'Print("simultaneous action group order ",Size(g)," conjugacy classes ",Length(R)," equal fixed counts, nonisomorphic actions\\n");\nQUIT;\n')
    gap=ROOT/'.software/gapsite/gap'
    if gap.exists():return command([gap/'gap','-l',gap,'-A','-q','-T',source])
    return command(['gap','-A','-q','-T',source])
def main(full):
    with TemporaryDirectory(dir=WORK) as name:
        d=Path(name)
        first=WORK/'characters';second=WORK/'history_mates'
        phys=WORK/'physical-32.txt'
        if full:
            first=d/'characters';second=d/'history_mates'
            compile_cpp('characters',first);compile_cpp('history_mates',second)
            phys=d/'physical.txt'
            output=command([sys.executable,WORK/'physical.py',5,5,phys]);assert '2788' in output
            print(output,end='')
        pair=d/'pair.txt'
        report=command([first,5,pair]);assert report==(WORK/'counts-32.txt').read_text()
        assert pair.read_bytes()==(WORK/'families-32.txt').read_bytes()
        print(report,end='')
        print(group_check(pair,d),end='')
        binary=d/'physical.bin'
        print(command([sys.executable,WORK/'pack_physical.py',phys,binary]),end='')
        out=d/'mates.txt'
        report=command([second,5,out,binary]);assert report==(WORK/'physical-32-characters.txt').read_text()
        assert out.read_bytes()==b''
        print(report,end='')
if __name__=='__main__':main('--full' in sys.argv)
