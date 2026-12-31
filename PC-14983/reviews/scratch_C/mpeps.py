# sparkling connections in an explicit polynomial field, high precision: refine predicted values L=ln(1/eps_n) by a secant iteration.
import sys, pickle, time, json
from mpsolve import *
import mpfield
CB=[('I','S1'),("I'",'I'),('S2',"I'"),('I','S2'),('M','I'),('S1','M')]
CF=[('S2',"I'"),("I'",'I'),('I','S1'),('S1',"I'"),("I'","M'"),("M'",'S2')]
def stage0(l,eta,s,X,prec):
    order=max(30,prec//4); setprec(prec,order)
    S=Skel([-1,0,1],list(l),s,s);sol=Solver(S);J=sol.jac(np.zeros(15))
    kap=mpfr('0.5');et=mpfr(eta)
    x=[mpfr(X)*gmpy2.exp(-et/mpfr(l[0])),mpfr(X)*gmpy2.exp(-et/mpfr(l[1])),mpfr(X)*gmpy2.exp(-kap*et/mpfr(l[1])),mpfr(X)*gmpy2.exp(-kap*et/mpfr(l[0]))]
    return S,J,x,order
def newton_e(pool,S,al,x,J,e,tol):
    Q=np.linalg.pinv(J);Qm=[[mpfr(float(Q[i,j])) for j in range(9)] for i in range(15)]
    for it in range(12):
        r,V,yu,ys,I=residual(pool,S,al,x,e); n=max(abs(t) for t in r)
        if n<tol: break
        al=[al[i]-sum(Qm[i][j]*r[j] for j in range(9)) for i in range(15)]
    return al,V,yu,ys,n
def value(pool,S,al0,x,J,L,kind,n):
    e=gmpy2.exp(-mpfr(L)); al,V,yu,ys,res=newton_e(pool,S,al0,x,J,e,e*mpfr('1e-9'))
    if kind=='B':
        o=t_routeS((S,al,'S1','s',('I','S1'),V['S1'],6*n+1)); cyc=CB; ref=yu[('I','S1')]     # W^u(I) on I->S1
    else:
        o=t_routeS((S,al,'S2','u',('S2',"I'"),V['S2'],6*n+1)); cyc=CF; ref=ys[('S2',"I'")]   # W^s(I') on S2->I'
    k=0
    while k<len(o) and ARROWS[o[k][0]]==cyc[k%6]: k+=1
    return (float((o[6*n][1]-ref)) if k==6*n+1 else None),k,float(res/e)
def t_routeS(a):
    S,al,name,kind,arrow,z,m=a; f=mkF(S,al); k=AI[arrow]; pt=(mpfr(float(S.secx[k])),mpfr(float(S.secy[k])))
    st=manifold(f,z,kind,pt); return flow(f,st,1 if kind=='u' else -1,[sec(S,q) for q in ARROWS],m)
def outer(a):
    """one root: secant / bisection on L"""
    l,eta,s,X,prec,kind,n,L0,al0s,iters=a
    S,J,x,order=stage0(l,eta,s,X,prec); al0=[mpfr(t) for t in al0s]
    t0=time.time(); hist=[]
    from multiprocessing.pool import ThreadPool
    import multiprocessing as mpc
    ctx=mpc.get_context('fork')
    with ctx.Pool(18,initializer=initw,initargs=(S,prec,order)) as pool:
        Ls=[L0-0.3,L0+0.3]; 
        v=[value(pool,S,al0,x,J,q,kind,n) for q in Ls]; hist=list(zip(Ls,v))
        for _ in range(iters):
            good=[(q,w[0]) for q,w in hist if w[0] is not None]
            if len(good)<2: 
                hist.append((hist[-1][0]+0.5,value(pool,S,al0,x,J,hist[-1][0]+0.5,kind,n))); continue
            good.sort(key=lambda t:abs(t[1])); (a1,f1),(a2,f2)=good[0],good[1]
            if f1==f2: break
            q=a1-f1*(a2-a1)/(f2-f1); q=min(max(q,a1-3),a1+3)
            hist.append((q,value(pool,S,al0,x,J,q,kind,n)))
            if abs(q-a1)<1e-6 or time.time()-t0>45: break
    return kind,n,hist
if __name__=='__main__':
    # usage: stage a : python mpeps.py base ; stage b: python mpeps.py root kind n L0
    l=(2.0,1.0,2.2);eta=9.0;s=0.15;X=0.05;prec=280
    if sys.argv[1]=='base':
        S,J,x,order=stage0(l,eta,s,X,prec)
        with Pool(18,initializer=initw,initargs=(S,prec,order)) as pool:
            al,V,yu,ys,I,res=broyden(pool,S,[mpfr(0)]*15,x,J,verbose=False)
        print('residual %.1e'%float(res)); pickle.dump([str(t) for t in al],open('base.pkl','wb'))
    else:
        al0=pickle.load(open('base.pkl','rb')); jobs=[]
        a=sys.argv[2:]
        jobs=[(l,eta,s,X,prec,a[i],int(a[i+1]),float(a[i+2]),al0,6) for i in range(0,len(a),3)]
        from concurrent.futures import ThreadPoolExecutor
        import subprocess
        if len(jobs)==1:
            k,n,h=outer(jobs[0]); print(k,n,' '.join('(%.6f: %s k=%d r=%.0e)'%(q,'None' if w[0] is None else '%.3e'%w[0],w[1],w[2]) for q,w in h))
        else:
            ps=[subprocess.Popen([sys.executable,'mpeps.py','root',a[i],a[i+1],a[i+2]],stdout=subprocess.PIPE,text=True) for i in range(0,len(a),3)]
            for p in ps: print(p.communicate()[0].strip())
