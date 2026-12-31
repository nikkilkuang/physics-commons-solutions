# one iteration eps -> x_n(eps) for the local model, with a pool of 4 processes (gaps in parallel).   usage: j_b3.py bits which n minus_ln_eps statefile [iterations]
import sys,json,time
from multiprocessing import Pool
from j_b2 import *
def seg(a):
    b,p,k=a; setprec(b); M=ModelB().field([arb(v) for v in p]); u=lambda v,d,n: M.follow(*separatrix(M.F,M.S[v],'u',d),1,n)
    if k=='E': r=u('S2',-1,3); assert [c[0] for c in r]==["S2I'","I'I",'IS1']; return [tos(c[1],b) for c in r]
    if k=='E1': return [tos(u('S1',-1,1)[0][1],b)]
    if k=='E2': r=u('M',1,2); assert r[1][0]=='IS2'; return [tos(r[1][1],b)]
    if k=='E3': r=u('S1',1,2); assert r[1][0]=="I'M'"; return [tos(r[1][1],b)]
    if k=='E4': return [tos(u("M'",-1,1)[0][1],b)]
    if k=='back': y=M.sepsec('IS1','s'); r=M.follow(M.sec['IS1'][0],y,-1,2); assert [c[0] for c in r]==["I'I","S2I'"]; return [tos(y,b),tos(r[1][1],b)]
    if k[0]=='s': return [tos(M.sepsec(k[1:],'s'),b)]
    which,n=k.split(':'); n=int(n)
    r=M.follow(*(separatrix(M.F,M.S['I'],'u',-1) if which=='w' else separatrix(M.F,M.S["I'"],'s',1)),1 if which=='w' else -1,6*n+1); cyc=["IS1","S1M","MI","IS2","S2I'","I'I"] if which=='w' else ["S2I'","M'S2","I'M'","S1I'","IS1","I'I"]
    assert [c[0] for c in r]==(cyc*(n+1))[:6*n+1],[c[0] for c in r]; return [tos(r[-1][1],b)]
def gapsp(pool,b,q,extra=None):
    K=['E','back','E2','E3','E1','E4','sS1M','sIS2',"sI'M'","sM'S2"]; K=([extra] if extra else [])+K; qs=[tos(x,b) for x in q]; R=dict(zip(K,[[arb(x).mid() for x in r] for r in pool.map(seg,[(b,qs,k) for k in K],chunksize=1)]))
    return [(R['E1'][0]-R['sS1M'][0]).mid(),(R['E2'][0]-R['sIS2'][0]).mid(),(R['E3'][0]-R["sI'M'"][0]).mid(),(R['E4'][0]-R["sM'S2"][0]).mid(),(R['E'][2]-R['back'][0]).mid()],R
if __name__=='__main__':
    t0=time.time(); b=int(sys.argv[1]); which=sys.argv[2]; n=int(sys.argv[3]); setprec(b); eps=(-arb(sys.argv[4])).exp().mid(); st=json.load(open(sys.argv[5])); itn=int(sys.argv[6]) if len(sys.argv)>6 else 1; p0=[arb(v).mid() for v in st['p']]; J5=[[arb(v).mid() for v in r] for r in st['J5']]
    v=minnorm(J5,[arb(0)]*4+[arb(1)])
    with Pool(4) as pool:
        for it in range(itn):
            q=[(x+eps*a).mid() for x,a in zip(p0,v)]; r,_=gapsp(pool,b,q); dq=minnorm(J5,[-x for x in r[:4]]+[eps-r[4]]); q=[(x+a).mid() for x,a in zip(q,dq)]
            r,R=gapsp(pool,b,q,which+':%d'%n); x=R[which+':%d'%n][0]
            new=abs(x-R['E'][2]).mid() if which=='w' else (eps*abs(x-R['back'][1])/abs(R['E'][0]-R['back'][1])).mid()
            print(which,n,' -ln eps',round(mlog(eps),8),' -> %.8f'%mlog(new),' largest of |g1..g4|,|gap-eps| relative to eps %.1e'%max(float(abs(x/eps)) for x in r[:4]+[r[4]-eps]),' time',round(time.time()-t0,1),flush=True); eps=new
