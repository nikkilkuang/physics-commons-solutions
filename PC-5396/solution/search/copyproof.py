"""Copy-lemma linear programs with exact certificates (used to FIND the certificates; ../verify.py re-checks them independently).

Copy structure: a list of steps {'A':[..],'D':[..],'k':k}.  Variables are numbered 1..n0 (originals), copies get the next numbers.
A step adds k copies B_1..B_k of the block B_0=A which, given x_D, are i.i.d. with B_0 and independent of all variables present so far.
Consequences used, valid for every entropy vector:
  ('iso',t,S,T)  x(S)=x(T)   S inside D u B_0 u..u B_k, T the image of S under a permutation of the blocks of step t
  ('ind',t,S)    x(S)-x(D) = sum over the nonempty parts P of S\\D in {old variables}, B_1, .., B_k of (x(D u P)-x(D)),  D inside S
prove(c,steps,n0): multipliers with  scale*c = sum m I(i;j|K) + sum z (equality), m>=0; HiGHS finds them, integers are checked exactly.
prove(c,steps,n0,shannon=False): the same without inequalities, i.e. a proof of c = 0."""
import functools, itertools, json, numpy as np, scipy.sparse as sp, highspy
from itertools import combinations
if not __debug__: raise SystemExit('run Python without -O: the checks use assert')
def bits(m): return [i+1 for i in range(m.bit_length()) if m>>i&1]
def mk(L): return sum(1<<(x-1) for x in set(L))
def equalities(steps,n0):
    n=n0; eqs=[]
    for t,st in enumerate(steps):
        old=(1<<n)-1; B=[list(st['A'])]
        for _ in range(st['k']): B.append(list(range(n+1,n+1+len(st['A'])))); n+=len(st['A'])
        D=mk(st['D']); Dl=bits(D); a=len(B[0])
        def assemble(ps,d): return d|sum(1<<(blk[i]-1) for blk,p in zip(B,ps) for i in range(a) if p>>i&1)
        for ps in itertools.product(range(1<<a),repeat=len(B)):
            qs=tuple(sorted(ps,reverse=True))
            if qs!=ps:
                for r in range(len(Dl)+1):
                    for d in combinations(Dl,r): S,T=assemble(ps,mk(d)),assemble(qs,mk(d)); eqs.append((('iso',t,S,T),{S:1,T:-1}))
        groups=[old&~D]+[mk(b) for b in B[1:]]; free=(old|sum(groups[1:]))&~D; sub=free
        while sub:
            parts=[sub&g for g in groups if sub&g]
            if len(parts)>1:
                e={}
                for S,v in [(sub|D,1),(D,len(parts)-1)]+[(D|P,-1) for P in parts]:
                    if S: e[S]=e.get(S,0)+v
                eqs.append((('ind',t,sub|D),{S:v for S,v in e.items() if v}))
            sub=(sub-1)&free
    return eqs,n
def elementals(n):
    out=[]
    for i,j in combinations(range(1,n+1),2):
        a,b=1<<(i-1),1<<(j-1); R=((1<<n)-1)&~(a|b); K=R
        while True:
            e={K|a:1,K|b:1,K|a|b:-1}
            if K: e[K]=-1
            out.append(((i,j,K),e))
            if K==0: break
            K=(K-1)&R
    return out
def lp(cost,A,b,tl=60):
    H=highspy.Highs(); H.setOptionValue('output_flag',False); H.setOptionValue('threads',1); H.setOptionValue('time_limit',float(tl)); nv=A.shape[1]
    l=highspy.HighsLp(); l.num_col_=nv; l.num_row_=A.shape[0]; l.col_cost_=cost; l.col_lower_=np.zeros(nv); l.col_upper_=np.full(nv,highspy.kHighsInf); l.row_lower_=b; l.row_upper_=b
    l.a_matrix_.format_=highspy.MatrixFormat.kRowwise; l.a_matrix_.start_=A.indptr; l.a_matrix_.index_=A.indices; l.a_matrix_.value_=A.data
    H.passModel(l); H.run(); return np.array(H.getSolution().col_value) if H.getModelStatus()==highspy.HighsModelStatus.kOptimal else None
def system(steps,n0,shannon=True): return _system(json.dumps(steps),n0,shannon)
@functools.lru_cache(maxsize=8)
def _system(steps,n0,shannon):
    eqs,n=equalities(json.loads(steps),n0); el=elementals(n) if shannon else []; R=[];C=[];V=[]
    for k,(nm,e) in enumerate(el):
        for S,v in e.items(): R.append(S);C.append(k);V.append(v)
    ne=len(el)
    for k,(nm,e) in enumerate(eqs):
        for S,v in e.items(): R+=[S,S];C+=[ne+2*k,ne+2*k+1];V+=[v,-v]
    return eqs,el,n,sp.csr_matrix((V,(R,C)),shape=(1<<n,ne+2*len(eqs)),dtype=float)
def package(x,eqs,el,c,n,steps):
    """round, check the identity in integers, return the certificate"""
    ne=len(el)
    for q in (1,2,3,4,6,12,60):
        r=np.round(x*q)
        if np.abs(x*q-r).max()<1e-6: break
    else: raise ValueError('rationalisation failed')
    y=[(k,int(r[k])) for k in range(ne) if r[k]]; z=[(k,int(r[ne+2*k]-r[ne+2*k+1])) for k in range(len(eqs)) if r[ne+2*k]!=r[ne+2*k+1]]; tot={}
    for L,F in ((y,el),(z,eqs)):
        for k,v in L:
            for S,w in F[k][1].items(): tot[S]=tot.get(S,0)+v*w
    assert all(v>0 for _,v in y) and {S:v for S,v in tot.items() if v}=={S:q*v for S,v in c.items() if v},'identity'
    return {'copy_steps':steps,'total_variables':n,'scale':q,'shannon':[[el[k][0][0],el[k][0][1],bits(el[k][0][2]),v] for k,v in y],
            'iso':[[eqs[k][0][1],bits(eqs[k][0][2]),bits(eqs[k][0][3]),v] for k,v in z if eqs[k][0][0]=='iso'],'ind':[[eqs[k][0][1],bits(eqs[k][0][2]),v] for k,v in z if eqs[k][0][0]=='ind']}
def prove(c,steps,n0,shannon=True):
    eqs,el,n,A=system(steps,n0,shannon); b=np.zeros(1<<n)
    for S,v in c.items(): b[S]=v
    x=lp(np.concatenate([np.ones(len(el)),np.full(2*len(eqs),1e-3)]),A,b)
    return None if x is None else package(x,eqs,el,c,n,steps)
def exclude(h,steps,n0=5):
    """h: list indexed by mask. Find a valid inequality c on the originals with c.h=-1 (least multiplier sum), or None."""
    eqs,el,n,A=system(steps,n0); N=1<<n0; hv=np.zeros(1<<n); hv[:N]=h; M=sp.vstack([A[N:],sp.csr_matrix(hv.reshape(1,-1)@A)]).tocsr(); b=np.zeros(M.shape[0]); b[-1]=-1
    x=lp(np.concatenate([np.ones(len(el)),np.full(2*len(eqs),1e-3)]),M,b)
    if x is None: return None
    v=A@x; q=next(q for q in (1,2,3,4,6,12,60) if np.abs(x*q-np.round(x*q)).max()<1e-6); c={S:int(round(v[S]*q)) for S in range(1,N) if round(v[S]*q)}
    return c,package(x*q,eqs,el,c,n,steps),sum(w*h[S] for S,w in c.items())
