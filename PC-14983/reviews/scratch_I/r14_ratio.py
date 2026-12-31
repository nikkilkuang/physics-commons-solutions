# Model of Prop. 6: t'=eps-independent return maps with power laws; count crossings; ratio nu'/nu -> phi ; both sequences for eps>0 only
import math
def turns(lam,lnC,Le,L0,sgn):
    # x_{j+1}=C (x_j - eps)^lam ; work with L=-ln x ; eps=exp(-Le) ; sgn=+1: eps>0 (threshold t=eps), sgn=-1: eps<0
    L=L0;n=0
    while n<10**6:
        if sgn>0:
            if L>=Le: return n            # x_n<=eps : passed to the other side
            y=L-math.log1p(-math.exp(L-Le)) if Le-L>1e-12 else 1e300
        else:
            y=L-math.log1p(math.exp(min(L-Le,700))) if L-Le<700 else Le
            if n>5000: return None        # stays (limit cycle)
        L=lam*y-lnC; n+=1
    return None
for l in ((3,1,4),(3,1,3),(1.5,1,1.7),(4,1,3)):
    l1,l2,l3=l; lg=l3*l3/(l1*l2); lgp=l2*l3/(l1*l1); phi=math.log(lg)/abs(math.log(lgp))
    row=[]
    for u in (5,20,80,320,700):
        Le=math.exp(u) if u<700 else 1e303
        a=turns(lg,1.3,Le,30.,1); b=turns(1/lgp,-2.1,Le,45.,1); row.append((a,b,round(b/a,3)))
    neg=(turns(lg,1.3,1e6,30.,-1),turns(1/lgp,-2.1,1e6,45.,-1))
    print(l,'lam',round(lg,4),round(lgp,4),'phi=%.4f'%phi,row,'eps<0:',neg)
