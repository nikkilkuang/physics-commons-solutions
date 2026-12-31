#!/usr/bin/env python3
"""Mutation test of check_identities.py and check_base_equations.py: change one integer, one sign or one * / at a time and see whether some check notices.
"caught": a check fails; "error": the changed script stops with an exception; "SURVIVES": no check notices.  Survivors that are expected: signs between
terms that vanish separately, and quantities on which the identity does not depend (I6: x may be any function of m with dx/dm = -2/r; I13: the relation
between m and lambda is not needed; I14: the geodesic equation holds for particles of any mass).
Usage: python3 mutation_test.py CHECK_SCRIPT [NPROC].   The zero test is numerical (random point, 60 digits, jets as independent variables)."""
import ast, copy, sys, random, os, time
from multiprocessing import Pool
import sympy as sp
SRC=sys.argv[1]; NP=int(sys.argv[2]) if len(sys.argv)>2 else 8
tree=ast.parse(open(SRC).read())
body=[s for s in tree.body if not (isinstance(s,ast.Expr) and isinstance(s.value,ast.Constant))]
is_ok_def=lambda s: (isinstance(s,ast.Assign) and isinstance(s.targets[0],ast.Name) and s.targets[0].id=='ok') or (isinstance(s,ast.FunctionDef) and s.name=='ok')
is_ok=lambda s: isinstance(s,ast.Expr) and isinstance(s.value,ast.Call) and isinstance(s.value.func,ast.Name) and s.value.func.id=='ok'
sp.simplify=lambda e,**k: e                       # the numerical zero test does not need it

class Bad(Exception): pass
def num(e):
    e=sp.sympify(e)
    if e.has(sp.zoo,sp.nan): raise Bad('zoo/nan')
    ats=e.atoms(sp.Derivative,sp.core.function.AppliedUndef,sp.Symbol)
    rng=random.Random(12345)
    rep={a: sp.Rational(rng.randint(10**5,9*10**5),10**6)+(0 if a.is_Derivative else sp.Rational(1,2)) for a in sorted(ats,key=sp.default_sort_key)}
    v=sp.N(e.xreplace(rep),60,maxn=400)
    return abs(complex(v))
def tol(e): return num(e)>1e-30
def points(node,skip_first_arg=False):
    """list of (path, kind) of mutation points below node"""
    out=[]
    def walk(n,path):
        if isinstance(n,ast.Constant) and isinstance(n.value,int) and not isinstance(n.value,bool): out.append((path,'int'))
        if isinstance(n,ast.BinOp) and isinstance(n.op,(ast.Add,ast.Sub)): out.append((path,'addsub'))
        if isinstance(n,ast.BinOp) and isinstance(n.op,(ast.Mult,ast.Div)): out.append((path,'muldiv'))
        if isinstance(n,ast.UnaryOp) and isinstance(n.op,ast.USub): out.append((path,'neg'))
        for f,v in ast.iter_fields(n):
            if isinstance(v,ast.AST): walk(v,path+[(f,None)])
            elif isinstance(v,list):
                for i,x in enumerate(v):
                    if isinstance(x,ast.AST) and not (skip_first_arg and n is node.value and f=='args' and i==0): walk(x,path+[(f,i)])
    walk(node,[]); return out
def mutate(stmt,path,kind):
    s=copy.deepcopy(stmt); n=s
    for f,i in path: n=getattr(n,f) if i is None else getattr(n,f)[i]
    if kind=='int': d=f'{n.value} -> {n.value+1}'; n.value=n.value+1
    elif kind=='addsub': d='+ <-> -'; n.op=ast.Sub() if isinstance(n.op,ast.Add) else ast.Add()
    elif kind=='muldiv': d='* <-> /'; n.op=ast.Div() if isinstance(n.op,ast.Mult) else ast.Mult()
    else: d='-x -> +x'; n.op=ast.UAdd()
    return s,d,getattr(n,'lineno',0),getattr(n,'col_offset',0)
def run(stmts,ns):
    """execute statements; return name of first failing check, or None"""
    hit=[]
    def ok(name,e):
        if tol(e): hit.append(name); raise StopIteration
    ns['ok']=ok
    for s in stmts:
        if is_ok_def(s): continue
        try: exec(compile(ast.Module([s],[]),'x','exec'),ns)
        except StopIteration: return hit[0]
    return None
def job(k):
    ns={}
    if run(body[:k],ns) is not None: return [(k,'BASE FAILS','','',0,0)]
    res=[]; st=body[k]
    for path,kind in points(st,is_ok(st)):
        m,d,ln,co=mutate(st,path,kind)
        rest=[m] if is_ok(st) else [m]+body[k+1:]
        try: h=run(rest,dict(ns)); r='caught' if h else 'SURVIVES'
        except Exception as ex: h=type(ex).__name__+': '+str(ex)[:50]; r='error'
        res.append((k,r,d,h or '',ln,co))
    return res
if __name__=='__main__':
    t0=time.time()
    base=run(body,{}); print('unmutated script, numerical zero test:', 'all checks pass' if base is None else 'FAIL '+base)
    ks=[k for k,s in enumerate(body) if not isinstance(s,(ast.Import,ast.ImportFrom)) and not is_ok_def(s)]
    with Pool(NP) as p: R=[x for l in p.imap_unordered(job,ks,chunksize=1) for x in l]
    R.sort(key=lambda x:(x[4],x[5]))
    lines=open(SRC).read().split('\n')
    for r in ('caught','error','SURVIVES','BASE FAILS'): print(r, sum(x[1]==r for x in R))
    for x in R:
        if x[1] in ('SURVIVES','BASE FAILS','error'): print(f'{x[1]:9s} line {x[4]} col {x[5]} [{x[2]}] {x[3]}  |  {lines[x[4]-1][max(0,x[5]-25):x[5]+45]}')
    print(f'{len(R)} mutations')
    print(f'({time.time()-t0:.0f} s)',file=sys.stderr)
