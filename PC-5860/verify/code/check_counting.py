#!/usr/bin/env python3
"""Brute-force test of the counting lemma 4.3: for a set BAD of integers > k0 with (i) min BAD >= Q, (ii) any two elements differ by >= Q
(the separation property of Lemma 4.2), and any rooted tree whose internal nodes have >=2 children, internal weights > k0 and leaf weights
<= k0 < Q, the number N of internal nodes with weight in BAD satisfies N <= max(0, 2|T|/Q-1).
(a) exact maximum of N over ALL trees of weight k <= KMAX by dynamic programming, for extremal BAD (greedy arithmetic progressions, all
offsets) and random BAD;  (b) negative control: without separation the bound fails.   usage: check_counting.py [KMAX]"""
import random, sys
def worst(bad,k0,K):
    """best[k]=max number of bad internal nodes in a tree of weight k; forest[k]=max over multisets of >=1 trees of total weight k"""
    best=[None]*(K+1); forest=[None]*(K+1); forest[0]=0
    for k in range(1,K+1):
        # root with >=2 children: first child weight i<k, rest a nonempty forest of weight k-i
        v=None
        if k<=k0: v=0                                           # leaf
        else:
            m=max((best[i]+forest[k-i] for i in range(1,k) if best[i] is not None and forest[k-i] is not None),default=None)
            v=None if m is None else m+(1 if k in bad else 0)
        best[k]=v; forest[k]=max([x for x in [v]+[best[i]+forest[k-i] for i in range(1,k) if best[i] is not None and forest[k-i] is not None] if x is not None],default=None)
    return best
K=int(sys.argv[1]) if len(sys.argv)>1 else 110; random.seed(3); tests=0; tight=0; ok=True
for k0 in (1,2,3):
    for Q in (4,5,6,7,9,12,17):
        if Q<=k0: continue
        sets=[set(range(o,K+1,Q)) for o in range(Q,2*Q)]
        for _ in range(8):
            s=set(); x=Q+random.randint(0,Q)
            while x<=K: s.add(x); x+=Q+random.randint(0,3)
            sets.append(s)
        for bad in sets:
            b=worst(bad,k0,K); tests+=1
            for k in range(1,K+1):
                if b[k] is None: continue
                bound=max(0,2*k/Q-1)
                if b[k]>bound+1e-12: ok=False; print('VIOLATION',k0,Q,k,b[k],bound)
                if b[k]>0 and bound-b[k]<0.5: tight+=1
print(f'counting lemma: {tests} bad sets, all trees of weight <= {K}: bound holds: {ok}; near-equality (gap<1/2) cases: {tight}')
b=worst(set(range(8,K+1)),1,K); print('negative control (no separation, Q=8): bound violated:',any(b[k]>max(0,2*k/8-1) for k in range(1,K+1) if b[k] is not None))
