# coordinate search for the time split over sizes that minimises the forecast sigma(alpha) of the free-amplitude fit (first + second order with prior)
import sys,numpy as np
sys.path.insert(0,'./src'); from forecast2 import fc
D=int(sys.argv[1]); T=float(sys.argv[2]); al={4:.25,5:.215,6:.185}[D]
C={5:{(1,12):.0006,(0,12):.0006,(1,16):.003,(0,16):.002,(1,24):.018,(0,24):.012,(1,32):.12,(0,32):.07,(1,48):1.4,(0,48):.9,(1,64):13,(0,64):8,(1,96):327,(0,96):180},
   6:{(1,8):.0004,(0,8):.0003,(1,12):.004,(0,12):.003,(1,16):.05,(0,16):.03,(1,24):1.0,(0,24):.6,(1,32):12,(0,32):7,(1,48):220,(0,48):110},
   4:{(1,16):.0002,(0,16):.00015,(1,24):.0012,(0,24):.0008,(1,32):.006,(0,32):.004,(1,48):.05,(0,48):.03,(1,64):.25,(0,64):.16,(1,96):2.6,(0,96):1.7,(1,128):14,(0,128):9,(1,192):190,(0,192):120,(1,256):1100,(0,256):650}}[D]
Ls=sorted({k[1] for k in C}); f=np.array([.1/len(Ls)]*len(Ls)); f/=f.sum()
def ev(f,both=False):
    runs=[(m,L,max(f[i],1e-6)*T/2*3600/C[(m,L)]) for m in (0,1) for i,L in enumerate(Ls)]
    r=[fc(D,runs,km,16,al,1.5,True,sig2=1.0)[0] for km in (0.8,1.0)]+[fc(D,runs,km,16,al,1.5,False)[0] for km in (0.6,0.8)]
    return r if both else np.log(r).mean()
b=ev(f)
for it in range(int(sys.argv[3])):
    for i in range(len(Ls)):
        for s in (1.6,1/1.6):
            g=f.copy(); g[i]=max(g[i],.002)*s; g/=g.sum(); v=ev(g)
            if v<b: b,f=v,g
print(f'D={D} total {T} h:',' '.join(f'L{L}:{x*T:.2f}h' for L,x in zip(Ls,f)),'| sigma(alpha): 2nd order kmax .8/1.0 = %.4f/%.4f ; 1st order kmax .6/.8 = %.4f/%.4f'%tuple(ev(f,True)))
