# Definition of Sigma: is "the two outgoing separatrices of i" always meaningful?  Count of multiplicities.
# Points of index -1: s1,s2,m,m',i,i' are six different points (planar theta graph argument, by hand).
# A point with zero 1-jet has multiplicity >=4; multiplicity 4 => index even (even map (P2,Q2) on the circle), so index -1 needs >=5.
# Enumerate all ways to fill total multiplicity <=10, total index -2 with six points of index -1 and any others.
from itertools import combinations_with_replacement as cwr
def ok_types():
    # (multiplicity, index) allowed: nonzero 1-jet: index in {-1,0,1}, index = multiplicity mod 2 ; zero 1-jet: mult 4 -> index in {-2,0,2}; mult>=5: |index| arbitrary with same parity
    T=[]
    for m in range(1,11):
        for ind in range(-6,7):
            if (m-ind)%2: continue
            if ind in (-1,0,1): T.append((m,ind,'nz'))
            if m==4 and ind in (-2,0,2): T.append((m,ind,'z'))
            if m>=5 and abs(ind)<=m: T.append((m,ind,'z'))
    return T
T=ok_types(); neg=[t for t in T if t[1]==-1]; sols=set()
for six in cwr(neg,6):
    M=sum(t[0] for t in six)
    if M>10: continue
    rest=10-M
    others=[t for t in T if t[0]<=rest]
    for n in range(0,rest+1):
        for o in cwr(others,n):
            if sum(t[0] for t in o)<=rest and sum(t[1] for t in o)==4: sols.add((six,o))
print('solutions',len(sols)); 
for s in list(sols)[:5]: print(s)
