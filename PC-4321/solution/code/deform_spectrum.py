#!/usr/bin/env python3
"""Smooth transverse deformations of homogeneous S^1xS^2 extreme horizons, order n, harmonic l.  Uses rows written by deform_lin.py.
usage: deform_spectrum.py CASE LMODE NMODE     CASE: btz|dyon   LMODE: 0|1|gen(l>=2)   NMODE: 1|gen(n>=2)
Proper harmonic projection: E_AB = T1 Y W_AB + T2 Y_AB + T3 S_AB ;  T2,T3 rows are dropped for l=1 (Y_AB=S_AB=0), vector rows dropped for l=0.
At n=1 the pure-gauge mode (change of cross-section v->v+f) must solve every row (built-in test) and is then gauge-fixed.
Result: gcd of the maximal minors for each decoupled sector = characteristic polynomial (up to factors that cannot vanish)."""
import os
import sympy as sp, pickle, sys, itertools, time
t0=time.time()
n,L,h,F0,E,B,k2,lc,mu,w=sp.symbols('n L h F0 E B k2 Lambda mu w')
case,LM,NM=sys.argv[1:4]
D=pickle.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'deform_rows.pkl'),'rb'))
# --- harmonic projection -------------------------------------------------------------------------------------------
byname={}
for name,key,row in D['rows']: byname.setdefault(name,[]).append((key,row))
R=[]   # (label, kind, row)   kind: 's' scalar, 'v' vector, 't' tensor
add=lambda a,b,c=1:[sp.expand(x+c*y) for x,y in zip(a,b)]
for name,lst in byname.items():
    if name=='E33':
        c10=[r for k_,r in lst if k_[0]==1][0]; c01=[r for k_,r in lst if k_[1]==1][0]
        R.append(('T1','s',add(c10,c01,-L/2))); R.append(('T2','t',c01))
    elif name=='E44': # E44/s^2 = T1 Y + T2 (cot Y' + L/2 Y): only the Y0 row was kept as new; T1 = c10 - L/2 * (coefficient of cot Y'), coefficient = -c01(E33)
        c10=[r for k_,r in lst if k_[0]==1][0]; c01=[r for k_,r in byname['E33'] if k_[1]==1][0]
        R.append(('T1b','s',add(c10,c01,+L/2)))
    elif name=='E34':
        for k_,r in lst: R.append(('T3','t',r))
    else:
        for k_,r in lst: R.append((name,'v' if k_[0]==0 else 's',r))
assert all(sp.expand(a-b)==0 for a,b in zip([r for l_,_,r in R if l_=='T1'][0],[r for l_,_,r in R if l_=='T1b'][0])) , 'T1 from thth and phph differ'
# M1 (r-component of Maxwell) etc. carry an explicit L factor from div of vector harmonics: fine for l>=1
sub={B:1}
if case=='btz': sub.update({E:0,F0:0,lc:(sp.Rational(4,3)-h**2)/2,k2:2-h**2/2})
else: sub.update({h:0,mu:0,lc:-sp.Rational(2,3)*(w-1),k2:2,F0:-2*w})
def nrm(e):
    e=sp.expand(sp.together(e))
    if case=='dyon':
        p=sp.Poly(e,E); e=sp.expand(sum(c*(w**(k//2)*E**(k%2)) for (k,),c in p.terms()))
    return e
for b in D['BG']+D['BGM']: assert nrm(sp.numer(sp.together(b.subs(sub))))==0,b
if LM=='0': sub[L]=0; keep=[0,1,4,7,10,11]; kinds='s'
elif LM=='1': sub[L]=2; keep=[i for i in range(14) if i not in (8,9)]; kinds='sv'
else: keep=list(range(14)); kinds='svt'
if NM=='1': sub[n]=1
rows=[]
for lab,kd,row in R:
    if kd not in kinds: continue
    rr=[nrm(row[i].subs(sub)) for i in keep]
    if any(q!=0 for q in rr): rows.append(rr)
# --- built-in test: gauge mode ---------------------------------------------------------------------------------------
if NM=='1' and LM!='0':
    gm={2:F0,5:h,7:L,8:-2,12:E,13:-B}
    vec=[nrm(sp.sympify(gm.get(i,0)).subs(sub)) for i in keep]
    bad=[i for i,r in enumerate(rows) if nrm(sum(a*b for a,b in zip(r,vec)))!=0]
    print('gauge mode (cross-section change) solves all rows:',not bad,'(',len(rows),'rows )')
    fix=5 if case=='btz' else 12           # gauge-fix X5=0 (h!=0) resp. X12=0 (E!=0)
    j=keep.index(fix); rows=[r[:j]+r[j+1:] for r in rows]; keep=keep[:j]+keep[j+1:]
if NM=='1' and LM=='0':
    # known smooth solutions at n=1,l=0
    known={'btz':[{4:1,1:h/4}],'dyon':[{1:-2*w,11:E},{0:sp.Rational(2,3)*w*(7*w-1),4:2*(w-1),7:w,10:-E*(3*w-1)/2}]}[case]
    # btz: first-order part of (C5) (X4=2c, X1=hc/2); dyon: tilt mode of G_{0,tau}, and the first-order part of G_{alpha,0} times (3w-1):
    #   B'(0)=v1=(w-1)/(3w-1), D'(0)=v2=w/(3w-1), f=2w r^2+f3 r^3, A_v=E(r-r^2/2), a^2=1/2, f3=-(2w/3)(7w-1)/(3w-1)
    for k_ in known:
        vec=[nrm(sp.sympify(k_.get(i,0))) for i in keep]; print('known n=1,l=0 mode',k_,'solves all rows:',all(nrm(sum(a*b for a,b in zip(r,vec)))==0 for r in rows))
# --- decouple into sectors ---------------------------------------------------------------------------------------------
m=len(keep); comp=list(range(m))
def find(i):
    while comp[i]!=i: i=comp[i]
    return i
for r in rows:
    nz=[i for i in range(m) if r[i]!=0]
    for i in nz[1:]: comp[find(i)]=find(nz[0])
secs={}
for i in range(m): secs.setdefault(find(i),[]).append(i)
SAFEf=[n,n+1,n+2,n-1,L,L-2,h,E,w,h-2,h+2,2*n+1] if NM!='1' else [L,L-2,h,E,w,h-2,h+2]
SAFEf=[sp.expand(s) for s in SAFEf]+[sp.expand(-s) for s in SAFEf]
def unsafe(e):
    if e==0: return sp.Integer(0)
    c,fs=sp.factor_list(e); u=sp.Integer(1)
    for f,k_ in fs:
        if sp.expand(f) not in SAFEf: u*=f**k_
    return u
def clean(r):
    g=sp.Integer(0)
    for q in r: g=sp.gcd(g,q)
    if g in (0,1): return r
    gs=sp.cancel(g/unsafe(g)); return [nrm(sp.cancel(q/gs)) for q in r]
print(f'### case={case} l={LM} n={NM}: {len(secs)} sectors',[[f'X{keep[i]}' for i in s] for s in secs.values()])
for s in secs.values():
    M=[[r[i] for i in s] for r in rows if any(r[i]!=0 for i in s)]; nm=[f'X{keep[i]}' for i in s]; el=[]
    while nm:
        best=None
        for i,r in enumerate(M):
            for j,q in enumerate(r):
                if q!=0 and unsafe(q)==1:
                    cost=(sum(a!=0 for a in r)-1)*(sum(1 for t in M if t[j]!=0)-1)
                    cost=(cost,sum(len(sp.Add.make_args(a)) for a in r))
                    if best is None or cost<best[0]: best=(cost,i,j)
        if best is None: break
        _,i,j=best; piv=M[i]; el.append(nm[j]); new=[]
        for k_,r in enumerate(M):
            if k_==i: continue
            if r[j]!=0:
                g=sp.gcd(piv[j],r[j]); a,b=sp.cancel(piv[j]/g),sp.cancel(r[j]/g); r=[nrm(r[t]*a-b*piv[t]) for t in range(len(r))]
            r=r[:j]+r[j+1:]
            if any(q!=0 for q in r): new.append(clean(r))
        M=[]
        for r in new:
            if not any(all(sp.expand(r[a]*u[b]-r[b]*u[a])==0 for a in range(len(r)) for b in range(a+1)) and len(r)==1 and sp.expand(r[0]-u[0])==0 or r==u or r==[sp.expand(-q) for q in u] for u in M): M.append(r)
        nm=nm[:j]+nm[j+1:]
    if not nm: print('  sector',[f'X{keep[i]}' for i in s],': ONLY TRIVIAL SOLUTION for all parameters'); continue
    if len(M)<len(nm): print('  sector',[f'X{keep[i]}' for i in s],': free unknowns, remaining',nm,'rows',[[sp.factor(q) for q in r] for r in M]); continue
    g=sp.Integer(0)
    for cmb in itertools.combinations(range(len(M)),len(nm)):
        d=nrm(sp.Matrix([M[i] for i in cmb]).det()) if len(nm)>1 else M[cmb[0]][0]
        g=sp.gcd(g,d)
        if g==1: break
    print('  sector',[f'X{keep[i]}' for i in s],'left',nm,': characteristic polynomial =',sp.factor(unsafe(g)) if g!=0 else '0 (nontrivial solutions for all parameters)')
    if g==0: print('     rows:',[[sp.factor(q) for q in r] for r in M][:6])
    if g!=0 and '-v' in sys.argv:
        gu=unsafe(g); cof=[]
        for cmb in itertools.combinations(range(len(M)),len(nm)):
            d=nrm(sp.Matrix([M[i] for i in cmb]).det()) if len(nm)>1 else M[cmb[0]][0]
            if d!=0:
                q=sp.factor(sp.cancel(d/gu)); cof.append((len(sp.Add.make_args(sp.expand(q))),str(q)))
        cof=sorted(set(cof)); print('     cofactors (minor/characteristic polynomial), simplest first:'); [print('       ',c[1][:400]) for c in cof[:5]]
print(f'{time.time()-t0:.1f}s')
