#!/usr/bin/env python3
"""Transverse modes of the homogeneous horizon of type II with Chern-Simons term (0<mu^2<1, i.e. 0<lambda^2<3/4).  Uses deform_rows.pkl written by deform_lin.py; needs python-flint.
Units B=1: h=2mu, E^2=w, 1/a^2=2-2mu^2, F0=-2w, Lambda=-(2/3)(w-1+3mu^2).   Exact elimination over Q[n,L,mu,E]; pivots only from factors that cannot vanish.
usage: deform_typeII.py LMODE NMODE      LMODE = 0 | 1 | gen (l>=2),  NMODE = 1 | gen (n>=2)
Output: some maximal minor of the reduced system = (factor that cannot vanish) * chi, and the leading coefficient of chi as a polynomial in E.
If the leading coefficient is non-zero, then for every fixed (n,l,mu) chi vanishes for finitely many w only, and otherwise the kernel is trivial (n>=2) or spanned by the gauge mode (n=1, l>=1)."""
import sys, os, pickle, itertools, sympy as sp
from flint import fmpq_mpoly_ctx, Ordering, fmpq
n,L,h,F0,E,B,k2,lc,mu,m=sp.symbols('n L h F0 E B k2 Lambda mu m'); LM,NM=sys.argv[1:3]
D=pickle.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'deform_rows.pkl'),'rb'))
sub={B:1,mu:m,h:2*m,F0:-2*E**2,k2:2-2*m**2,lc:-sp.Rational(2,3)*(E**2-1+3*m**2)}
print('background equations hold:',all(sp.simplify(b.subs(sub))==0 for b in D['BG']+D['BGM']))
# harmonic projection exactly as in deform_spectrum.py
by={}; R=[]; add=lambda a,b,c:[sp.expand(x+c*y) for x,y in zip(a,b)]
for name,key,row in D['rows']: by.setdefault(name,[]).append((key,row))
c01=[r for k,r in by['E33'] if k[1]==1][0]
for name,lst in by.items():
    if name in ('E33','E44'): R.append(('s',add([r for k,r in lst if k[0]==1][0],c01,-L/2 if name=='E33' else L/2)))
    elif name=='E34': R+=[('t',r) for k,r in lst]
    else: R+=[('v' if k[0]==0 else 's',r) for k,r in lst]
R.append(('t',c01))
keep,kinds={'0':([0,1,4,7,10,11],'s'),'1':([i for i in range(14) if i not in (8,9)],'sv'),'gen':(list(range(14)),'svt')}[LM]
if LM!='gen': sub[L]={'0':0,'1':2}[LM]
if NM=='1': sub[n]=1
ctx=fmpq_mpoly_ctx.get(('n','L','m','E'),Ordering.lex); gn,gL,gm,gE=ctx.gens(); one=gn**0
conv=lambda e: ctx.from_dict({k:fmpq(int(c.p),int(c.q)) for k,c in sp.Poly(sp.expand(e),n,L,m,E).terms()})
rows=[]
for kd,row in R:
    if kd not in kinds: continue
    rr=[sp.together(sp.sympify(row[i]).subs(sub)) for i in keep]; den=sp.lcm([sp.denom(q) for q in rr]); rr=[conv(sp.cancel(q*den)) for q in rr]   # den divides a power of (1-m^2)
    if any(q!=0 for q in rr): rows.append(rr)
dot=lambda r,v: sum((a*b for a,b in zip(r,v)),0*one)
if NM=='1':
    if LM=='0': known,fix={0:-4*gm*gE**2,1:2*gm**2-2*gE**2,4:4*gm,10:gm*gE,11:gE},11     # tilt f=z: X_vv=h F0, X_vz=F0+h^2/2, X_zz=2h, X_v=h E/2, X~_z=E
    else: known,fix={2:-2*gE**2,5:2*gm,7:2*one if LM=='1' else gL,8:-2*one,12:gE,13:-one},12
    v=[known.get(i,0*one) for i in keep]; print('%s mode solves all rows:'%('tilt' if LM=='0' else 'gauge'),all(dot(r,v)==0 for r in rows)); j=keep.index(fix); rows=[r[:j]+r[j+1:] for r in rows]; keep=keep[:j]+keep[j+1:]   # subtract it: set X_fix=0
SAFE=[gn,gn+1,gn+2,2*gn+1,gL,gL-2,gm,gE,1-gm,1+gm,gE**2+gm**2,gE**2+2*gm**2]+([gn-1] if NM!='1' else [])     # non-zero for n>=1 (n>=2), l>=1 (l>=2), 0<|m|<1, E!=0
def unsafe(q):
    for s in SAFE:
        while q!=0:
            d,rm=divmod(q,s)
            if rm!=0: break
            q=d
    return q
def clean(r):
    g=0*one
    for q in r: g=g.gcd(q) if g!=0 else q
    s=g//unsafe(g); return [q//s for q in r]
M=[clean(r) for r in rows]; nm=['X%d'%i for i in keep]
while nm:
    best=None
    for i,r in enumerate(M):
        for j,q in enumerate(r):
            if q!=0 and unsafe(q).total_degree()<=0:
                cost=((sum(a!=0 for a in r)-1)*(sum(1 for t in M if t[j]!=0)-1),sum(len(a) for a in r))
                if best is None or cost<best[0]: best=(cost,i,j)
    if best is None: break
    _,i,j=best; piv=M[i]; new=[]
    for k,r in enumerate(M):
        if k==i: continue
        if r[j]!=0: g=piv[j].gcd(r[j]); a,b=piv[j]//g,r[j]//g; r=[r[t]*a-b*piv[t] for t in range(len(r))]
        r=r[:j]+r[j+1:]
        if any(q!=0 for q in r): new.append(clean(r))
    M=new; nm=nm[:j]+nm[j+1:]
if not nm: print('only the trivial solution for all parameters'); sys.exit()
def det(A): return A[0][0] if len(A)==1 else sum(((-1)**j*A[0][j]*det([r[:j]+r[j+1:] for r in A[1:]]) for j in range(len(A)) if A[0][j]!=0),0*one)
ds=[d for d in (det([M[i] for i in c]) for c in itertools.combinations(range(len(M)),len(nm))) if d!=0]; G=0*one
for d in ds: G=G.gcd(d) if G!=0 else d
chi=unsafe(G); good=[d for d in ds if unsafe(d//chi).total_degree()<=0]
print('l=%s n=%s: unknowns left %s, %d non-zero maximal minors; number of minors equal to (non-vanishing factor)*chi: %d'%(LM,NM,nm,len(ds),len(good)))
dd=chi.to_dict(); deg=max(k[3] for k in dd); co=lambda e: sp.factor(sum(sp.Rational(int(v.p),int(v.q))*n**k[0]*L**k[1]*sp.Symbol('mu')**k[2] for k,v in dd.items() if k[3]==e))
print('chi: %d terms, degree %d in E, only even powers: %s; leading coefficient ='%(len(dd),deg,all(k[3]%2==0 for k in dd)),co(deg))
pickle.dump({tuple(int(z) for z in k):(int(v.p),int(v.q)) for k,v in dd.items()},open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'chiII_%s_%s.pkl'%(LM,NM)),'wb'))   # used by deform_typeII_check.py
if LM=='0':
    w,mm=sp.symbols('w mu'); s=n*(n+1); h0=2*w+4*mm**2; Sig=4*w+4*mm**2+sp.Rational(4,3); Pi=sp.Rational(16,3)*(1-mm**2)*w                 # part E: (n(n+1)h0)^2-Sigma n(n+1)h0+Pi, B=1
    e=sum(sp.Rational(int(v.p),int(v.q))*n**k[0]*mm**k[2]*w**(k[3]//2) for k,v in dd.items()); t=(s*h0)**2-Sig*s*h0+Pi; t=t if NM!='1' else t.subs(n,1); q=sp.cancel(sp.together(e/t)); print('chi / [ (n(n+1)h0)^2 - Sigma n(n+1)h0 + Pi ] of part E =',sp.factor(q))
