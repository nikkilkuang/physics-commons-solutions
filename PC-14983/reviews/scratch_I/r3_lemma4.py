# Independent enumeration for Lemma 4: 3 consecutive separatrices at p and q (alternating), matched with reversed cyclic order,
# monotone crossing of Pi_i.  Uses only the tables derived from the signs of n_p(c_i), n_q(c_i).
from itertools import product, permutations
ccw_p=['R3','R2','R1','L3','L2','L1']            # my own derivation: slopes -d*rho_j
ccw_q=['R1','R2','R3','L1','L2','L3']            # slopes d*sigma_j
out_p={'R1','R3','L2'}; out_q={'L2','R1','R3'}
def above_tables(i,sgn):
    # rho_j<c_i for j<i, > for j>i ; j=i: E1>0: rho1<c1 ; E2>0: rho2>c2 ; E3>0: rho3<c3
    ap={};aq={}
    for j in (1,2,3):
        if j!=i: rho_less = j<i; sig_less = j<i
        else:
            rho_less = {1:True,2:False,3:True}[i]
            sig_less = {1:False,2:True,3:False}[i]   # sigma1>c1, sigma2<c2, sigma3>c3
            if sgn<0: rho_less=not rho_less; sig_less=not sig_less
        ap['R%d'%j]=rho_less; ap['L%d'%j]=not rho_less
        aq['R%d'%j]=not sig_less; aq['L%d'%j]=sig_less
    return ap,aq
tot=0;surv=0
for i in (1,2,3):
    for sgn in (1,-1):
        ap,aq=above_tables(i,sgn)
        for a in range(6):
            tp=[ccw_p[(a+k)%6] for k in range(3)]
            for b in range(6):
                tq=[ccw_q[(b+k)%6] for k in range(3)]
                # planar theta graph: cyclic order reversed: tp[k] joined to tq[2-k]
                ok=True; tot+=1
                pairs=[(tp[k],tq[2-k]) for k in range(3)]
                for (sp_,sq) in pairs:
                    op=sp_ in out_p; oq=sq in out_q
                    if op==oq: ok=False;break
                    start,end=(ap[sp_],aq[sq]) if op else (aq[sq],ap[sp_])
                    # crossing only upwards if sgn>0: above->below impossible ; downwards if sgn<0
                    if sgn>0 and start and not end: ok=False;break
                    if sgn<0 and (not start) and end: ok=False;break
                if ok: surv+=1; print('SURVIVES',i,sgn,pairs)
print('combinations',tot,'survivors',surv)
# also: without assuming the reversed cyclic order (only middle to middle)
surv2=0
for i in (1,2,3):
    for sgn in (1,-1):
        ap,aq=above_tables(i,sgn)
        for a in range(6):
            tp=[ccw_p[(a+k)%6] for k in range(3)]
            for b in range(6):
                tq=[ccw_q[(b+k)%6] for k in range(3)]
                for perm in permutations(range(3)):
                    ok=True
                    for k in range(3):
                        sp_,sq=tp[k],tq[perm[k]]
                        op=sp_ in out_p; oq=sq in out_q
                        if op==oq: ok=False;break
                        start,end=(ap[sp_],aq[sq]) if op else (aq[sq],ap[sp_])
                        if sgn>0 and start and not end: ok=False;break
                        if sgn<0 and (not start) and end: ok=False;break
                    if ok: surv2+=1; print('no cyclic order assumption, survives',i,sgn,tp,tq,perm)
print('survivors without cyclic order:',surv2)
# E=0 case: which triples are possible with the on-parabola separatrices free
