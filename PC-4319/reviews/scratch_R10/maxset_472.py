"""R10: the regular 472-gon, where maxset_check.py printed 4 global minimisers of W (nearly degenerate Hessian at the centre).
Newton iteration in 50-digit arithmetic from the four kinds of starting points near the centre, in and off the axis."""
from mpmath import mp, mpf, matrix, cos, sin, pi, sqrt, lu_solve, eigsy, norm
mp.dps=50
def run(n,starts):
    P=[(cos(2*pi*k/n),sin(2*pi*k/n)) for k in range(n)]
    sig=sum(1/(2*sqrt((1-p[0])**2+p[1]**2)) for p in P[1:])
    print(f'n={n} sigma={mp.nstr(sig,12)}  n/sigma={mp.nstr(n/sig,12)}  axis formula |z|={mp.nstr(sqrt(max(mpf(0),(n/sig)**(mpf(2)/3)-1)),12)}')
    def gh(y):
        g=matrix([y[0],y[1],y[2]]); H=mp.eye(3)
        for p in P:
            d=(y[0]-p[0],y[1]-p[1],y[2]); r2=d[0]**2+d[1]**2+d[2]**2; r3=r2*sqrt(r2)
            for i in range(3):
                g[i]-=d[i]/r3/sig
                for j in range(3): H[i,j]+=(3*d[i]*d[j]/r2-(1 if i==j else 0))/r3/sig
        return g,H
    for s in starts:
        y=matrix([mpf(t) for t in s])
        for it in range(60):
            g,H=gh(y); st=lu_solve(H,-g)
            if norm(st)>mpf('0.05'): st*=mpf('0.05')/norm(st)
            y=y+st
            if norm(st)<mpf(10)**-40: break
        g,H=gh(y); E=eigsy(H,eigvals_only=True)
        print('  start',s,'->',[mp.nstr(t,10) for t in y],'|grad|=',mp.nstr(norm(g),3),'Hessian',[mp.nstr(e,6) for e in E],'steps',it+1)
run(472,[(0,0,'0.01'),(0,0,'-0.01'),('0.003','0.002','0.009'),('-0.004','0.001','-0.007'),('0.01','0.0','0.0'),('0.02','0.01','0.005'),(0,0,0)])
