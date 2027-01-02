"""Independent exact interval replay of all plane covers, roots and Morse indices."""
import argparse,json
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import numpy as np
import sympy as sp
from flint import arb,fmpz_mat
from plane_cover import OUT,rows,rectangle
from plane_roots import inside,intersect
from ambient import inertia
from plane_hessians import surdball
from planespace import models,DATA

def add(a,b):return (a[0]+b[0],a[1]+b[1])
def neg(a):return -a[1],-a[0]
def mul(a,b):
    pts=[x*y for x in a for y in b]
    return min(pts),max(pts)
def iv(x):return tuple(F(t) for t in x)
def pt(x):return (F(x),F(x))

def fraction_k(k):
    X=list(map(F,k['rectangle']));center=list(map(F,k['center']))
    g=list(map(iv,k['gradient']));hh=list(map(iv,k['hessian']))
    h=[[hh[0],hh[1]],[hh[1],hh[2]]];c=[[F(t) for t in r] for r in k['preconditioner']]
    assert c[0][0]*c[1][1]!=c[0][1]*c[1][0]
    image=[];norm=0
    for i in range(2):
        y=pt(center[i]);row=0
        for j in range(2):y=add(y,neg(mul(pt(c[i][j]),g[j])))
        for j in range(2):
            d=pt(i==j)
            for l in range(2):d=add(d,neg(mul(pt(c[i][l]),h[l][j])))
            v=(X[2*j]-center[j],X[2*j+1]-center[j])
            assert v[0]<=0<=v[1]
            y=add(y,mul(d,v));row+=max(map(abs,d))
        image.extend(y);norm=max(norm,row)
    assert inside(image,list(map(F,k['image']))) and norm<=F(k['contraction'])
    return image,norm

def root_proof(src,final=None):
    _,bound=fraction_k(src)
    assert bound<1 and src['contraction']<1 and inside(src['image'],src['rectangle'],True)
    rec=final if final and 'refined' in final else src
    box=src['image']
    for k in rec['refinements']:
        assert k['rectangle']==box
        fraction_k(k);box=intersect(box,k['image'])
        assert box is not None
    assert box==rec['refined']
    h=rec['refinements'][-1]['hessian'] if rec['refinements'] else src['hessian']
    aa,bb,cc=map(iv,h)
    det=add(mul(aa,cc),neg(mul(bb,bb)))
    if det[1]<0:return 1
    assert det[0]>0 and (aa[0]>0 or aa[1]<0)
    return 0 if aa[0]>0 else 2

def tiling(codes):
    s=set(codes)
    assert len(s)==len(codes) and all(set(c)<=set('0123') for c in s)
    n=max(map(len,s))
    assert sum(4**(n-len(c)) for c in s)==4**n
    assert all(c[:k] not in s for c in s for k in range(len(c)))

def translation(m,roots,i,j):
    if not m[-1]:return False
    a,b,_=m[-1];p=2*((a+b*arb(m[1]).sqrt())/2).log()
    x,z,y,w=roots[i]['refined']
    rr=arb(y).union(arb(w));test=roots[j]['rectangle']
    for t in (-1,1):
        v=rr+t*p
        if x>=test[0] and z<=test[1] and v>=arb(test[2]) and v<=arb(test[3]):return True
    return False

def exact_d(m,mt,r):
    ranks,d,raw,_,_=m
    basis=sp.eye(5)
    for j in range(4):basis[j+1,j]=-1
    basis[:,4]=sp.Matrix([0,0,0,1,1])
    g=basis.T*basis
    u=sp.Matrix(mt['basis']);assert abs(u.det())==1
    c=[a+sp.sqrt(d)*b for a,b in raw[0]]
    coeff=[sp.sympify(t) for t in mt['coefficients']]
    given=sum((v*z for v,z in zip(coeff,c)),sp.zeros(5))
    assert (u.T*given*u-(g.inv() if mt['dual'] else g)).applyfunc(sp.simplify)==sp.zeros(5)
    z=[surdball(t,d).log() for t in coeff];y=(z[1]-z[2])/2
    x=(z[1]+z[2]-2*z[0])/4 if d else (z[0]-z[2])/2
    box=r['rectangle']
    assert x>=arb(box[0]) and x<=arb(box[1]) and y>=arb(box[2]) and y<=arb(box[3])

def replay(index):
    co=json.loads((OUT/f'coarse_{index:02d}.json').read_text())
    fi=json.loads((OUT/f'roots_{index:02d}.json').read_text())
    ah=json.loads((OUT/f'hess_{index:02d}.json').read_text())
    direct=json.loads((OUT/f'centers_{index:02d}.json').read_text())
    values=json.loads((OUT/f'values_{index:02d}.json').read_text())
    row=rows()[index];model=models(row)
    assert co['id']==fi['id']==ah['id']==row['id'] and co['box']==fi['box']
    assert direct['id']==values['id']==row['id']
    assert not fi['unresolved']
    report=dict(id=row['id'],incidences=[],cells=[],roots=[])
    for ob in range(2):
        coarse=co['cover'][ob];fine=fi['cover'][ob];roots=fi['roots'][ob]
        coarse_open=set()
        for code,key,v in coarse:
            if key=='?':coarse_open.add(code)
            elif key=='c':assert v[1]>0
            elif key=='g':assert v[1]>0 or v[2]<0
            else:raise ValueError(key)
        tiling([c for c,_,_ in coarse])
        retained=[c for c,k,_ in coarse if k!='?']
        for code,key,v in fine:
            assert any(code[:i] in coarse_open for i in range(len(code)+1))
            box=rectangle(co['box'],code)
            if key in ('g','t'):assert v[1]>0 or v[2]<0
            elif key=='empty':assert intersect(box,v) is None
            elif key=='in':assert inside(box,roots[v]['rectangle'])
            elif key=='root':
                root,sub,img=v
                assert sub==(box if img is None else intersect(box,img)) or list(sub)==list(box) and img is None
                assert inside(sub,roots[root]['rectangle'])
            elif key=='parent_g':
                parent,ev=v;assert inside(box,parent) and (ev[1]>0 or ev[2]<0)
            elif key=='parent_empty':
                parent,img=v;assert inside(box,parent) and intersect(box,img) is None
            else:raise ValueError(key)
            retained.append(code)
        tiling(retained)
        for i,r in enumerate(roots):
            g=[a for a in direct['records'] if a['objective']==ob and a['root']==i]
            assert len(g)==1 and g[0]['center']==r['center']
            assert all(l<=u<=v<=h for (u,v),(l,h) in zip(g[0]['gradient'],r['gradient']))
            root_proof(r)
            assert inside(r['refined'],co['box'])
            for other in roots[i+1:]:assert intersect(r['refined'],other['refined']) is None
        reps=ah['period_representatives'][ob]
        assert len(set(reps))==len(reps)
        for i in range(len(roots)):
            if i not in reps:assert any(translation(model,roots,i,j) for j in reps)
        assert not any(translation(model,roots,i,j) for i in reps for j in reps if j!=i)
        out=[]
        for j in reps:
            cert=[v for v in ah['certificates'] if v['ob']==ob and v['root']==j]
            assert len(cert)==1
            s=cert[0];r=roots[j];ind=root_proof(r,s)
            m=s['midpoint'];e=s['operator_error']
            assert e>0 and all(m[a][b]==m[b][a] for a in range(14) for b in range(14))
            ns=[inertia(m,t*e) for t in (1,-1)]
            assert ns==s['negative_interval'] and ns[0]==ns[1]
            z=s.get('match')
            if ns[0]==0:
                assert z is not None;exact_d(model,z,r)
            height=[a for a in values['records'] if a['root']==j and a['objective']==('Wilson' if ob else 'E3')]
            assert len(height)==1 and height[0]['box']==s.get('refined',r['refined'])
            lo,hi=height[0]['value']
            assert lo<=hi
            if z is None:assert lo>(26.231529092 if ob else 68.831070127)
            out.append(dict(box=s.get('refined',r['refined']),flat_index=ind,ambient_index=ns[0],
                            value=[lo,hi],D=None if z is None else ('D*' if z['dual'] else 'D')))
        report['incidences'].append(len(roots));report['cells'].append(len(retained));report['roots'].append(out)
    return report

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('indices',nargs='*',type=int);args=ap.parse_args()
    ids=args.indices or list(range(39));rs=[replay(i) for i in ids]
    if len(rs)==39:
        (DATA/'plane_replay.json').write_text(json.dumps(rs,separators=(',',':'))+'\n')
        lines=['# Critical points on the 39 two-dimensional fixed loci','',
               'Each entry gives the parameter pair from planes.md, the restricted and full Morse indices in parentheses, and the objective value. Indices count negative Hessian eigenvalues in dimensions 2 and 14. D and D* are exact identifications. Values are rounded interval midpoints. The enclosures are in data/plane_replay.json. A real-quadratic entry counts one representative per verified unit period. The same lattice can appear on different rows.','',
               '| CARAT class | Ê₃ | Wilson |','|---|---|---|']
        for r in rs:
            entries=[]
            for pts in r['roots']:
                arr=[]
                for p in pts:
                    x,z,y,w=p['box']
                    value=sum(p['value'])/2
                    arr.append(f'{(x+z)/2:.6f}, {(y+w)/2:.6f} ({p["flat_index"]}, {p["ambient_index"]}) {value:.5f}'+(' '+p['D'] if p['D'] else ''))
                entries.append('<br>'.join(arr))
            lines.append('| '+' | '.join([r['id'],*entries])+' |')
        (DATA.parent/'plane_table.md').write_text('\n'.join(lines)+'\n')
    for o in (0,1):
        print('E3' if not o else 'Wilson',sum(len(r['roots'][o]) for r in rs),
              dict(sorted(Counter(p['ambient_index'] for r in rs for p in r['roots'][o]).items())),
              sum(r['cells'][o] for r in rs))
