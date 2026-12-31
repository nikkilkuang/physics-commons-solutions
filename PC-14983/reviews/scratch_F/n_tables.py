# Recompute what can be recomputed from the printed data of 6.3 / 6.4 alone.
from math import log
def A(l): return log(l[2]**2/(l[0]*l[1])), log(l[0]**2/(l[1]*l[2]))
for l in [(3,1,4),(1.5,1,1.7),(3,1,3),(4,1,3)]:
    a=A(l); print("l",l,"A1,A2 = %.6f %.6f  A1/A2=%.6f  m=%.6f"%(a[0],a[1],a[0]/a[1],abs(log(a[0]/a[1]))))
print("first table, last column from the printed residues (type X, (3.2)):")
for d,p,q,pr in [(0.10,(3.284,4.372),(3.397,4.492),1.8732),(0.05,(3.147,4.194),(3.210,4.264),1.9541),(0.02,(3.060,4.079),(3.086,4.109),2.0162)]:
    l1p,l3p=p; l1q,l3q=q; l2=1.0
    S1=log(l3p/l1p); M=log(l1p/l2); S2=log(l3q/l1q); Mp=log(l2/l3q)
    r=(S1+S2+M)/abs(S1+S2+Mp)
    # rounding interval of the residues +-0.0005
    import itertools
    lo,hi=9,0
    for e in itertools.product((-5e-4,5e-4),repeat=4):
        a1,a3,b1,b3=l1p+e[0],l3p+e[1],l1q+e[2],l3q+e[3]
        rr=(log(a3/a1)+log(b3/b1)+log(a1))/abs(log(a3/a1)+log(b3/b1)-log(b3))
        lo=min(lo,rr);hi=max(hi,rr)
    print("  d=%.2f: %.4f, range from rounding [%.4f, %.4f], printed %.4f"%(d,r,lo,hi,pr))
print("second table, predicted columns:")
for l,eta in [((3,1,4),40),((4,1,3),40),((1.5,1,1.7),80)]:
    ea=eta+0.5*(l[2]/l[1]-1)*eta; eb=eta+l[1]/l[0]*(ea-eta)
    print("  l",l,"eta",eta,": S2->I' %.2f, I'->I %.2f, gate %.2f"%(ea/l[0],eb/l[1],eta/l[1]))
