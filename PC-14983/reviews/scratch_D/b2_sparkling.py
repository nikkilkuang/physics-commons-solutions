# model: break E keeping E1..E4 (set D), count turns of w (forward) and w' (backward) for both signs of eps
import mpmath as mp, random, sys
from b1b_model import *
mp.mp.dps=6000
def run(l,delta,eta,rng,ks=(300,600,1200,2400)):
    net=Net(l,delta,rng); setup_sigma(net,eta)
    b0=net.b['JI']
    lg=net.lam['S1']*net.lam['S2']*net.lam['M']; lgp=net.lam['S1']*net.lam['S2']*net.lam['N']
    out=[]
    for sg in (1,-1):
        for k in ks:
            net.b['JI']=b0+sg*mp.mpf(10)**(-k)   # moves W^u(S2) on JI to the left (sg=+1) or right
            # forward w
            p=follow(net,'IS1',net.b['IS1'],80); s=[q[0] for q in p]
            # number of consecutive S1M passages before first S1J
            n=0; side='gamma'
            for q in s:
                if q=='S1M': n+=1
                if q=='S1J': side='switch'; break
            # where does it finish
            pb=follow(net,'S2J',mp.mpf(0),80,fw=False); sb=[q[0] for q in pb]
            nb=0; sideb='gammap'
            for q in sb:
                if q=='NS2': nb+=1
                if q=='IS2': sideb='switch'; break
            out.append((sg,k,side,n,sideb,nb))
    net.b['JI']=b0
    return lg,lgp,out
rng=random.Random(5)
for l in ([3,1,4],[4,1,3],[1.5,1,1.7],[3,1,3]):
    lg,lgp,out=run(l,0.0005,(40 if l[0]>1.6 else 80),rng)
    print(l,"lambda(gamma)=%.4f lambda(gamma')=%.4f phi=%.4f"%(lg,lgp,mp.log(lg)/abs(mp.log(lgp))))
    for o in out: print("   side of W^u(S2) on I'->I:",("left(f23)" if o[0]>0 else "right(f12)"),"k=%d"%o[1]," w:",o[2],o[3],"  w':",o[4],o[5])
