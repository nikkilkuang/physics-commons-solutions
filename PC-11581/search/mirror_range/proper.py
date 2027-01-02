"""Generate explicit proper subgroups for necessary generator clauses. Check every closure."""
from pathlib import Path
from tempfile import NamedTemporaryFile
from subprocess import run
import json,sys
from screen import HERE,SEARCH,catalogue,records
sys.path.insert(0,str(SEARCH/'thirty_two_gluings'))
from action_screen import GAP,ROOT
from feasible_generators import expand

def residual():
    d={32:{35060,96713,96737,205520},36:{1931,1948,3453,5544}}
    for n,ids in d.items():
        if n==32:paths=[f.with_suffix('.txt') for f in sorted((SEARCH/'thirty_two_gluings'/'mixed-order').glob('*.log'))]
        else:paths=[f for f,c in catalogue(n) if max(c)>=3]
        for f in paths:
            for k,i,o,a in records(f):
                if i in ids:yield k,i,o,a

def get_maximals(n,i,order,actions):
    path=HERE/'maximals'/f'{n}-{i}.json'
    if not path.exists():
        gens=[[x+1 for x in p] for p in actions[0]]
        with NamedTemporaryFile('w',suffix='.g',dir=HERE) as f:
            print('SizeScreen([100000,100]);;',file=f)
            print(f'g:=Group(List({gens},PermList));;if Size(g)<>{order} then Error("order");fi;',file=f)
            print('for r in MaximalSubgroupClassReps(g) do',file=f)
            print('for m in AsList(ConjugacyClassSubgroups(g,r)) do',file=f)
            print(f'Print([Size(m),List(SmallGeneratingSet(m),w->List([1..{n}],x->x^w-1))],"\\n");',file=f)
            print('od;od;QUIT;',file=f,flush=True)
            p=run([GAP/'gap','-l',GAP,'-A','-q','-T',f.name],cwd=ROOT,capture_output=True,check=True)
        assert not p.stderr and p.stdout,p.stderr
        data=[json.loads(t) for t in p.stdout.splitlines()]
        path.write_text(json.dumps(data)+'\n')
    return json.loads(path.read_text())

def closures(n,data,order):
    iden=bytes(range(n));tail=bytes(range(n,256))
    subgroups=[]
    for size,gens in data:
        maps=[bytes(g)+tail for g in gens]
        seen={iden};walk=[iden]
        for x in walk:
            for p in maps:
                y=x.translate(p)
                if y not in seen:seen.add(y);walk.append(y)
        assert len(seen)==size<order
        subgroups.append(seen)
    return subgroups

def main():
    from collections import Counter
    for n,i,o,a in residual():
        m=get_maximals(n,i,o,a)
        sub=closures(n,m,o)
        print(n,i,o,len(m),sorted(Counter(len(s) for s in sub).items()),flush=True)
if __name__=='__main__':main()
