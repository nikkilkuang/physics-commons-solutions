# Lemma 4: independent exhaustive check, everything derived from (sign pattern of n_p, n_q, G_p), not from the table in the text
import itertools
# order data: rho1<g1<rho2<g2<rho3, c1<g1<c2<g2<c3; sigma likewise
def rho_less_c(j,i,sg):   # is rho_j < c_i ?   sg = sign of E_i
    if j<i: return True
    if j>i: return False
    # j==i.  n_p(c_i)=E_i. n_p>0 on (rho1,rho2) and (rho3,inf); <0 on (-inf,rho1),(rho2,rho3)
    if i in (1,3): return sg>0      # c1 lies in (-inf,rho2): n_p(c1)>0 <=> c1>rho1; c3 in (rho2,inf): >0 <=> c3>rho3
    return not (sg>0)               # c2 in (rho1,rho3): n_p(c2)>0 <=> c2<rho2
def sig_less_c(j,i,sg):
    if j<i: return True
    if j>i: return False
    # n_q>0 on (-inf,s1),(s2,s3); <0 on (s1,s2),(s3,inf)
    if i in (1,3): return not (sg>0)   # c1 in(-inf,s2): n_q>0 <=> c1<s1 ; c3 in (s2,inf): >0 <=> c3<s3
    return sg>0                        # c2 in (s1,s3): >0 <=> c2>s2
sgG={1:+1,2:-1,3:+1}   # sign of xdot on direction j
# half lines: angle (as sortable number) computed from slopes: at p slope=-d*rho_j, at q slope=+d*sigma_j
import math
def cyc(point):
    L=[]
    for j in (1,2,3):
        s=(-j if point=='p' else j)*0.1   # monotone model of slopes
        L.append((math.atan2(s,1.0)%(2*math.pi),('R',j)))
        L.append((math.atan2(-s,-1.0)%(2*math.pi),('L',j)))
    L.sort(); return [b for a,b in L]
def outgoing(s):  # xdot>0 : R outgoing, L incoming
    side,j=s
    return (sgG[j]>0)==(side=='R')
def above(point,s,i,sg):
    side,j=s
    if point=='p':
        # h_i ~ -d(rho_j-c_i)x
        less=rho_less_c(j,i,sg)
        return less if side=='R' else (not less)
    else:
        # h_i ~ d(sigma_j-c_i)x'
        less=sig_less_c(j,i,sg)
        return (not less) if side=='R' else less
cp,cq=cyc('p'),cyc('q')
print('ccw order at p:',cp); print('ccw order at q:',cq)
print('outgoing p:',[s for s in cp if outgoing(s)],' outgoing q:',[s for s in cq if outgoing(s)])
def label(b): return 'a' if b else 'b'
for i in (1,2,3):
    for sg in (1,-1):
        print('E_%d%s0:'%(i,'>' if sg>0 else '<'),' p:',' '.join('%s%d(%s)'%(s[0],s[1],label(above('p',s,i,sg))) for s in sorted(cp,reverse=True)),
              ' q:',' '.join('%s%d(%s)'%(s[0],s[1],label(above('q',s,i,sg))) for s in sorted(cq)))
def combos(cyclic_reversed):
    out=[]
    for mp in range(6):
        for mq in range(6):
            if outgoing(cp[mp])==outgoing(cq[mq]): continue
            P=[cp[(mp-1)%6],cp[mp],cp[(mp+1)%6]]
            Q=[cq[(mq-1)%6],cq[mq],cq[(mq+1)%6]]
            for flip in (0,1):
                if cyclic_reversed and flip==0: continue   # ccw order at p (a,b,c) must be (c,b,a) ccw at q
                QQ=Q[::-1] if flip else Q
                out.append(list(zip(P,QQ)))
    return out
for rev in (False,True):
    C=combos(rev); print('combinations (opposite cyclic orders imposed: %s):'%rev,len(C))
    for i in (1,2,3):
        for sg in (1,-1):
            surv=[]
            for con in C:
                ok=True
                for sp_,sq in con:
                    if outgoing(sp_)==outgoing(sq): ok=False;break
                    st,en=(('p',sp_),('q',sq)) if outgoing(sp_) else (('q',sq),('p',sp_))
                    a0,a1=above(*st,i,sg),above(*en,i,sg)
                    if sg>0 and a0 and not a1: ok=False;break
                    if sg<0 and (not a0) and a1: ok=False;break
                if ok: surv.append(con)
            print('   E_%d%s0 survivors:'%(i,'>' if sg>0 else '<'),len(surv),surv[:3])
# relax the 'consecutive' condition, to see how much it is needed
def combos_free():
    out=[]
    for Pp in itertools.combinations(cp,3):
        for Qq in itertools.permutations(cq,3):
            if all(outgoing(a)!=outgoing(b) for a,b in zip(Pp,Qq)):
                # cyclic orders opposite
                ip=[cp.index(a) for a in Pp]; iq=[cq.index(b) for b in Qq]
                def ccw(t): return (t[0]<t[1]<t[2]) or (t[1]<t[2]<t[0]) or (t[2]<t[0]<t[1])
                if ccw(ip)!=ccw(iq): out.append(list(zip(Pp,Qq)))
    return out
C=combos_free(); print('all triples of disjoint arcs with opposite cyclic orders, not nec. consecutive:',len(C))
for i in (1,2,3):
    for sg in (1,-1):
        surv=[]
        for con in C:
            ok=True
            for sp_,sq in con:
                st,en=(('p',sp_),('q',sq)) if outgoing(sp_) else (('q',sq),('p',sp_))
                a0,a1=above(*st,i,sg),above(*en,i,sg)
                if sg>0 and a0 and not a1: ok=False;break
                if sg<0 and (not a0) and a1: ok=False;break
            if ok: surv.append(con)
        print('   E_%d%s0 survivors without consecutiveness:'%(i,'>' if sg>0 else '<'),len(surv), surv[:2])
