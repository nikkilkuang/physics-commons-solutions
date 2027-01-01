"""Exact check of section 5.5 of solution.md (second proof for the types 333, 419, 612, 1313; not needed for the main proof).
Input from the literature (the "Fact" in 5.5): if h is almost entropic and I(A;X|Y)=I(A;Y|X)=0, then h extends to an almost entropic vector with a variable W,
the common part of X and Y for A, such that h(W|X)=h(W|Y)=0 and I(A;XY|W)=0 (arXiv:2512.02767, Corollaries F and G).
Here: every relation displayed in 5.5 is read from solution.md and derived from Shannon's inequalities, the premises and these equations for W and V;
the choice of W and V is read from the text as well, and their premises are certified before the equations are used.
The multipliers are found with HiGHS and every identity is checked in integers.   usage: python3 second_proof.py   (numpy, scipy, highspy)"""
import json,os,re,sys
import numpy as np, scipy.sparse as sp
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(H,'search'))
from copyproof import elementals,lp,mk
from verify import SUBSETS,Proof,subsection
def add(*t):
    d={}
    for c,e in t:
        for S,v in e.items(): d[S]=d.get(S,0)+c*v
    return {S:v for S,v in d.items() if v}
def certificate(claim,zero,n):
    """scale*claim = sum m (elemental Shannon inequality) + sum z zero_k, m>=0 ; returns (scale, number of Shannon terms, z); AssertionError if there is none"""
    if not claim: return 1,0,[0]*len(zero)
    el=[e for _,e in elementals(n)]+[{(1<<n)-1:1,((1<<n)-1)&~(1<<i):-1} for i in range(n)]; cols=el+[{S:g*v for S,v in e.items()} for e in zero for g in (1,-1)]; R,C,D=zip(*[(S,k,v) for k,e in enumerate(cols) for S,v in e.items()])
    A=sp.csr_matrix((D,(R,C)),shape=(1<<n,len(cols)),dtype=float); b=np.zeros(1<<n)
    for S,v in claim.items(): b[S]=v
    x=lp(np.concatenate([np.ones(len(el)),np.full(2*len(zero),1e-3)]),A,b); assert x is not None,'no certificate'
    for q in (1,2,3,4,6,12):
        y=[int(round(v*q)) for v in x]
        if min(y)>=0 and add(*[(m,cols[k]) for k,m in enumerate(y) if m])==add((q,claim)): return q,sum(m>0 for m in y[:len(el)]),[y[len(el)+2*k]-y[len(el)+2*k+1] for k in range(len(zero))]
    raise AssertionError('rounding')
md=open(os.path.join(H,'solution.md'),encoding='utf-8').read(); text=subsection(md,'5.5'); LABEL={**{c:k+1 for k,c in enumerate('ABCDE')},'W':6,'V':7}
def reader(number):
    """parser of verify.py with the definitions (CDM, δ, e) of section 5.3 or 5.4 and the labels W, V"""
    p=Proof(''); p.names={k:v for k,v in Proof(subsection(md,number)).names.items() if not k.startswith('d')}; p.sets.update({c:frozenset([LABEL[c]]) for c in 'WV'}); return p
row=lambda p,t: {mk(S):v for S,v in p.parse(t.replace(' ',''),0).items() if v}
def check(number,part,premises,given):
    """goes through this part of the text in order.  "common part W of X and Y for A": the premises I(A;X|Y)=I(A;Y|X)=0 are certified from the equations known so far, then the
    equations h(W|X)=h(W|Y)=I(A;XY|W)=0 are added; `X := ..`: definition; every other formula in `code font` is certified from the equations known so far"""
    p=reader(number); zero=[row(p,t) for t in premises]; assert zero==[row(p,t) for t in given]; n=5; last=None; count=0
    for m in re.finditer(r'common part ([WV]) of ([A-Z]+) and ([A-Z]+) for ([A-Z]+)|`([^`]+)`',part):
        if m[1]:
            w,x,y,a=m.group(1,2,3,4); n+=1; assert LABEL[w]==n
            for t in ('I(%s;%s|%s)'%(a,x,y),'I(%s;%s|%s)'%(a,y,x)): certificate(add((-1,row(p,t))),zero,n)
            zero=zero+[row(p,t) for t in ('h(%s|%s)'%(w,x),'h(%s|%s)'%(w,y),'I(%s;%s|%s)'%(a,x+y,w))]; print('   -- %s = common part of %s and %s for %s; premises certified'%(w,x,y,a)); continue
        f=m[5].replace(' ','')
        if ':=' in f: x,y=f.split(':='); assert x not in p.sets; p.sets[x]=p.labels(y,0); continue
        s=re.split('([≤=])',f); assert len(s)>1,f; v=[row(p,x) for x in s[::2]]
        for k,rel in enumerate(s[1::2]):
            d=add((1,v[k+1]),(-1,v[k])); c=[certificate(d,zero,n)]+([certificate(add((-1,d)),zero,n)] if rel=='=' else []); last=d; count+=1
            print('   %-75s scale %d, %d Shannon terms'%(s[2*k]+rel+s[2*k+2],c[0][0],c[0][1])+(' ; reverse: scale %d, %d'%c[1][:2] if rel=='=' else ''))
    return p,zero[:len(premises)],last,count
a,b=text[text.index('*Types 333'):].split('*Type 1313.*'); b=b[:b.index('∎')]
print('(a) premises d1 = d2 = 0'); p,P,cdm,na=check('5.3',a,['δ₁','δ₂'],['I(A;CD|B)','I(A;B|CD)']); assert cdm==row(p,'CDM')
print('(b) premises e1 = .. = e5 = 0'); p,e,goal,nb=check('5.4',b,['e'+c for c in '₁₂₃₄₅'],['I(B;C|DE)','I(C;D|BE)','I(B;D|CE)','I(A;D|BE)','I(A;E|D)']); assert goal==row(p,'I(AC;E)+I(D;BE|A)−I(CD;E)')
# the rays: substitutions as in data/classification.json
cls={x['bbs']:x for x in json.load(open(os.path.join(H,'data','classification.json')))}
for t in (333,419,612,1313):
    x=cls[t]; hv=dict(zip([mk(S) for S in SUBSETS],x['h'])); c=x['certificate']; sub=c['substitution']; val=lambda r: sum(v*hv[mk([i for k in range(5) if S>>k&1 for i in sub[k]])] for S,v in r.items())
    if t!=1313: assert c['name']=='F' and [val(r) for r in P]==[0,0] and val(cdm)<0; print('type %d: d1=d2=0, CDM=%d < 0'%(t,val(cdm)))
    else: assert c['name']=='C' and not any(val(r) for r in e) and val(goal)<0; print('type %d: e1=..=e5=0, I(AC;E)+I(D;BE|A)-I(CD;E)=%d < 0'%(t,val(goal)))
print('SECOND PROOF CERTIFIED (%d displayed relations)'%(na+nb)); assert (na,nb)==(6,23)
