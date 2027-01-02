"""Rational shell second moments for the three perfect-domain representatives in rank five."""
import json
from itertools import combinations_with_replacement
from functools import reduce
from math import gcd
import numpy as np
import sympy as sp
from certify import lattices, all_vectors
from box_charges import enumerate_box
from binary_support import am,wedge
from flat_support import DATA


def lattice_gram(label):
    b=lattices()[label]
    c=b.T*b
    gr=reduce(gcd,map(int,c))
    c=c/gr
    trial=all_vectors(c,min(int(c[i,i]) for i in range(5)))
    mat=np.array(c,np.int64)
    norms=((trial@mat)*trial).sum(axis=1)
    m=int(norms.min());v=trial[norms==m]
    ii,jj=np.array(list(combinations_with_replacement(range(5),2))).T
    assert sp.Matrix((v[:,ii]*v[:,jj]).tolist()).rank()==15
    return c/m,len(v)


def shell_rows(metric):
    tr,rows=enumerate_box(am(metric),16,10)
    out=[]
    tr=sp.Matrix(tr)
    assert abs(tr.det())==1
    for slot,(z,wt) in enumerate(rows):
        g=tr.T*metric*tr
        if slot:g=wedge(g)
        d=g.rows
        den=sp.ilcm(1,*[a.q for a in g])
        m=np.array(g*den,np.int64)
        assert int(abs(z).max())**2*d*d*int(abs(m).max())<2**60
        norms=((z@m)*z).sum(axis=1)
        info=[]
        for n in sorted(set(norms)):
            if n>den*(100 if slot else 16):continue
            v=z[norms==n];w=wt[norms==n]
            count=int(w.sum())
            assert int(abs(v).max())**2*count<2**60
            summ=sp.Matrix((v.T@(w[:,None]*v)).tolist())
            b=sp.Rational(int(n),den)
            assert summ*g==sp.eye(d)*(b*count/d)
            info.append([int(b.p),int(b.q),count])
        out.append(info)
    return out


def main():
    result={}
    for name in ('D5','A5','A5plus2'):
        p,n=lattice_gram(name)
        result[name]=dict(minimum_lines=n,det=str(p.det()),matrix=[[str(t) for t in row] for row in p.tolist()],
                          inverse_shells=shell_rows(p.inv()),perfect_shells=shell_rows(p))
        print(name,n,p.det(),[len(r) for r in result[name]['inverse_shells']],flush=True)
    assert len({r['det'] for r in result.values()})==3
    (DATA/'perfect_shells.json').write_text(json.dumps(result,separators=(',',':'))+'\n')


if __name__=='__main__':main()
