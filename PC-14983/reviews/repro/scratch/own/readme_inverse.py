# (a) own enumeration for Lemma 4 (independent coding): number of combinations and survivors, from the tables printed in the proof of Lemma 4 for E1>0, E2>0,
#     and from first principles (signs of rho_j-c_i, sigma_j-c_i) for all i and both signs. Also sensitivity to the cyclic order.
import itertools
OUT_P={'R1','R3','L2'}; OUT_Q={'L2','R1','R3'}                      # (2.8)
CCW_P=['R3','R2','R1','L3','L2','L1']; CCW_Q=['R1','R2','R3','L1','L2','L3']
def above(i,s,at):                                                  # s=sign E_i. at p: E_i>0 -> rho_1<c_1, rho_2>c_2, rho_3<c_3 ; at q: sigma_1>c_1, sigma_2<c_2, sigma_3>c_3 (text)
    T={}
    for j in (1,2,3):
        if j!=i: gt=j>i                                             # root above c_i iff j>i
        else: gt={'p':{1:False,2:True,3:False},'q':{1:True,2:False,3:True}}[at][i]; gt=gt if s>0 else not gt
        if at=='p': T['R%d'%j]=not gt; T['L%d'%j]=gt                # R_j above iff rho_j<c_i ; L_j above iff rho_j>c_i
        else: T['R%d'%j]=gt; T['L%d'%j]=not gt                      # R_j^q above iff sigma_j>c_i ; L_j^q above iff sigma_j<c_i
    return T
tab={(1,'p'):'R1a R2b R3b L1b L2a L3a',(1,'q'):'L1b L2b L3b R1a R2a R3a',(2,'p'):'R1a R2b R3b L1b L2a L3a',(2,'q'):'L1a L2a L3b R1b R2b R3a'}
for (i,at),v in tab.items():
    assert {w[:2]:w[2]=='a' for w in v.split()}==above(i,1,at),(i,at)
print('tables (a)/(b) in the proof of Lemma 4 for E_1>0 and E_2>0 agree with 2.2')
def run(orderq):
    tot=surv=0
    for a in range(6):
        tp=[CCW_P[(a+k)%6] for k in range(3)]
        for b in range(6):
            tq=[CCW_Q[(b+orderq*k)%6] for k in range(3)]
            if any((x in OUT_P)==(y in OUT_Q) for x,y in zip(tp,tq)): continue
            for i in (1,2,3):
                for s in (1,-1):
                    tot+=1; P,Q=above(i,s,'p'),above(i,s,'q'); good=True
                    for x,y in zip(tp,tq):
                        st,en=(P[x],Q[y]) if x in OUT_P else (Q[y],P[x])
                        if st!=en and (en-st)*s<0: good=False
                    surv+=good
    return tot,surv
print('own enumeration, opposite cyclic orders at p and q (correct):',run(-1)); print('own enumeration, same cyclic orders (wrong geometry)          :',run(+1))
# all matchings without any cyclic-order condition: is the order needed at all?
tot=surv=0
for tp in itertools.combinations(CCW_P,3):
    for tq in itertools.permutations(CCW_Q,3):
        if any((x in OUT_P)==(y in OUT_Q) for x,y in zip(tp,tq)): continue
        for i in (1,2,3):
            for s in (1,-1):
                P,Q=above(i,s,'p'),above(i,s,'q'); tot+=1
                surv+=all(not((lambda st,en: st!=en and (en-st)*s<0)(*((P[x],Q[y]) if x in OUT_P else (Q[y],P[x])))) for x,y in zip(tp,tq))
print('any three pairs, no cyclic condition: cases',tot,'survivors',surv,'(so the cyclic-order condition is needed for the lemma)')
