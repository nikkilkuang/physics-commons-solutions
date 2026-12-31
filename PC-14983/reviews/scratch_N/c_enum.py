# own enumeration for Lemma 4
import itertools
# cyclic ccw orders
Op=['R3','R2','R1','L3','L2','L1']; Oq=['R1','R2','R3','L1','L2','L3']
G_sign={1:+1,2:-1,3:+1}
def typ_p(s): # out(+)/in(-)
    side=1 if s[0]=='R' else -1
    return side*G_sign[int(s[1])]
def typ_q(s): return typ_p(s)
def above_p(s,i,xi):
    j=int(s[1])
    # sign(rho_j-c_i)
    if j<i: sg=-1
    elif j>i: sg=1
    else:
        # xi1>0 <=> rho1<c1 ; xi2>0 <=> rho2>c2 ; xi3>0 <=> rho3<c3
        sg={1:-1,2:1,3:-1}[i]*xi
    # R above iff rho<c ; L above iff rho>c
    return (sg<0) if s[0]=='R' else (sg>0)
def above_q(s,i,xi):
    j=int(s[1])
    if j<i: sg=-1
    elif j>i: sg=1
    else:
        # xi1>0<=>sigma1>c1; xi2>0<=>sigma2<c2; xi3>0<=>sigma3>c3
        sg={1:1,2:-1,3:1}[i]*xi
    return (sg>0) if s[0]=='R' else (sg<0)
def nb(O,s):
    k=O.index(s); return O[(k-1)%6],O[(k+1)%6]
def ok_edge(sp_,sq,i,xi):
    # direction
    tp,tq=typ_p(sp_),typ_q(sq)
    if tp==tq: return False
    if i is None: return True
    ap,aq=above_p(sp_,i,xi),above_q(sq,i,xi)
    start,end=(ap,aq) if tp>0 else (aq,ap)
    # xi>0: only upward crossings: above -> above ; xi<0: below->below
    if xi>0 and start and not end: return False
    if xi<0 and (not start) and end: return False
    return True
tot=0
for i in (None,1,2,3):
    for xi in ((1,-1) if i else (0,)):
        surv=[];cnt=0
        for mp in Op:
            for mq in Oq:
                if typ_p(mp)==typ_q(mq): continue
                np1,np2=nb(Op,mp); nq1,nq2=nb(Oq,mq)
                for pair in (((np1,nq1),(np2,nq2)),((np1,nq2),(np2,nq1))):
                    cnt+=1
                    if ok_edge(mp,mq,i,xi) and all(ok_edge(u,v,i,xi) for u,v in pair):
                        # orientation compatible matching: ccw neighbour at p <-> cw neighbour at q
                        surv.append((mp+'-'+mq,[u+'-'+v for u,v in pair], 'planar' if pair[0]==(np1,nq2) else 'nonplanar'))
        print('contact index',i,'sign',xi,'combos',cnt,'survivors',len(surv))
        if i: 
            for s in surv: print('   ',s)
        else:
            print('   planar without constraints:',sum(1 for s in surv if s[2]=='planar'))
# print tables
for i in (1,2,3):
    for xi in (1,-1):
        print(i,xi,'p:',{s:('a' if above_p(s,i,xi) else 'b')+('o' if typ_p(s)>0 else 'i') for s in ['R1','R2','R3','L1','L2','L3']})
        print('     q:',{s:('a' if above_q(s,i,xi) else 'b')+('o' if typ_q(s)>0 else 'i') for s in ['R1','R2','R3','L1','L2','L3']})
