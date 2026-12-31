import sys
from mpeps import *
if __name__=='__main__':
    l=(2.0,1.0,2.2);eta=9.0;s=0.15;X=0.05;prec=280
    S,J,x,order=stage0(l,eta,s,X,prec)
    # start from the double precision solution
    sol=Solver(S); xd=[float(t) for t in x]
    al,par,V,D,r=solve(sol,*xd,J=J,verbose=False,itmax=25); print('double residual',r,flush=True)
    J=sol.jac(al)
    with Pool(22,initializer=initw,initargs=(S,prec,order)) as pool:
        al,V,yu,ys,I,res=broyden(pool,S,[mpfr(float(t)) for t in al],x,J,verbose=True)
    print('residual %.1e'%float(res)); pickle.dump([str(t) for t in al],open('base.pkl','wb'))
