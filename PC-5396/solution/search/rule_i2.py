"""Rule (I:2) of Studeny as quoted in BBS section 8: ij|M, ik|lM, kl|iM, kl|jM  =>  ik|M, kl|M  (i,j,k,l distinct, M subset of the rest).
Which of the 16 leftover types violate it, with M empty / only with M nonempty?  Also: matroidal orbits among the entropic ones."""
import json,itertools,os
if not __debug__: raise SystemExit('run Python without -O: the checks use assert')
cls=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../data/classification.json'))); by={e['bbs']:e for e in cls}
S=[frozenset(c) for r in range(1,6) for c in itertools.combinations(range(1,6),r)]
def H(e): d=dict(zip(S,e['h'])); d[frozenset()]=0; return d
def ci(h,a,b,K): K=frozenset(K); return h[K|{a}]+h[K|{b}]-h[K|{a,b}]-h[K]==0
left=[277,333,373,419,421,590,612,874,879,910,918,940,1138,1185,1198,1313]; res={}
for b in left:
    h=H(by[b]); v=set()
    for i,j,k,l in itertools.permutations(range(1,6),4):
        for M in ([],[x for x in range(1,6) if x not in (i,j,k,l)]):
            if ci(h,i,j,M) and ci(h,i,k,[l]+M) and ci(h,k,l,[i]+M) and ci(h,k,l,[j]+M) and not (ci(h,i,k,M) and ci(h,k,l,M)): v.add(len(M))
    res[b]=v
print('violate (I:2):',[b for b in left if res[b]],len([b for b in left if res[b]]))
print('  with M empty:',[b for b in left if 0 in res[b]]); print('  only with |M|=1:',[b for b in left if res[b]=={1}]); print('  no violation:',[b for b in left if not res[b]])
lin=[e for e in cls if e['status']=='entropic']; mat=[e for e in lin if max(e['h'][:5])==1]
print('entropic orbits',len(lin),' matroidal (all h(i)<=1):',len(mat),' rays',sum(e['size'] for e in mat),' ranks',sorted(e['h'][-1] for e in mat),' non-entropic matroidal:',sum(1 for e in cls if e['status']!='entropic' and max(e['h'][:5])<=1))
print('fields of matroidal orbits',sorted(e['certificate']['p'] for e in mat))
print('GF(5) orbits:',[(e['id'],e['bbs'],e['h'],e['size']) for e in lin if e['certificate']['p']==5])
# Conditional Ingleton inequalities [3cI], [4cI] of arXiv:2012.04092 = (IV'), (V') of arXiv:1207.5742 (valid for almost entropic points), for all nonempty groups X,Y,Z,U:
#   [3cI]: I(X;Z|U)=0=I(X;U|Z) => ingl(X,Y)>=0 ;  [4cI]: I(X;Z|U)=0=I(Z;U|X) => ingl(X,Y)>=0 ;  ingl(X,Y) = -I(Z;U)+I(Z;U|X)+I(Z;U|Y)+I(X;Y)
def conditional_ingleton(b):
    h=[0]*32; out=set(); P=range(1,32)
    for s,v in zip(S,by[b]['h']): h[sum(1<<(i-1) for i in s)]=v
    I=lambda x,y,K=0: h[K|x]+h[K|y]-h[K|x|y]-h[K]
    for X,Z,U in itertools.product(P,repeat=3):
        if I(X,Z,U): continue
        c=[n for n,z in (('[3cI]',I(X,U,Z)),('[4cI]',I(Z,U,X))) if z==0]
        if c and min(I(Z,U,Y)+I(X,Y) for Y in P)<I(Z,U)-I(Z,U,X): out|=set(c)
    return out
V={b:conditional_ingleton(b) for b in left}
for n in ('[3cI]','[4cI]'): print('violate %s for some groups of variables:'%n,[b for b in left if n in V[b]])
print('violate neither [3cI] nor [4cI]:',[b for b in left if not V[b]])
eleven=[277,373,421,590,879,910,918,940,1138,1185,1198]
assert [b for b in left if res[b]]==eleven and [b for b in left if 0 in res[b]]==[277,879,910,918,1138] and [b for b in left if '[4cI]' in V[b]]==eleven and '[3cI]' in V[874] and [b for b in left if not V[b]]==[333,419,612,1313]
assert (len(mat),sum(e['size'] for e in mat))==(18,154) and not any(e['status']!='entropic' and max(e['h'][:5])<=1 for e in cls); print('the numbers quoted in solution.md are confirmed')
