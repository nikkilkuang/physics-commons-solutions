import time, sys, pickle, os
os.environ['NUMBA_NUM_THREADS']='1'; os.environ['OPENBLAS_NUM_THREADS']='1'
from multiprocessing import Pool
from mpfield import *
import mpfield
from skel import *; from solve import *
M=lambda v:[mpfr(float(t)) for t in v]
def mkF(S,al):
    par=S.par0
    return F(M(par[0:3]),M(par[3:6]),M(par[6:9]),M(par[9:12]),al[:6],al[6:])
CTX={}
def initw(S,prec,order): CTX['S']=S; setprec(prec,order)
def sec(S,a):
    k=AI[a]; return (mpfr(float(S.secx[k])),mpfr(float(S.secy[k]-S.win[k])),mpfr(float(S.secy[k]+S.win[k])))
def t_sep(a):
    al,name,kind,arrow,z=a; S=CTX['S']; f=mkF(S,al)
    k=AI[arrow]; pt=(mpfr(float(S.secx[k])),mpfr(float(S.secy[k])))
    st=manifold(f,z,kind,pt); e=flow(f,st,1 if kind=='u' else -1,[sec(S,arrow)],1)
    return e[0][1] if e else None
def t_img(a):
    al,arrow,y,b,sgn=a; S=CTX['S']; f=mkF(S,al)
    e=flow(f,(mpfr(float(S.secx[AI[arrow]])),y),sgn,[sec(S,b)],1); return e[0][1] if e else None
def t_route(a):
    al,name,kind,arrow,z,m=a; S=CTX['S']; f=mkF(S,al)
    k=AI[arrow]; pt=(mpfr(float(S.secx[k])),mpfr(float(S.secy[k])))
    st=manifold(f,z,kind,pt); return flow(f,st,1 if kind=='u' else -1,[sec(S,q) for q in ARROWS],m)
def run(t): return t[0](t[1])
def residual(pool,S,al,x,e=0):
    x1,x2,y1,z1=x; f=mkF(S,al)
    V={n:newton_vertex(f,(mpfr(float(S.v0[n][0])),mpfr(float(S.v0[n][1])))) for n in NAMES}
    T=[(t_sep,(al,u,'u',(u,w),V[u])) for (u,w) in ARROWS]+[(t_sep,(al,w,'s',(u,w),V[w])) for (u,w) in ARROWS]
    R=pool.map(run,T,chunksize=1); yu=dict(zip(ARROWS,R[:9]));ys=dict(zip(ARROWS,R[9:]))
    a=('S2',"I'");b=("I'",'I');c=('I','S1');d=('M','I');e_=('I','S2');g=('S1',"I'");h=("I'","M'")
    I=pool.map(run,[(t_img,(al,a,ys[a]-x1,b,1)),(t_img,(al,b,ys[b]+x2,c,1)),(t_img,(al,d,ys[d]-y1,e_,1)),(t_img,(al,g,ys[g]+z1,h,1))],chunksize=1)
    tg={a:-x1,b:x2+(yu[b]-I[0]),c:-(I[1]-yu[c])+e,('S1','M'):mpfr(0),d:-y1,e_:yu[e_]-I[2],g:z1,h:-(I[3]-yu[h]),("M'",'S2'):mpfr(0)}
    r=[yu[q]-ys[q]-tg[q] for q in ARROWS]
    return r,V,yu,ys,I
def broyden(pool,S,al,x,J,e=0,itmax=40,tol=None,verbose=True):
    """J: 9x15 double matrix ; good Broyden in high precision on the row space of J"""
    Q=np.linalg.pinv(J)                # 15x9 : alpha = al + Q u , u in R^9 ; d(gaps)/du ~ 1
    H=[[mpfr(1 if i==j else 0) for j in range(9)] for i in range(9)]   # approx inverse of dr/du
    Qm=[[mpfr(float(Q[i,j])) for j in range(9)] for i in range(15)]
    tol=tol or mpfr(2)**(-mpfield.PREC+30)
    r,V,yu,ys,I=residual(pool,S,al,x,e)
    for it in range(itmax):
        n=max(abs(t) for t in r)
        if verbose: print('  it',it,'res %.2e'%float(n),flush=True)
        if n<tol: break
        du=[-sum(H[i][j]*r[j] for j in range(9)) for i in range(9)]
        al2=[al[i]+sum(Qm[i][j]*du[j] for j in range(9)) for i in range(15)]
        r2,V,yu,ys,I=residual(pool,S,al2,x,e)
        dr=[r2[i]-r[i] for i in range(9)]
        Hdr=[sum(H[i][j]*dr[j] for j in range(9)) for i in range(9)]
        den=sum(du[i]*Hdr[i] for i in range(9))
        duH=[sum(du[i]*H[i][j] for i in range(9)) for j in range(9)]
        for i in range(9):
            w=(du[i]-Hdr[i])/den
            for j in range(9): H[i][j]+=w*duH[j]
        al,r=al2,r2
    return al,V,yu,ys,I,max(abs(t) for t in r)
def level(S,l,ln,d,X): return float(-l[ln]*gmpy2.log(abs(d)/X))
if __name__=='__main__':
    l=tuple(float(t) for t in sys.argv[1:4]);eta=float(sys.argv[4]);s=float(sys.argv[5]);X=float(sys.argv[6]);prec=int(sys.argv[7]);maxev=int(sys.argv[8])
    order=max(30,prec//4); setprec(prec,order)
    S=Skel([-1,0,1],list(l),s,s);sol=Solver(S);J=sol.jac(np.zeros(15))
    kap=mpfr('0.5');et=mpfr(eta);x=[mpfr(X)*gmpy2.exp(-et/mpfr(l[0])),mpfr(X)*gmpy2.exp(-et/mpfr(l[1])),mpfr(X)*gmpy2.exp(-kap*et/mpfr(l[1])),mpfr(X)*gmpy2.exp(-kap*et/mpfr(l[0]))]
    t0=time.time()
    with Pool(22,initializer=initw,initargs=(S,prec,order)) as pool:
        al,V,yu,ys,I,res=broyden(pool,S,[mpfr(0)]*15,x,J)
        print('solved: residual %.1e'%float(res),' time',round(time.time()-t0,1))
        print('  D(I\',x1),D(I,x2),D(I,y1),D(I\',z1):',[('%.2e'%float(abs(v))) for v in (yu[("I'",'I')]-I[0],I[1]-yu[('I','S1')],yu[('I','S2')]-I[2],I[3]-yu[("I'","M'")])],' x1..z1',['%.2e'%float(v) for v in x])
        T=[(al,'I','u',('I','S1'),V['I'],maxev),(al,'I','u',('I','S2'),V['I'],9),(al,"I'",'s',('S2',"I'"),V["I'"],maxev),(al,"I'",'s',('S1',"I'"),V["I'"],9)]
        R=pool.map(t_route,T,chunksize=1)
        yE=pool.map(t_img,[(al,('S2',"I'"),yu[('S2',"I'")],("I'",'I'),1)])[0]
        from honest_run2 import pred
        for nm,o in zip(['w','w2',"w'","w2'"],R):
            print('  ',nm,':',' '.join(ARROWS[i][0]+ARROWS[i][1] for i,y in o))
        lw=[level(S,l,1,y-yE,X) for i,y in R[0] if ARROWS[i]==("I'",'I')]; lwp=[level(S,l,1,y-yE,X) for i,y in R[2] if ARROWS[i]==("I'",'I')]
        print('   levels of w :',np.round(lw,1),' recursion',np.round(pred(l,eta,0.5,len(lw)),1)); print("   levels of w':",np.round(lwp,1),' recursion',np.round(pred((l[2],l[1],l[0]),eta,0.5,len(lwp)),1))
        pickle.dump((l,eta,s,X,prec,[str(t) for t in al]),open('mp_%g_%g_%g.pkl'%(l[0],eta,s),'wb'))
    print('total time',round(time.time()-t0,1))
