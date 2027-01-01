# raw third-order tables  T(eps1,eps2) for all orderings
import sys, pickle, time
from trilib import *
x=mp.mpf('0.14')
def weights(D,eps):
    out=[]
    for e in eps:
        r=[]
        for d in D:
            t=e*d
            r.append(mp.exp(-t**4)/d if (d!=0 and abs(t)<mp.mpf('3.1')) else mp.mpf(0))
        out.append(r)
    return out
def seq_tables(mode,ch,m_in,n,eps,odd):
    """ordering A,B,C with charges ch; odd = sites that carry O. returns {(maskL,maskR):table}"""
    setup(mode,n,ch,m_in,x); full=sum(1<<k for k in odd); lib.build(full)
    if mode==0:
        m1=m_in+ch[2]; m2=m1+ch[1]
        DM=[x*(m1**2-m_in**2)+2*i for i in range(n)]; DN=[x*(m2**2-m_in**2)+2*i for i in range(n)]
        if m1**2==m_in**2: DM[0]=mp.mpf(0)
        if m2**2==m_in**2: DN[0]=mp.mpf(0)
    else:
        DM=[mp.mpf(i) for i in range(n)]; DN=DM
    mp.mp.dps=40
    w1=weights(DN,eps); w2=weights(DM,eps) if mode==0 else w1
    res={}
    for s in range(8):
        if s&~full: continue
        t=full^s
        if s<t: continue
        res[(s,t)]=table(s,t,w1,w2)
    mp.mp.dps=60
    lib.clear(); return res
SEQ={
 't':(0,[((-4,1,-1),2,(1,2)),((-4,-1,1),2,(1,2)),((1,-4,-1),2,(0,2)),((-1,-4,1),2,(0,2)),((1,-1,-4),2,(0,1)),((-1,1,-4),2,(0,1))]),
 'p':(0,[((-4,1,1),1,(1,2)),((1,-4,1),1,(0,2)),((1,1,-4),1,(0,1))]),
 's':(1,[((4,1,1),0,(1,2)),((1,4,1),0,(0,2)),((1,1,4),0,(0,1))]),
 'B':(1,[((1,1,1),0,(0,1,2))])}
if __name__=="__main__":
    key=sys.argv[1]; n=int(sys.argv[2]); ne=int(sys.argv[3]); emax=mp.mpf(sys.argv[4])
    mode,seqs=SEQ[key]
    emin=mp.mpf(3)/((2 if mode==0 else 1)*(n-1))
    eps=[emin*(emax/emin)**(mp.mpf(i)/(ne-1)) for i in range(ne)]
    out=[]
    for ch,m_in,odd in seqs:
        t0=time.time(); r=seq_tables(mode,ch,m_in,n,eps,odd); out.append((ch,m_in,odd,r)); print(key,ch,"done",round(time.time()-t0,1),"s",flush=True)
        pickle.dump(dict(key=key,mode=mode,n=n,eps=eps,out=out),open("raw_%s_%d.pkl"%(key,n),"wb"))
