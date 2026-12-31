# Taylor integrator with gmpy2 (own code): field  P = sum p_ab x^a y^b , Q = sum q_ab x^a y^b , a+2b<=4 resp. 5
import gmpy2
from gmpy2 import mpfr
from operator import mul
gmpy2.get_context().precision=230
ORDER=36
Pm=[(0,0),(1,0),(2,0),(3,0),(4,0),(0,1),(1,1),(2,1),(0,2)]
Qm=[(0,0),(1,0),(2,0),(3,0),(4,0),(5,0),(0,1),(1,1),(2,1),(3,1),(0,2),(1,2)]
def conv(a,b,n):   # coefficient n of a*b
    return sum(map(mul,a[:n+1],b[n::-1]))
def taylor(p,q,x0,y0,order=ORDER,sg=1):
    """Taylor coefficients of the solution of z'=sg*F(z)"""
    X=[x0];Y=[y0]; X2=[];Y2=[];X3=[];X4=[];X5=[];XY=[];X2Y=[];X3Y=[];XY2=[]
    ONE=mpfr(1)
    p00,p10,p20,p30,p40,p01,p11,p21,p02=[p.get(m,mpfr(0)) for m in Pm]
    q00,q10,q20,q30,q40,q50,q01,q11,q21,q31,q02,q12=[q.get(m,mpfr(0)) for m in Qm]
    for n in range(order):
        X2.append(conv(X,X,n));Y2.append(conv(Y,Y,n));XY.append(conv(X,Y,n))
        X3.append(conv(X2,X,n));X4.append(conv(X2,X2,n));X5.append(conv(X4,X,n))
        X2Y.append(conv(X2,Y,n));X3Y.append(conv(X2,XY,n));XY2.append(conv(XY,Y,n))
        a=p10*X[n]+p20*X2[n]+p30*X3[n]+p40*X4[n]+p01*Y[n]+p11*XY[n]+p21*X2Y[n]+p02*Y2[n]
        b=q10*X[n]+q20*X2[n]+q30*X3[n]+q40*X4[n]+q50*X5[n]+q01*Y[n]+q11*XY[n]+q21*X2Y[n]+q31*X3Y[n]+q02*Y2[n]+q12*XY2[n]
        if n==0: a+=p00; b+=q00
        X.append(sg*a/(n+1));Y.append(sg*b/(n+1))
    return X,Y
def horner(c,h):
    s=mpfr(0)
    for a in reversed(c): s=s*h+a
    return s
def stepsize(X,Y,eps_exp):
    n=len(X)-1
    m=max(abs(X[n]),abs(Y[n]),abs(X[n-1]),abs(Y[n-1]))
    if m==0: return mpfr(1)
    r=gmpy2.exp((eps_exp*gmpy2.log(mpfr(10))-gmpy2.log(m))/n)
    return min(r,mpfr(1))
def F(p,q,x,y):
    P=sum(c*x**a*y**b for (a,b),c in p.items()); Q=sum(c*x**a*y**b for (a,b),c in q.items()); return P,Q
def DF(p,q,x,y):
    d=[[mpfr(0)]*2 for _ in range(2)]
    for r,f in enumerate((p,q)):
        for (a,b),c in f.items():
            if a: d[r][0]+=c*a*x**(a-1)*y**b
            if b: d[r][1]+=c*b*x**a*y**(b-1)
    return d
def newton(p,q,x,y,it=12):
    for _ in range(it):
        P,Q=F(p,q,x,y); d=DF(p,q,x,y); det=d[0][0]*d[1][1]-d[0][1]*d[1][0]
        x,y=x-(d[1][1]*P-d[0][1]*Q)/det, y-(d[0][0]*Q-d[1][0]*P)/det
    return x,y
def to_section(p,q,x,y,xs,sg=1,eps_exp=-62,maxstep=3000,box=30,events=None):
    """integrate until x(t)=xs ; returns y at the crossing, number of steps. None if it leaves the box"""
    for k in range(maxstep):
        X,Y=taylor(p,q,x,y,ORDER,sg); h=stepsize(X,Y,eps_exp)
        xn=horner(X,h); yn=horner(Y,h)
        if (x-xs)*(xn-xs)<0:
            lo,hi=mpfr(0),h; t=h*abs(x-xs)/abs(xn-x)
            for _ in range(200):
                f=horner(X,t)-xs
                if f*(x-xs)>0: lo=t
                else: hi=t
                df=horner([i*X[i] for i in range(1,len(X))],t)
                tn=t-f/df if df!=0 else (lo+hi)/2
                if not(lo<=tn<=hi): tn=(lo+hi)/2
                if abs(tn-t)<mpfr(10)**(-64)*h: t=tn; break
                t=tn
            return horner(Y,t),k+1
        x,y=xn,yn
        if abs(x)>box or abs(y)>box*box: return None,k+1
    return None,maxstep
if __name__=='__main__':
    import time
    t=time.time()
    p={(0,2):mpfr(8),(2,1):mpfr(-19),(4,0):mpfr(9),(0,1):mpfr('0.1')}; q={(1,2):mpfr(26),(3,1):mpfr(-30),(1,0):mpfr('0.01')}
    for _ in range(100): taylor(p,q,mpfr('0.31'),mpfr('-0.42'))
    print('ms/step',(time.time()-t)*10)
