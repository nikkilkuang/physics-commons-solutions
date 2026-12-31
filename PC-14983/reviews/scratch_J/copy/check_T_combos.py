"""Rigidity of T: exclude every double-eye configuration if e(c_i) has a definite sign for one i.
Pencil Pi_c: Y=c Z, Z=X(X-1), through p1=(0,0), p2=(1,0). Contact function on Pi_{c_i} is Z^2*e(c_i)*(sign s).
Convention: P=G(c)Z^2 with G>0 at c_1,c_3 and G<0 at c_2 (alpha>0); d/dt(Y-c_i Z)=Z^2 e(c_i).
Interlacing: rho_1<g1<rho_2<g2<rho_3 at both ends, c_1<g1<c_2<g2<c_3.
Notation of the text (2.2, 2.3): p1=p, p2=q, e(c_i)=xi_i/d, rho_j=the directions varrho_j at p and sigma_j at q. The cyclic orders ccw1, ccw2 are those of section 2.2; they are
asserted for explicit examples in make_figures2.py. (The enumeration uses only which separatrices are neighbours; reversing the order at one point would not change it.)"""
import itertools
def pos_p1(sep,i,s):   # +1 above Pi_{c_i}, -1 below. sep=('R'|'L',j)
    side,j=sep
    if j!=i: gt=(j>i)               # rho_j > c_i ?
    else:                            # root of alpha*prod(c-c_i)+e =0 at X=0, i.e. N(0,c)=0 with N=F3(X-1/2)+e, F3=-2 alpha prod
        # N(0,c)=alpha prod(c-c_j)+e(c); near c_i: rho-c_i has sign -e/prod' ; prod'(c_i)>0 for i=1,3, <0 for i=2
        gt=(-s*(1 if i in(1,3) else -1))>0
    return (-1 if gt else 1) if side=='R' else (1 if gt else -1)      # Z<0 on the right of p1, Z>0 on the left
def pos_p2(sep,i,s):
    side,j=sep
    if j!=i: gt=(j>i)
    else: gt=(s*(1 if i in(1,3) else -1))>0                            # N(1,c)=-alpha prod + e
    return (-1 if gt else 1) if side=='L' else (1 if gt else -1)      # Z<0 on the left of p2, Z>0 on the right
def out1(sep): return (sep[1] in(1,3))==(sep[0]=='R')                  # X'>0 on strands 1,3; X'<0 on strand 2
def out2(sep): return (sep[1] in(1,3))==(sep[0]=='R')
ccw1=[('R',3),('R',2),('R',1),('L',3),('L',2),('L',1)]
ccw2=[('R',1),('R',2),('R',3),('L',1),('L',2),('L',3)]
trip1=[tuple(ccw1[(a+k)%6] for k in range(3)) for a in range(6)]
trip2=[tuple(ccw2[(a-k)%6] for k in range(3)) for a in range(6)]       # clockwise order at p2
surv=0;tot=0
for t1 in trip1:
    for t2 in trip2:
        if any(out1(x)==out2(y) for x,y in zip(t1,t2)): continue      # an orbit leaves one point and enters the other
        for i in (1,2,3):
            for s in (1,-1):
                tot+=1; bad=False
                for x,y in zip(t1,t2):
                    a,b=pos_p1(x,i,s),pos_p2(y,i,s)
                    start,end=(a,b) if out1(x) else (b,a)
                    if start!=end and (end-start)*s<0: bad=True       # flow crosses Pi_{c_i} only in direction s
                if not bad: surv+=1; print('NOT excluded:',t1,t2,'i=',i,'s=',s)
print('checked',tot,'cases; surviving',surv)
assert surv==0
