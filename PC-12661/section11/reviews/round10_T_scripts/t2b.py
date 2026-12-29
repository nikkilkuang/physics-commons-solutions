import numpy as np, math, random
def lct(y,M): return np.log(np.where(y<=M,y,np.where(y<=2*M,y-(y-M)**2/(2*M),1.5*M)))
xg,wg=np.polynomial.legendre.leggauss(400)
def logG(logY,M,g):
    Y=math.exp(logY) if logY<600 else None
    if logY<=math.log(M): return g*logY
    parts=[g*math.log(M)]
    top=2*M if logY>math.log(2*M) else Y
    ys=0.5*(top-M)*xg+0.5*(top+M); L=np.log(g)+(g-1)*lct(ys,M)+np.log(0.5*(top-M)*wg); m=L.max(); parts.append(m+math.log(np.exp(L-m).sum()))
    if logY>math.log(2*M): parts.append(math.log(g)+(g-1)*math.log(1.5*M)+logY+math.log1p(-2*M*math.exp(-logY)))
    m=max(parts); return m+math.log(sum(math.exp(p-m) for p in parts))
def logN(logY,M,de,g,lam):
    lG=logG(logY,M,g)-g*math.log(de)-g*lam
    if lG>40: return math.log(de)+lG/g
    if lG<=0: return math.log(de)
    G=math.exp(lG); t=G-1; v=t-0.5 if t>=1 else t*t/2
    return math.log(de)+math.log1p(v)/g
def gamma0(M,lYm):
    g=10.0
    while (math.log(4*g)+lYm-math.log(M))/g>math.log(1.25): g*=1.02
    return g
random.seed(3); w1=w2=0; n4=0
for k in range(4000):
    n=random.choice([3,4,5,8,12]); de=1/n; M=math.exp(n); lR=random.uniform(1,60); ja=10**random.uniform(0.3,4)
    lYm=math.log(8)+lR+2*ja; g=gamma0(M,lYm)*random.choice([1,1,3]); lam1=math.log(2*M/de)+1
    lY=math.log(2)+lYm+random.choice([0,0,-1,-3,-10,-50]) ; 
    w1=max(w1,math.exp(logN(lY,M,de,g,0)-math.log(M))); w2=max(w2,math.exp(logN(lY,M,de,g,lam1)-math.log(de)))
print('4000 cases, 0<Y<=2Ymax, gamma>=gamma_0(M,Ymax): max N/M=%.4f (<=3)   max N/delta where lambda=lambda_1: %.6f (=1)'%(w1,w2))
M=math.exp(5);de=.2;lam1=math.log(2*M/de)+1
for R,ja in [(1e3,5),(1e6,40),(1e9,200)]:
    lY=math.log(8*R)+2*ja; print('order violated (gamma=20 fixed before R=%g, ja=%g): N/M=%.3g, N/delta at lambda_1=%.3g'%(R,ja,math.exp(logN(lY,M,de,20.,0))/M,math.exp(logN(lY,M,de,20.,lam1))/de))
