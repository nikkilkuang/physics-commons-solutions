# Statement of 6.4, item 5: for eps=-eps_1 both separatrices w, w' keep their walks during four turns. Own integrator, runs (a) and (b).
# usage: j_neg.py jac a|b bits state.json          J5 = derivative of (g1..g4,eps) at the point of Sigma stored in state.json (for a: created from sp_a.json)
#        j_neg.py point a|b bits minus_ln|eps| state.json out.json [iterations]     point of D with the gap eps=-exp(-minus_ln)
#        j_neg.py walk a|b bits w|w' out.json sections            follows w (w') from the stored position, stores the new one
import sys,json,time,os
from multiprocessing import Pool
import j_model_a as MA, j_model_b as MB
from j_b2 import *
def Mod(m,p): return (MA.ModelA() if m=='a' else MB.ModelB()).field([arb(v).mid() for v in p])
def seg(a):
    m,b,p,k=a; setprec(b); M=Mod(m,p); u=lambda v,d,n: M.follow(*separatrix(M.F,M.S[v],'u',d),1,n)
    if k=='E': r=u('S2',-1,3); assert [c[0] for c in r]==["S2I'","I'I",'IS1'],r; return tos(r[2][1],b)
    if k=='E1': return tos(u('S1',-1,1)[0][1],b)
    if k=='E2': r=u('M',1,2); assert r[1][0]=='IS2'; return tos(r[1][1],b)
    if k=='E3': r=u('S1',1,2); assert r[1][0]=="I'M'"; return tos(r[1][1],b)
    if k=='E4': return tos(u("M'",-1,1)[0][1],b)
    return tos(M.sepsec(k[1:],'s'),b)
K=['E','E2','E3','E1','E4','sIS1','sS1M','sIS2',"sI'M'","sM'S2"]
def gaps(pool,m,b,P):
    R=pool.map(seg,[(m,b,[tos(x,b) for x in p],k) for p in P for k in K],chunksize=1); out=[]
    for i in range(len(P)): d=dict(zip(K,[arb(x).mid() for x in R[i*len(K):(i+1)*len(K)]])); out.append([(d['E1']-d['sS1M']).mid(),(d['E2']-d['sIS2']).mid(),(d['E3']-d["sI'M'"]).mid(),(d['E4']-d["sM'S2"]).mid(),(d['E']-d['sIS1']).mid()])
    return out
if __name__=='__main__':
    t0=time.time(); mode,m,b=sys.argv[1],sys.argv[2],int(sys.argv[3]); setprec(b)
    if mode=='jac':
        f=sys.argv[4]; st=json.load(open(f)) if os.path.exists(f) else dict(p=json.load(open('solution/code/sp_a.json'))['p']); p=[arb(v).mid() for v in st['p']]; h=arb(10)**-int(b*0.11)
        with Pool(4) as pool: R=gaps(pool,m,b,[p]+[[(x+(h if i==k else 0)).mid() for i,x in enumerate(p)] for k in range(9)])
        st['J5']=[[tos(((R[k+1][i]-R[0][i])/h).mid(),b) for k in range(9)] for i in range(5)]; json.dump(st,open(f,'w')); print('g1..g4,eps at the point of Sigma: -ln',[round(mlog(x),1) for x in R[0]],' time',round(time.time()-t0,1))
    if mode=='point':
        eps=-(-arb(sys.argv[4])).exp().mid(); st=json.load(open(sys.argv[5])); p0=[arb(v).mid() for v in st['p']]; J5=[[arb(v).mid() for v in r] for r in st['J5']]; v=minnorm(J5,[arb(0)]*4+[arb(1)]); q=[(x+eps*a).mid() for x,a in zip(p0,v)]
        if os.path.exists(sys.argv[6]): q=[arb(x).mid() for x in json.load(open(sys.argv[6]))['q']]
        with Pool(4) as pool:
            for it in range(int(sys.argv[7]) if len(sys.argv)>7 else 4):
                r=gaps(pool,m,b,[q])[0]; print('it',it,' -ln|g1..g4|,-ln|gap-eps|:',[round(mlog(x),1) for x in r[:4]+[r[4]-eps]],' time',round(time.time()-t0,1),flush=True)
                json.dump(dict(q=[tos(x,b) for x in q],minus_ln=sys.argv[4]),open(sys.argv[6],'w'))
                dq=minnorm(J5,[-x for x in r[:4]]+[eps-r[4]]); q=[(x+a).mid() for x,a in zip(q,dq)]
        json.dump(dict(q=[tos(x,b) for x in q],minus_ln=sys.argv[4]),open(sys.argv[6],'w'))
    if mode=='walk':
        which,f,n=sys.argv[4],sys.argv[5],int(sys.argv[6]); D=json.load(open(f)); M=Mod(m,D['q']); g=f.replace('.json','_'+('w' if which=='w' else 'v')+'.json'); T=json.load(open(g)) if os.path.exists(g) else []; sg=1 if which=='w' else -1
        cyc=["IS1","S1M","MI","IS2","S2I'","I'I"] if which=='w' else ["S2I'","M'S2","I'M'","S1I'","IS1","I'I"]
        if T: x,y=M.sec[T[-1][0]][0],arb(T[-1][1]).mid()
        else: x,y=separatrix(M.F,M.S['I'],'u',-1) if which=='w' else separatrix(M.F,M.S["I'"],'s',1)
        while len(T)<n and time.time()-t0<48:
            r=M.O.go(x,y,sg,M.sec); T.append((r[0],tos(r[1].mid(),b) if r[0] not in('exit','max') else '0'))
            if r[0] in('exit','max'): break
            x,y=M.sec[r[0]][0],r[1].mid()
        json.dump(T,open(g,'w')); print(m,which,'sections',len(T),' walk is the cycle:',[a[0] for a in T]==(cyc*20)[:len(T)],[a[0] for a in T][-7:],' time',round(time.time()-t0,1))
        first=[arb(a[1]).mid() for i,a in enumerate(T) if i%6==0]; print('   -ln|difference of successive positions on',cyc[0],'|:',[round(mlog(u-v),3) for u,v in zip(first,first[1:])])
