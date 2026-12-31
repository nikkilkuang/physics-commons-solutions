# Independent enumeration for Lemma 4 (exclusion).
# Separatrices: p ccw order R3,R2,R1,L3,L2,L1 ; q ccw order R1,R2,R3,L1,L2,L3
# outgoing at p: R1,R3,L2 ; outgoing at q: L2,R1,R3
from itertools import product
P=['R3','R2','R1','L3','L2','L1']; Q=['R1','R2','R3','L1','L2','L3']
outP={'R1','R3','L2'}; outQ={'L2','R1','R3'}
def above_p(s,i,sgn):
    # R_j above iff rho_j<c_i ; L_j above iff rho_j>c_i
    side,j=s[0],int(s[1])
    # sign E_i>0: rho_1<c1 ; rho_2>c2 ; rho_3<c3
    if j<i: less=True
    elif j>i: less=False
    else:
        less={1:sgn>0,2:sgn<0,3:sgn>0}[i]
    return less if side=='R' else (not less)
def above_q(s,i,sgn):
    side,j=s[0],int(s[1])
    # sigma_j>c_i for j>i, sigma_j<c_i for j<i ; E_1>0: sigma1>c1; E2>0: sigma2<c2; E3>0: sigma3>c3
    if j<i: greater=False
    elif j>i: greater=True
    else:
        greater={1:sgn>0,2:sgn<0,3:sgn>0}[i]
    return greater if side=='R' else (not greater)
surv=0; tot=0
for i in (1,2,3):
    for sgn in (1,-1):
        for a in range(6):
            for b in range(6):
                tp=[P[(a-1)%6],P[a],P[(a+1)%6]]
                for orient in (1,-1):
                    tq=[Q[(b-orient)%6],Q[b],Q[(b+orient)%6]]
                    ok=True
                    for sp,sq in zip(tp,tq):
                        if (sp in outP)==(sq in outQ): ok=False;break   # one must be outgoing, the other incoming
                        ap,aq=above_p(sp,i,sgn),above_q(sq,i,sgn)
                        start,end=(ap,aq) if sp in outP else (aq,ap)
                        # crossing only upwards if sgn>0, only downwards if sgn<0
                        if sgn>0 and start and not end: ok=False;break
                        if sgn<0 and (not start) and end: ok=False;break
                    tot+=1
                    if ok:
                        surv+=1; print('survivor',i,sgn,tp,tq,orient)
print('total',tot,'survivors',surv)
# sanity check: with no sign constraint, is the true double eye among the candidates?
tp=['R3','R2','R1'];tq=['L3','L2','L1']
print([ (sp in outP)!=(sq in outQ) for sp,sq in zip(tp,tq)])
