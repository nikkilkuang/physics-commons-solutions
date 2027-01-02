"""Regenerate the group inputs, two rotation checks and the small polar grids."""
import argparse
import ast
import re
from pathlib import Path
from tempfile import TemporaryDirectory
import shutil
import subprocess
import sys

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]


def execute(command,work):
    p=subprocess.run(command,cwd=work,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    if p.returncode or 'Error,' in p.stdout or 'Syntax error' in p.stdout:
        raise RuntimeError((command,p.returncode,p.stdout[-4000:]))
    return p.stdout


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--rebuild-catalogue',action='store_true')
    parser.add_argument('--jobs',type=int,default=6)
    args=parser.parse_args()
    previous=ROOT/'solution/small_degree'
    if args.rebuild_catalogue:
        transcript=execute([sys.executable,previous/'verify.py','--jobs',str(args.jobs)],ROOT)
    else:
        transcript=(previous/'verification.txt').read_text()
    pattern=r'^action ([0-9]+)T([0-9]+) order [0-9]+ index subgroups [0-9]+ equal ([0-9]+) involution subgroup [0-9]+$'
    cases=[list(map(int,match)) for match in re.findall(pattern,transcript,re.MULTILINE)]
    stored=ast.literal_eval((HERE/'models.g').read_text().split(':=',1)[1].split(';;',1)[0])
    assert sorted(cases)==sorted(stored) and len(set((n,i) for n,i,_ in cases))==28
    print('All 28 model numbers and character multiplicities match the degree-31 catalogue transcript.',flush=True)
    installed=shutil.which('gap')
    if installed:
        gap=[installed]
    else:
        base=ROOT/'.software/gapsite/gap'
        gap=[str(base/'gap'),'-l',str(base)]
    with TemporaryDirectory(dir=ROOT,prefix='.typed-proof-') as job:
        work=Path(job)
        (work/'models.g').write_text('Cases:='+str(sorted(cases))+';;\n')
        statement=f'MODELSFILE:="models.g";OUTDIR:=".";Read("{HERE}/rotation_data.g");'
        labels=execute(gap+['-A','-q','-c',statement],work)
        expected={}
        for line in labels.splitlines():
            model,free,relevant=line.split()
            n,i=map(int,model.split('T'))
            expected[n,i]=(int(free),int(relevant))
        assert len(expected)==28
        inputs=sorted(work.glob('actions-*.txt'))
        first=execute([sys.executable,HERE/'rotations.py',*inputs],work)
        rows={}
        for line in first.splitlines()[:-1]:
            n,i,order,t,free,relevant,separate,hits=map(int,line.split())
            assert (free,relevant)==expected[n,i] and hits==0
            rows[n,i]=(free,relevant,separate)
        assert rows.keys()==expected.keys()
        assert tuple(map(sum,zip(*rows.values())))==(480,150,5)
        print('Orientation cut calculation. Columns are degree, model, order, actions, free classes, eligible classes, classes passing separately on three actions, and simultaneous hits.')
        print(first.strip())
        second=execute([sys.executable,HERE/'audit.py',*sorted(work.glob('clauses-*.txt'))],work)
        clauses={}
        for line in second.splitlines()[:-1]:
            n,i,free,relevant,tests=map(int,line.split())
            assert (free,relevant)==expected[n,i]
            clauses[n,i]=tests
        assert clauses.keys()==expected.keys() and sum(clauses.values())==898
        print('Maximal-subgroup checks. Columns are degree, model, free classes, eligible classes, and unsatisfiable triple tests.')
        print(second.strip())
        polar=execute([sys.executable,HERE/'polar.py','4,3','6,2','8,2'],work)
        assert [tuple(map(int,s.split())) for s in polar.splitlines()]==[
            (4,3,418,35),(6,2,245,26),(8,2,1397,601)]
        print('Polar grid checks. Columns are sectors, bands, connected drawings modulo the labeled dihedral action, and exact pair comparisons.')
        print(polar.strip())
        print('No simultaneous generating rotation-and-mirror sign cuts. No equivalent distinct labeled polar drawings in the three check grids.')


if __name__=='__main__':
    main()
