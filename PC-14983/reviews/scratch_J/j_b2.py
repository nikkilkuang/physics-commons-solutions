# Independent values eps_n, eps'_n for the local model (run b), from the own point of Sigma (b_state.json or p of sp_b.json); alpha moves along the curve p0+eps*v+..., v = minimal norm direction with
# dg1=..=dg4=0, d(eps)=1 (another curve in D than in run_sparkling.py).
# usage: j_b2.py jac bits statefile | j_b2.py run bits which n start statefile
import sys,json,time
from multiprocessing import Pool
from j_b1 import *
def allgaps(M):
    u=lambda v,d,n: M.follow(*separatrix(M.F,M.S[v],'u',d),1,n); E=u('S2',-1,3); E1=u('S1',-1,1); E2=u('M',1,2); E3=u('S1',1,2); E4=u("M'",-1,1)
    assert [a[0] for a in E]==["S2I'","I'I",'IS1'] and [a[0] for a in E2]==['MI','IS2'] and [a[0] for a in E3]==["S1I'","I'M'"],([a[0] for a in E],[a[0] for a in E2],[a[0] for a in E3])
    s=lambda e:M.sepsec(e,'s'); sS1=s('IS1'); return [(E1[0][1]-s('S1M')).mid(),(E2[1][1]-s('IS2')).mid(),(E3[1][1]-s("I'M'")).mid(),(E4[0][1]-s("M'S2")).mid(),(E[2][1]-sS1).mid()],E,sS1
def gjob(a): b,p=a; setprec(b); return [tos(x,b) for x in allgaps(ModelB().field([arb(v) for v in p]))[0]]
def minnorm(J,r):   # x = J^T (J J^T)^-1 r
    J=flint.arb_mat(J); A=J*J.transpose(); y=A.solve(flint.arb_mat([[x] for x in r])); return [v.mid() for v in (J.transpose()*y).entries()]
if __name__=='__main__':
    t0=time.time(); mode=sys.argv[1]; b=int(sys.argv[2]); setprec(b)
    if mode=='jac':
        st=json.load(open(sys.argv[3])); p=[arb(v).mid() for v in st['p']]; h=arb(10)**-int(b*0.11); P=[[tos(x,b) for x in p]]+[[tos(x+(h if i==k else 0),b) for i,x in enumerate(p)] for k in range(9)]
        with Pool(4) as pool: R=[[arb(x) for x in r] for r in pool.map(gjob,[(b,q) for q in P],chunksize=1)]
        st['J5']=[[tos(((R[k+1][i]-R[0][i])/h).mid(),b) for k in range(9)] for i in range(5)]; json.dump(st,open(sys.argv[3],'w')); print('g1..g4,eps at the stored point: -ln',[round(mlog(x),1) for x in R[0]],' time',round(time.time()-t0,1)); sys.exit()
    which,n,start,f=sys.argv[3],int(sys.argv[4]),sys.argv[5],sys.argv[6]; st=json.load(open(f)); p0=[arb(v).mid() for v in st['p']]; J5=[[arb(v).mid() for v in r] for r in st['J5']]
    M=ModelB().field(p0); lam={v:(-M.S[v]['mm']/M.S[v]['mp']) for v in M.S}; Lg=(lam['S1']*lam['S2']*lam['M']).log(); Lg1=-(lam['S1']*lam['S2']*lam["M'"]).log(); print('ln lambda',round(float(Lg),8),round(float(Lg1),8),' phi',round(float(Lg/Lg1),6),{v:round(float(x),6) for v,x in lam.items()},flush=True)
    r0,E,sS1=allgaps(M); v=minnorm(J5,[arb(0)]*4+[arb(1)]); eps=(-arb(start)).exp().mid()
    for it in range(8):
        q=[(x+eps*a).mid() for x,a in zip(p0,v)]; M=ModelB().field(q); r,E,sS1=allgaps(M)
        for k in range(3):
            if max(float(abs(x)) for x in r[:4]+[r[4]-eps])<float(eps)*1e-14: break
            dq=minnorm(J5,[-x for x in r[:4]]+[eps-r[4]]); q=[(x+a).mid() for x,a in zip(q,dq)]; M=ModelB().field(q); r,E,sS1=allgaps(M)
        yE=dict(E)
        if which=='w':
            W=M.follow(*separatrix(M.F,M.S['I'],'u',-1),1,6*n+1); assert len(W)==6*n+1 and W[-1][0]=='IS1',[a[0] for a in W]; new=abs(W[-1][1]-yE['IS1']).mid()
        else:
            V=M.follow(*separatrix(M.F,M.S["I'"],'s',1),-1,6*n+1); assert len(V)==6*n+1 and V[-1][0]=="S2I'",[a[0] for a in V]
            bk=M.follow(M.sec['IS1'][0],sS1.mid(),-1,2); assert [a[0] for a in bk]==["I'I","S2I'"]; yb=bk[-1][1]; new=(eps*abs(V[-1][1]-yb)/abs(yE["S2I'"]-yb)).mid()
        rel=float(abs(new/eps-1)); print('it',it,' -ln eps',round(mlog(eps),8),' -> ',round(mlog(new),8),' worst other gap/eps %.1e'%max(float(abs(x/eps)) for x in r[:4]),' time',round(time.time()-t0,1),flush=True); eps=new
        if rel<1e-8: break
    print('RESULT',which,n,'-ln eps = %.8f'%mlog(eps))
