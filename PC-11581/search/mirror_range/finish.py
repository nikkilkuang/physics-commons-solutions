"""Verify the mixed-order and degree-36 exclusions, using explicit alignments of block stabilizers."""
from collections import Counter
from itertools import combinations
from pathlib import Path
from subprocess import run
from tempfile import NamedTemporaryFile
import json,sys
from screen import HERE,SEARCH,catalogue,records
from action_screen import GAP,ROOT
sys.path.insert(0,str(SEARCH/'forty_gluings'))
from involution_check import subgroup_size,closure

def inverse(p):return bytes(sorted(range(len(p)),key=p.__getitem__))
def mul(p,q):return p.translate(q+bytes(range(len(q),256)))
def restrict_return(actions,cols,fs):
    n=len(fs[0]);q=max(fs[0])+1;k=len(actions[0])
    fs=[bytes(h) for h in fs]
    assert 1<q<n and n//q<=31
    by=[tuple(i for i,x in enumerate(fs[0]) if x==b) for b in range(q)]
    assert all(len(xs)*q==n for xs in by)
    gen=[bytes(fs[0][p[bb[0]]] for bb in by) for p in actions[cols[0]]]
    for f,j in zip(fs,cols):
        assert set(f)==set(range(q)) and all(gen[h][f[x]]==f[actions[j][h][x]] for h in range(k) for x in range(n))
    root=bytes(range(n));trans={0:tuple(root for _ in cols)};walk=[0]
    for b in walk:
        for h,g in enumerate(gen):
            v=g[b]
            if v not in trans:
                trans[v]=tuple(mul(p,actions[c][h]) for p,c in zip(trans[b],cols))
                walk.append(v)
    assert len(walk)==q
    fibers=[tuple(x for x in range(n) if f[x]==0) for f in fs]
    ret=set()
    for b in range(q):
        for h,g in enumerate(gen):
            triple=[]
            for j,c in enumerate(cols):
                p=mul(mul(trans[b][j],actions[c][h]),inverse(trans[g[b]][j]))
                row=bytes(fibers[j].index(p[x]) for x in fibers[j]);triple.append(row)
            ret.add(tuple(triple))
    r=len(fibers[0]);ident=bytes(range(3*r))
    gens={b''.join(bytes(a+j*r for a in part) for j,part in enumerate(t)) for t in ret}
    group=closure(gens,3*r)
    for e in group:
        counts=[sum(e[j*r+x]==j*r+x for x in range(r)) for j in range(3)]
        assert counts[0]==counts[1]==counts[2]
    return q,r,len(group)

def all_sets():
    for p in sorted((SEARCH/'thirty_two_gluings'/'mixed-order').glob('*.log')):
        yield from (row for row in records(p.with_suffix('.txt')) if len(row[3])>=3)
    for p,d in catalogue(36):
        if max(d)>=3:yield from (row for row in records(p) if len(row[3])>=3)

def main():
    counts=Counter();cases=Counter();witnesses=Counter();extra={}
    for n,i,order,acts in all_sets():
        triples=set(combinations(range(len(acts)),3));reasons=Counter()
        if n==32:
            doc=SEARCH/'thirty_two_gluings'/'block-witnesses'/f'{i}.json'
            for cols,small,maps in json.loads(doc.read_text()):
                cols=tuple(cols)
                assert cols in triples
                q,r,g=restrict_return(acts,cols,maps);assert q==small
                witnesses[n,r,g]+=1;triples.remove(cols);reasons['common smaller types']+=1
        if triples:
            inv,sub=subgroup_size(acts[0],n,order)
            if sub<order:
                reasons['proper involution subgroup']+=len(triples)
                extra[n,i]=('involutions',inv,sub);triples.clear()
            else:
                group=closure(acts[0],n)
                center=tuple(p for p in group if all(mul(p,h)==mul(h,p) for h in acts[0]))
                if len(center)>2:
                    extra[n,i]=('center',len(center),sub)
                    reasons['central rotation']+=len(triples);triples.clear()
        if triples:
            z=(HERE/'maximals'/f'solver-{n}-{i}.txt').read_text().splitlines()
            d=(HERE/'maximals'/f'cuts-{n}-{i}.txt').read_text().splitlines()
            assert len(z)==len(d)==len(acts)*(len(acts)-1)*(len(acts)-2)//6
            for cols in triples:
                assert any(str(cols)+' unsat ' in row for row in z)
                pre='triple '+' '.join(map(str,cols))+' '
                assert any(row.startswith(pre) and row.endswith(' ends 0') for row in d)
            reasons['no common planar generating set']+=len(triples)
        assert sum(reasons.values())==len(acts)*(len(acts)-1)*(len(acts)-2)//6
        for why,num in reasons.items():counts[n,why]+=num
        cases[n]+=1
        print(n,i,order,len(acts),sorted(reasons.items()),extra.get((n,i),''),flush=True)
    print('multiple-action models',sorted(cases.items()),'decisions',sorted(counts.items()))
    print('explicit common-type checks (degree,fiber size,simultaneous return group)',sorted(witnesses.items()))
if __name__=='__main__':main()
