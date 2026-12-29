# own test of the division in B1a ("Used in") with other choices of the functions of [A 4.1], in exact arithmetic of logs (mpmath)
import mpmath as mp, random
mp.mp.dps=25; random.seed(11)
def bump(t):                       # smooth step on [0,1]
    if t<=0: return mp.mpf(0)
    if t>=1: return mp.mpf(1)
    a=mp.e**(-1/t); b=mp.e**(-1/(1-t)); return a/(a+b)
# varpi convex, 0 for t<=0, t-1/2 for t>=1: varpi' = bump (int_0^1 bump = 1/2 by symmetry)
def dvarpi(t): return bump(t)
def varpi(t):
    if t<=0: return mp.mpf(0)
    if t>=1: return t-mp.mpf(1)/2
    return mp.quad(bump,[0,t])
# c~_M : concave, = y for y<=M, constant for y>=2M: derivative 1-bump((y-M)/M)
def ctil(y,M):
    if y<=M: return y
    z=min(y,2*M); return M+mp.quad(lambda s: 1-bump((s-M)/M),[M,z])
bad=dict(low=0,w=0,yd=0,n5=0); up=n2=0; upv=n2v=0; cnt=0
for trial in range(6):
    d=mp.mpf(10)**random.uniform(-2,-.3); M=max(mp.mpf(5)/2*d,mp.mpf(10)**random.uniform(.05,1.2)); R=mp.mpf(10)**random.uniform(.5,2.5); ja=random.uniform(1,4); Ym=8*R*mp.e**(2*ja); g=mp.mpf(10)
    while (4*g*Ym/M)**(1/g)>mp.mpf(5)/4: g*=mp.mpf('1.05')
    lam1=mp.log(2*M/d)+1
    I12=mp.quad(lambda s: g*ctil(s,M)**(g-1),[M,mp.mpf(3)/2*M,mp.mpf(19)/10*M,2*M])
    def G(Y):
        if Y<=M: return Y**g
        if Y<=2*M: return M**g+mp.quad(lambda s: g*ctil(s,M)**(g-1),[M,(M+Y)/2,Y])
        return M**g+I12+g*ctil(2*M,M)**(g-1)*(Y-2*M)
    for lam in (mp.mpf(0),lam1*random.random(),lam1,lam1*random.uniform(1,2)):
        for Y in (d*mp.e**lam*random.uniform(.9,1.2), 2*Ym*random.random(), 2*Ym, 2*Ym*mp.e**(g*random.uniform(.5,2))):
            gG=(d**-g)*mp.e**(-g*lam)*G(Y); N=d*(1+varpi(gG-1))**(1/g); w=dvarpi(gG-1)*gG/(1+varpi(gG-1)); cnt+=1
            bad['low']+=N<d*(1-mp.mpf(10)**-25); bad['w']+=not(0<=w<=2); bad['yd']+=(w>0 and Y<=d)
            if Y<=2*Ym: up+=N>3*M; n2+=(lam>=lam1 and N>d*(1+mp.mpf(10)**-25))
            else: upv+=N>3*M; n2v+=(lam>=lam1 and N>d*(1+mp.mpf(10)**-25))
    for _ in range(3):
        Y=random.uniform(float(2*d),float(M)); gG=(Y/d)**g; w=dvarpi(gG-1)*gG/(1+varpi(gG-1)); bad['n5']+=not(0<=w-1<=mp.mpf(2)**-g*(1+mp.mpf(10)**-20))
print(cnt,'cases; violations for every Y:',bad,'; Y<=2Ymax: N>3M',up,' N>delta at lambda>=lambda_1',n2,'; Y>2Ymax: N>3M',upv,' N>delta at lambda>=lambda_1',n2v)
