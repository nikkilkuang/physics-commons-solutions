# independent enumeration for Lemma 4: all theta-graph attachments, all sign cases
import itertools
# cyclic (ccw) orders
ordp=['R3','R2','R1','L3','L2','L1']; ordq=['R1','R2','R3','L1','L2','L3']
outp={'R1','R3','L2'}; inp={'R2','L1','L3'}
outq={'L2','R1','R3'}; inq={'L1','L3','R2'}
def above_p(s,i,E):   # R_j above iff rho_j<c_i ; L_j above iff rho_j>c_i
    j=int(s[1])
    if j<i: less=True
    elif j>i: less=False
    else:
        # E_1>0<=>rho1<c1 ; E_2>0<=>rho2>c2 ; E_3>0<=>rho3<c3
        less = (E>0) if i in (1,3) else (E<0)
    return less if s[0]=='R' else (not less)
def above_q(s,i,E):   # R_j^q above iff sigma_j>c_i ; L_j^q above iff sigma_j<c_i
    j=int(s[1])
    if j<i: less=True
    elif j>i: less=False
    else:
        # E_1>0<=>sigma1>c1 ; E_2>0<=>sigma2<c2 ; E_3>0<=>sigma3>c3
        less = (E<0) if i in (1,3) else (E>0)
    return (not less) if s[0]=='R' else less
tot=0; surv={}
def triples(o): return [(o[k],o[(k+1)%6],o[(k+2)%6]) for k in range(6)]
# without the constraint of planarity (orientation reversal) and with it
for planar in (False,True):
    for i in (1,2,3):
        for E in (1,-1):
            n=0
            for tp in triples(ordp):
                for tq in triples(ordq):
                    qs=[tq[::-1]] if planar else [tq,tq[::-1]]
                    for t in qs:
                        ok=True
                        for a,b in zip(tp,t):
                            # directions compatible
                            if a in outp:
                                if b not in inq: ok=False;break
                                st,en=above_p(a,i,E),above_q(b,i,E)
                            else:
                                if b not in outq: ok=False;break
                                st,en=above_q(b,i,E),above_p(a,i,E)
                            if E>0 and st and not en: ok=False;break
                            if E<0 and (not st) and en: ok=False;break
                        tot+=1
                        if ok: n+=1
            surv[(planar,i,E)]=n
print("survivors:",surv)
# sanity: without any E-constraint the T-configuration must survive
cnt=0
for tp in triples(ordp):
    for tq in triples(ordq):
        t=tq[::-1]
        if all(((a in outp) and (b in inq)) or ((a in inp) and (b in outq)) for a,b in zip(tp,t)): cnt+=1
print("direction-compatible planar combinations:",cnt)
