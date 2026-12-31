import sys,time
from local import *
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import r10_double_eye as eye
def make(d,eps,l=(3,1,4)):
    # double eye for this d (double precision)
    e=np.zeros(3)
    for it in range(12):
        D0,rp,rq=eye.Delta(d,eye.s_of_e(e))
        if np.abs(D0).max()<1e-12: break
        J=np.array([(eye.Delta(d,eye.s_of_e(e+1e-5*np.eye(3)[k]))[0]-D0)/1e-5 for k in range(3)]).T
        e=e-np.linalg.solve(J,D0)
    P,Q=eye.build(d,eye.s_of_e(e)); P={k:mpf(float(v)) for k,v in P.items() if v!=0};Q={k:mpf(float(v)) for k,v in Q.items() if v!=0}
    c=eye.c; a1=eps*(c[1]-c[0]);a3=eps*(c[2]-c[1]);A1=-a1;A3=-a3
    g0=[[0.,-c[i],c[i]] for i in range(3)]
    g=[[a1,-c[0]+(A1-a1),c[0]],[0.,-c[1],c[1]],[a3,-c[2]+(A3-a3),c[2]]]
    P0,Q0=par(l,g0);P1,Q1=par(l,g)
    P=pa(P,P1,ps(P0,-1));Q=pa(Q,Q1,ps(Q0,-1))
    lp=rp/rp[1];lq=rq/rq[1]
    return Setup(P,Q,g,eps),lp,lq
if __name__=='__main__':
    d=float(sys.argv[1]);eps=float(sys.argv[2]); t0=time.time()
    S,lp,lq=make(d,eps); print('residues',lp,lq,time.time()-t0)
    print('vertices',{n:(mp.nstr(z[0],4),mp.nstr(z[1],4)) for n,z in S.Z0.items()}); print('tol',S.tol)
    mu=[mpf(0)]*9; F=Field(S,mu); g=gaps(F); print('initial gaps',[None if v is None else mp.nstr(v,3) for v in g],time.time()-t0)
    for it in range(8):
        J=jac(S,mu,mpf(10)**(-8)) if it<3 else J
        dm=np.linalg.inv(J); mu=[mu[i]-mp.fsum(mpf(float(dm[i][j]))*g[j] for j in range(9)) for i in range(9)]
        F=Field(S,mu);g=gaps(F); m=max(abs(v) for v in g); print(' it',it,'max gap',mp.nstr(m,3),'%.1fs'%(time.time()-t0))
        if m<mpf(10)**(-26) or time.time()-t0>45: break
    print('sv of J',np.linalg.svd(J)[1])
    ex={n:float(mp.log(F.expo(n))) for n in S.Z0}
    print('exponents',{n:round(float(F.expo(n)),4) for n in S.Z0})
    print('predicted (3.2)',dict(M=lp[0]/lp[1],S1=lp[2]/lp[0],I=lp[1]/lp[2],J=lq[0]/lq[1],S2=lq[2]/lq[0],N=lq[1]/lq[2]))
    print("ratio at T'",(ex['S1']+ex['S2']+ex['M'])/abs(ex['S1']+ex['S2']+ex['N']))
    import pickle; pickle.dump((d,eps,[str(m) for m in mu],J),open('Tprime_%g_%g.pkl'%(d,eps),'wb'))
