import random, mpmath as mp
random.seed(7); mp.mp.dps=40
def ct(y,M):
    if y<=M: return y
    if y>=2*M: return M*mp.mpf(3)/2
    t=(y-M)/M; return M*(1+t-t*t/2)
f=lambda M,ga:(lambda y: ga*ct(y,M)**(ga-1))
worst1=worst2=mp.mpf(0)
for i in range(60):
    M=mp.mpf(random.uniform(2,30)); ga=mp.mpf(random.randint(4,40))
    Y=mp.mpf(10)**random.uniform(-3,6)
    old=mp.quad(f(M,ga),[0,min(Y,M),min(max(Y,M),2*M),max(Y,2*M)] if Y>M else [0,Y])
    if Y<=M: ex=Y**ga
    else:
        ex=M**ga+mp.quad(f(M,ga),[M,min(Y,2*M)])+(ga*(mp.mpf(3)/2*M)**(ga-1)*(Y-2*M) if Y>2*M else 0)
    e=abs(old/ex-1)
    if M<Y<2*M: worst2=max(worst2,e)
    else: worst1=max(worst1,e)
print("rel. error of the first script: Y outside (M,2M):",mp.nstr(worst1,3)," Y in (M,2M):",mp.nstr(worst2,3))
