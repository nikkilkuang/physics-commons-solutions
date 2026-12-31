# Independent computation of eps_n, eps'_n for run (a): alpha moves along ANOTHER curve in D than in run_sparkling.py: only the five coefficients of 1,x,x^2,y,xy are changed,
# such that E1..E4 stay connections and the gap of E on I->S1 is eps.      usage: j_a3.py bits which n [start value of -ln eps]
import time,sys
from j_model_a import *
D=json.load(open('solution/code/sp_a.json')); B=int(sys.argv[1]); which=sys.argv[2]; n=int(sys.argv[3]); setprec(B); t0=time.time()
p0=[arb(v) for v in D['p']]; IDX=[0,1,2,5,6]
def dirn(M,a,b): return 1 if float(M.xv[b])>float(M.xv[a]) else -1
def gaps(p,full=False):
    M=ModelA().field(p); u=lambda v,d,n: M.follow(*separatrix(M.F,M.S[v],'u',d),1,n)
    E=u('S2',-1,3); E1=u('S1',-1,1); E2=u('M',1,2); E3=u('S1',1,2); E4=u("M'",-1,1)
    assert [a[0] for a in E]==["S2I'","I'I",'IS1'] and [a[0] for a in E2]==['MI','IS2'] and [a[0] for a in E3]==["S1I'","I'M'"]
    s=lambda e: M.sepsec(e,'s'); sS1=s('IS1')
    r=[E1[0][1]-s('S1M'),E2[1][1]-s('IS2'),E3[1][1]-s("I'M'"),E4[0][1]-s("M'S2"),E[2][1]-sS1]
    return (r,M,E,sS1) if full else r
def solve(A,b):
    A=flint.arb_mat(A); return [v.mid() for v in A.solve(flint.arb_mat([[x] for x in b])).entries()]
r0=gaps(p0); h=arb(10)**-25; J=[[None]*5 for _ in range(5)]
print('gaps g1..g4 and eps at alpha_0: -ln',[round(mlog(v),1) for v in r0],round(time.time()-t0,1),flush=True)
for k,i in enumerate(IDX):
    q=list(p0); q[i]=q[i]+h; r=gaps(q)
    for m in range(5): J[m][k]=((r[m]-r0[m])/h).mid()
v=solve(J,[arb(0)]*4+[arb(1)]); print('Jacobian done',round(time.time()-t0,1),flush=True)
def at(eps):
    q=list(p0)
    for i,a in zip(IDX,v): q[i]=(q[i]+eps*a).mid()
    r,M,E,sS1=gaps(q,True)
    if max(float(abs(x)) for x in r[:4]+[r[4]-eps])>float(eps)*1e-15:
        dq=solve(J,[-r[0],-r[1],-r[2],-r[3],eps-r[4]])
        for i,a in zip(IDX,dq): q[i]=(q[i]+a).mid()
        r,M,E,sS1=gaps(q,True)
    return q,r,M,E,sS1
eps=(-arb(sys.argv[4] if len(sys.argv)>4 else '27')).exp().mid()
for it in range(12):
    q,r,M,E,sS1=at(eps); yE=dict(E)
    if which=='w':
        W=M.follow(*separatrix(M.F,M.S['I'],'u',-1),1,6*n+1); assert len(W)==6*n+1 and W[-1][0]=='IS1',[a[0] for a in W]; new=abs(W[-1][1]-yE['IS1']).mid()
    else:
        V=M.follow(*separatrix(M.F,M.S["I'"],'s',1),-1,6*n+1); assert len(V)==6*n+1 and V[-1][0]=="S2I'",[a[0] for a in V]
        x,y=M.sec['IS1'][0],sS1.mid(); b=M.follow(x,y,-1,2); assert [a[0] for a in b]==["I'I","S2I'"]; yb=b[-1][1]; new=(eps*abs(V[-1][1]-yb)/abs(yE["S2I'"]-yb)).mid()
    rel=float(abs(new/eps-1)); print('it',it,' -ln eps',round(mlog(eps),8),' -> ',round(mlog(new),8),' worst other gap/eps %.1e'%max(float(abs(x/eps)) for x in r[:4]),' time',round(time.time()-t0,1),flush=True); eps=new
    if rel<1e-9: break
st=D['minus_ln_eps'] if which=='w' else D['minus_ln_eps1']
print('RESULT',which,n,'-ln eps =',mlog(eps),' stored',st[n-1],' difference',mlog(eps)-st[n-1])
