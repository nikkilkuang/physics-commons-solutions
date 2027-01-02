"""Summarize all line roots and compare index-zero roots to exact D metrics."""
import json
from itertools import combinations
import numpy as np
import sympy as sp
from flint import arb
from lines import DATA,line,ball
from reduce_search import match_d

rows=[r for r in json.loads((DATA/'strata_catalogue.json').read_text()) if r['dim']==1]
doc=['# All one-dimensional fixed loci','',
     'The parameter x is defined in strata.md. Each entry gives x, then the restricted and ambient Morse indices in parentheses, then the objective value. The dimensions are one and fourteen. D and D* are exact identifications. Values are rounded interval midpoints, with enclosures in data/lines/values_*.json. An entry can recur on several fixed loci.','','| CARAT class | Ê₃ | Wilson |','|---|---|---|']
matches=[]
for i,row in enumerate(rows):
    roots=json.loads((DATA/'lines'/f'roots_{i:02d}.json').read_text())
    hess=json.loads((DATA/'lines'/f'hess_{i:02d}.json').read_text())
    values=json.loads((DATA/'lines'/f'values_{i:02d}.json').read_text())['records']
    a,b=line(row)[1:3]
    lineout=[row['id']]
    for o in ['E3','Wilson']:
        text=[]
        for r,h in zip(roots,hess):
            assert r['objective']==h['objective'] and r['index']==h['index']
            if r['objective']!=o:continue
            lo,hi=h['negative_interval']
            assert lo==hi
            x=sum(r['interval'])/2
            name=''
            if lo==0:
                metric=np.array(r['H'])
                for dual in [False,True]:
                    u,dist=match_d(metric,dual)
                    if u is not None:break
                assert u is not None
                basis=sp.eye(5)
                for j in range(4):basis[j+1,j]=-1
                basis[:,4]=sp.Matrix([0,0,0,1,1])
                d=basis.T*basis
                it=sp.Matrix(u).inv()
                target=it.T*(d.inv() if dual else d)*it
                sys=sp.Matrix.hstack(a.reshape(25,1),b.reshape(25,1))
                alpha,beta=tuple(sp.linsolve((sys,target.reshape(25,1))))[0]
                assert alpha>0 and beta>0 and target==alpha*a+beta*b
                exact=ball(beta/alpha).log()/2
                assert exact>=arb(r['interval'][0]) and exact<=arb(r['interval'][1])
                name=' D*' if dual else ' D'
                matches.append(dict(id=row['id'],index=r['index'],objective=o,dual=dual,ratio=str(beta/alpha),basis=u.tolist()))
            height=next(z for z in values if z['objective']==o and z['root']==r['index'])
            assert height['box']==r['interval']
            if not name:assert height['value'][0]>(68.831070127 if o=='E3' else 26.231529092)
            a0,a1=r['line_hessian'];assert a0>0 or a1<0
            text.append(f'{x:.6f} ({int(a1<0)}, {lo}) {sum(height["value"])/2:.5f}{name}')
        lineout.append(', '.join(text))
    doc.append('| '+' | '.join(lineout)+' |')
(DATA.parent/'line_table.md').write_text('\n'.join(doc)+'\n')
(DATA/'line_isometries.json').write_text(json.dumps(matches,indent=2)+'\n')
