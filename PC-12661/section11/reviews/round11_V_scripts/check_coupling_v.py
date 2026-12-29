import random, mpmath as mp
random.seed(5); mp.mp.dps=60
def G(Y,M,ga):
    # c~ = y (y<=M), M(1+t-t^2/2) with t=(y-M)/M on [M,2M], 3M/2 beyond; integrate exactly piecewise
    f=lambda y: ga*ct(y,M)**(ga-1)
    if Y<=M: return Y**ga
    v=M**ga
    v+=mp.quad(f,[M,min(Y,2*M)])
    if Y>2*M: v+=ga*(mp.mpf(3)/2*M)**(ga-1)*(Y-2*M)
    return v
def ct(y,M):
    if y<=M: return y
    if y>=2*M: return M*mp.mpf(3)/2
    t=(y-M)/M; return M*(1+t-t*t/2)
vp=lambda t: mp.mpf(0) if t<=0 else (t-mp.mpf(1)/2 if t>=1 else t**3-t**4/2)
dvp=lambda t: mp.mpf(0) if t<=0 else (mp.mpf(1) if t>=1 else 3*t**2-2*t**3)
bad={}; n5=0; tol=mp.mpf(10)**-25
for i in range(3000):
    M=mp.mpf(random.uniform(2,30)); d=mp.mpf(random.uniform(0.01,0.5)); ga=mp.mpf(random.randint(4,40))
    Y=mp.mpf(10)**random.uniform(-3,6) if i%2 else mp.mpf(random.uniform(float(2*d),float(M)))
    lam=mp.mpf(random.choice([0,0,random.uniform(0,5)]))
    GY=G(Y,M,ga); cal=d**(-ga)*mp.exp(-ga*lam)*GY
    g=Y*ct(Y,M)**(ga-1)/GY; w=dvp(cal-1)*cal/(1+vp(cal-1)); N=d*(1+vp(cal-1))**(1/ga)
    c={'g in (0,1]':0<g<=1+tol,'w in [0,2]':0<=w<=2,'N>=delta':N>=d*(1-tol),'|1-wg|<=1':abs(1-w*g)<=1+tol,'w>0 => Y>delta':(w==0 or Y>d*(1-tol))}
    if lam==0 and 2*d<=Y<=M:
        n5+=1; c['N5']= g==1 or abs(g-1)<tol; c['N5b']=abs((w-1)-1/(2*cal-1))<tol and w-1<=mp.mpf(2)**(-ga)
    for k,v in c.items():
        if not v: bad.setdefault(k,[]).append((float(M),float(d),float(ga),float(Y),float(lam),float(cal),float(g),float(w)))
print("samples 3000, N5 cases",n5,"violations:",{k:(len(v),v[0]) for k,v in bad.items()} or "none")
