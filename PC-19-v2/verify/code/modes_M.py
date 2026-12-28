"""Can a non-LCF branch split off the LCF (rotationally symmetric) families of the AUXILIARY coupling problem Ric(ghat)=beta dphi^2+V ghat, beta=24/M, at some M != 4?
Part 1 (symbolic, 'sym'): linearisation for angular degree l in the gauge h = H0 Y dt^2 + a^2 K Y gamma, dphi = f Y on ghat=dt^2+a^2 gamma.
Part 2 (numerical): along the two-tip family M(tau) (tau = phi at the poles) and the unequal two-tip family the regular solutions from both poles are matched; a zero of the Wronskian-type determinant is a kernel element.
Part 3 (numerical, 'scan'): a closed solution has exactly one critical point of a (at a'=0 the constraint gives V-beta phi'^2=2/a^2>0, so a''<0).  A kernel element of degree l is a pair of regular solutions from the two poles matched there,
so f'/f>0 at a'=0 for EVERY shooting solution (M, tau) excludes kernels on all closed solutions, equal tips or not.  f'/f increases with l, so l=2 is enough.
usage: modes_M.py sym | modes_M.py num [lmax] | modes_M.py scan"""
import sys, numpy as np
def symbolic():
    import sympy as sp
    t,th,ph=sp.symbols('t theta phi_'); X=[t,th,ph]; be=sp.Symbol('beta',positive=True); a,p=sp.Function('a')(t),sp.Function('p')(t); H0,K,f=[sp.Function(n)(t) for n in ('H0','K','f')]; Vf=lambda x: 2*(3*sp.exp(-4*x)-2*sp.exp(-6*x)); x=sp.Symbol('x'); V=Vf(p); V1=sp.diff(Vf(x),x).subs(x,p); V2=sp.diff(Vf(x),x,2).subs(x,p); A,P,Pp,Ap=sp.symbols('A P Pp Ap')
    app=a*(-be*sp.diff(p,t)**2-V)/2; ppp=V1/(2*be)-2*sp.diff(a,t)*sp.diff(p,t)/a; con=(1-sp.diff(a,t)**2)/a**2-V+(be*sp.diff(p,t)**2+V)/2      # =0
    D=lambda F,i: sp.diff(F,X[i])
    def ricci(g):
        gi=g.inv(); G=[[[sum(gi[i,s]*(D(g[s,j],k)+D(g[s,k],j)-D(g[j,k],s)) for s in range(3))/2 for k in range(3)] for j in range(3)] for i in range(3)]
        return sp.Matrix(3,3,lambda j,k: sum(D(G[i][j][k],i)-D(G[i][j][i],k)+sum(G[i][i][s]*G[s][j][k]-G[i][k][s]*G[s][j][i] for s in range(3)) for i in range(3))),G,gi
    e=sp.Symbol('e'); red=lambda z: sp.simplify(sp.expand(z)); out={}
    for l in (2,3):
        Y=sp.legendre(l,sp.cos(th)); g=sp.diag(1+e*H0*Y,a**2*(1+e*K*Y),a**2*sp.sin(th)**2*(1+e*K*Y)); q=p+e*f*Y; R,G,gi=ricci(g); E=sp.Matrix(3,3,lambda i,j: R[i,j]-be*D(q,i)*D(q,j)-Vf(q)*g[i,j]); L=E.applyfunc(lambda z: sp.simplify(sp.diff(z,e).subs(e,0)))
        tf=red((L[1,1]-L[2,2]/sp.sin(th)**2)/(sp.diff(Y,th,2)-sp.cos(th)/sp.sin(th)*sp.diff(Y,th))); print('l',l,'trace-free angular:',tf); L=L.subs(H0,0).doit()
        tA=red(L[0,1]/sp.diff(Y,th)); print('   (t,theta):',tA)
        box=sum(gi[i,j]*(sp.diff(q,X[i],X[j])-sum(G[k][i][j]*D(q,k) for k in range(3))) for i in range(3) for j in range(3))-sp.diff(Vf(x),x).subs(x,q)/(2*be); s=red(sp.diff(box,e).subs(e,0).subs(H0,0).doit()/Y); print('   scalar:',s)
        tt=red(L[0,0]/Y); print('   (t,t):',tt); an=red((L[1,1]+L[2,2]/sp.sin(th)**2)/(2*Y)); print('   angular trace:',an)
        # with K' = -2 beta p' f (from (t,theta)) the scalar equation is closed: compare with f''+2a'/a f' + r f
        z=s.subs(sp.diff(K,t),-2*be*sp.diff(p,t)*f); r=red(z-sp.diff(f,t,2)-2*sp.diff(a,t)/a*sp.diff(f,t)); print('   => r =',sp.simplify(r/f),' difference to -l(l+1)/a^2-V2/(2 beta)-2 beta p\'^2:',red(r/f+l*(l+1)/a**2+V2/(2*be)+2*be*sp.diff(p,t)**2))
        # consistency: (t,t) equation is the t-derivative of K'=-2 beta p' f once the background holds
        Kp=-2*be*sp.diff(p,t)*f; c=tt.subs(sp.diff(K,t,2),sp.diff(Kp,t)).doit().subs(sp.diff(K,t),Kp); c=c.subs(sp.diff(p,t,2),ppp); print('   (t,t) after substitution:',red(c))
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='sym': symbolic(); sys.exit()
    from scipy.integrate import solve_ivp; from scipy.optimize import brentq
    V=lambda p:2*(3*np.exp(-4*p)-2*np.exp(-6*p)); V1=lambda p:2*(-12*np.exp(-4*p)+12*np.exp(-6*p)); V2=lambda p:2*(48*np.exp(-4*p)-72*np.exp(-6*p)); scan=len(sys.argv)>1 and sys.argv[1]=='scan'; lmax=2 if scan else int(sys.argv[2]) if len(sys.argv)>2 else 5; ls=range(2,lmax+1)
    def rhs(b): return lambda t,y: np.concatenate([[y[1],y[0]*(-b*y[3]**2-V(y[2]))/2,y[3],V1(y[2])/(2*b)-2*y[1]*y[3]/y[0]],np.concatenate([[y[4+2*i+1],-2*y[1]/y[0]*y[4+2*i+1]+(l*(l+1)/y[0]**2+V2(y[2])/(2*b)+2*b*y[3]**2)*y[4+2*i]] for i,l in enumerate(ls)])])
    def shoot(tau,b,modes=True):
        """from the pole to the first zero of a' after which..., returns state at the first maximum of a"""
        L=np.exp(3*tau); t0=1e-3*L; V0=V(tau); p2=V1(tau)/(6*b); y=[t0-V0*t0**3/12,1-V0*t0**2/4,tau+p2*t0**2/2,p2*t0]
        for l in ls: y+=[1.,l/t0]
        ev=lambda t,y:y[1]; ev.terminal=True; ev.direction=-1; s=solve_ivp(rhs(b),(t0,50),y,events=ev,rtol=1e-11,atol=1e-13,method='DOP853'); return s.t[-1],s.y[:,-1]
    def famM(tau,M0,M1):
        F=lambda M: shoot(tau,24/M)[1][3]; return brentq(F,M0,M1,xtol=1e-12)
    if scan:
        low=(9.,None); n=0; bad=[]
        for M in np.arange(3.0,9.01,0.25):
            row=[]
            for tau in np.concatenate([np.arange(-4.,-0.5,0.1),np.arange(-0.5,1.21,0.05)]):
                if abs(tau)<1e-9: continue
                T,y=shoot(tau,24/M); 
                if abs(y[1])>1e-8: bad.append((M,tau)); continue
                n+=1; z=y[5]*y[0]/y[4]; row.append((z if y[4]>0 else -9.,tau)); low=min(low,(row[-1][0],(M,tau)))
            print('M %.2f  smallest a f\'/f at a\'=0 for l=2: %.4f at tau %.2f   (%d values of tau)'%(M,*min(row),len(row)),flush=True)
        print('shooting solutions checked',n,'smallest value %.4f at (M,tau)=(%.2f,%.2f)'%(low[0],*low[1]),'not reached a\'=0:',bad); sys.exit()
    print('two equal tips: at the equator a\'=phi\'=0.  Kernel of degree l iff f(eq)=0 (odd) or f\'(eq)=0 (even).  Columns: tau M | per l: f and f\' at the equator, normalised by the growth (sign change = kernel)')
    prevM=None; last=None
    for tau in np.concatenate([-np.arange(0.02,0.3,0.04),-np.arange(0.3,4.01,0.1)]):
        if prevM is None: M=famM(tau,6.,7.99)
        else:
            w=0.05
            while True:
                try: M=famM(tau,max(prevM-w*2,2.9),prevM+w); break
                except ValueError: w*=1.6
                if w>2: M=np.nan; break
        prevM=M; T,y=shoot(tau,24/M); sg=[]; txt=[]
        for i,l in enumerate(ls): f,fp=y[4+2*i],y[5+2*i]; n=np.hypot(f,fp*y[0]); txt.append('%+.3f %+.3f'%(f/n,fp*y[0]/n)); sg+=[np.sign(f),np.sign(fp)]
        if last is not None and sg!=last: txt.append('<== SIGN CHANGE')
        last=sg; print('%.3f %.7f | '%(tau,M)+' | '.join(txt),flush=True)
