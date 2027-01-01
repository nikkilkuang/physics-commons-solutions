# effective 2alpha from block-height moments at fixed number of blocks q: W2_q, |W3_q|^(2/3), (W4_q)^(1/2)
import sys,numpy as np
sys.path.insert(0,'./src'); from ana import load,mean_err
D=int(sys.argv[1]); ms=sys.argv[2].split(','); Ls=[int(x) for x in sys.argv[3:]]
for m in ms:
    R={}
    for L in Ls:
        l,c,B,W,info=load(f'./data/d{D}/d{D}m{m}_L{L}_*.bin')
        if len(B): mu,e=mean_err(B,W); R[L]={k:(abs(mu[i]),e[i]) for i,k in enumerate(c)}
    for a in R:
        for b in R:
            if b!=2*a: continue
            s=[]
            for q in (2,3,4,6,8):
                for p,ex in ((2,1.0),(3,2/3),(4,0.5)):
                    k=f'b{q}_{p}'
                    if k in R[a] and k in R[b]: s.append('q%d_%d:%.3f(%.3f)'%(q,p,ex*np.log(R[b][k][0]/R[a][k][0])/np.log(2),ex*np.hypot(R[a][k][1]/R[a][k][0],R[b][k][1]/R[b][k][0])/np.log(2)))
            print(f'm={m} {a}->{b} '+' '.join(s))
