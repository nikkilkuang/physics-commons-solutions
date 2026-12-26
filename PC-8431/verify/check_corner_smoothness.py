#!/usr/bin/env python3
"""Lemma 2 (smoothness at a node implies (H2)).
1. (sympy, exact) the algebra used in the proof: inverse of the Gaussian null metric g=2dv(dR+R h_a dx^a+R f dv/2)+gamma (nondegenerate horizon), rho^2=R(R adj(lam)hh-f det lam),
   orbit space metric in x_a=sqrt(X_a), z-z_j+i rho=(eta_2+i eta_1)^2 => w_1=2 eta_1^2, w_2=2 eta_2^2
2. (numerics) (H2) itself on exact metrics: Myers-Perry with two spins (both poles of the horizon) and the balanced ring with two spins of Pomeransky-Sen'kov
   (both poles of the horizon and the axis-axis corner).  On the square 0<=w_1,w_2<=delta the 2d Chebyshev coefficients of g_AB, g(v_j,.)/w_1, g(v_{j-1},.)/w_2 must decay
   geometrically; for the ring also X_1/w_1 and X_2/w_2 with X_1,X_2 the invariant coordinates 1-|x|, |y-y_corner| (last step of the proof).
   Control: |v_j|=sqrt(g(v_j,v_j)) is not smooth in (w_1,w_2); its coefficients decay only like a power of the order and must stay far above rounding error."""
import sympy as sp, numpy as np, mpmath as mp
bad=0
def ok(name,c):
    global bad
    print(('  ok   ' if c else '  FAIL ')+name,flush=True); bad+=not c
def algebra():
    print('1. algebra (exact)')
    R,f=sp.symbols('R f'); G=sp.Matrix(3,3,lambda i,j:sp.Symbol('g%d%d'%(min(i,j),max(i,j)))); h=sp.Matrix(sp.symbols('h0:3'))          # x^a=(s,phi1,phi2), f=script F
    M=sp.zeros(5,5); M[0,0]=R*f; M[0,1]=M[1,0]=1
    for i in range(3):
        M[0,2+i]=M[2+i,0]=R*h[i]
        for j in range(3): M[2+i,2+j]=G[i,j]
    Gi=G.adjugate()/G.det(); hu=Gi*h; h2=(h.T*hu)[0]; Inv=sp.zeros(5,5); Inv[0,1]=Inv[1,0]=1; Inv[1,1]=R*(R*h2-f)
    for i in range(3):
        Inv[1,2+i]=Inv[2+i,1]=-R*hu[i]
        for j in range(3): Inv[2+i,2+j]=Gi[i,j]
    ok('inverse metric: |dR|^2=R(R|h|^2-f), <dR,dx^a>=-R h^a, <dx^a,dx^b>=gamma^ab',sp.simplify(M*Inv-sp.eye(5))==sp.zeros(5,5))
    idx=[0,3,4]; K=M.extract(idx,idx); lam=G.extract([1,2],[1,2]); hh=sp.Matrix([h[1],h[2]])
    ok('rho^2=-det g_AB=R(R adj(lam)(h,h)-f det lam)',sp.expand(-K.det()-R*(R*(hh.T*lam.adjugate()*hh)[0]-f*lam.det()))==0)
    x1,x2=sp.symbols('x1 x2',positive=True); a11,a12,a22=sp.symbols('A11 A12 A22'); X=sp.Matrix([[x1**2*a11,x1**2*x2**2*a12],[x1**2*x2**2*a12,x2**2*a22]]); J=sp.diag(1/(2*x1),1/(2*x2))
    ok('orbit space metric in x_a=sqrt(X_a): (A11, x1 x2 A12, A22)/4',sp.simplify(J*X*J-sp.Matrix([[a11,x1*x2*a12],[x1*x2*a12,a22]])/4)==sp.zeros(2,2))
    e1,e2=sp.symbols('eta1 eta2',real=True); q=sp.expand((e2+sp.I*e1)**2); z,rho=sp.re(q),sp.im(q); r=e1**2+e2**2
    ok('w_1=2 eta_1^2, w_2=2 eta_2^2, rho=2 eta_1 eta_2',sp.expand(rho**2+z**2-r**2)==0 and sp.expand(r-z-2*e1**2)==0 and sp.expand(r+z-2*e2**2)==0 and sp.expand(rho-2*e1*e2)==0)
N=16
nodes=[np.cos(np.pi*(2*j+1)/(2*N)) for j in range(N)]; T=np.array([[np.cos(np.pi*i*(2*j+1)/(2*N)) for j in range(N)] for i in range(N)])*2/N; T[0]/=2
def decay(vals):                                         # vals[a][b][q]: relative size of the coefficients of order 3,7,11,15 in either direction
    A=np.array(vals,dtype=float); co=np.einsum('ia,jb,abq->ijq',T,T,A); out=[]
    for q in range(A.shape[2]): c=abs(co[:,:,q])/abs(A[:,:,q]).max(); out.append([max(c[n-1:n+1,:].max(),c[:,n-1:n+1].max()) for n in (3,7,11,15)])
    return np.array(out)
def rows(g,vL,vR,w1,w2,extra=()):                        # vL=v_{j-1}, vR=v_j
    d=lambda v,i:mp.fsum(v[a]*g[a,i] for a in range(3)); nr=mp.sqrt(abs(mp.fsum(d(vR,i)*vR[i] for i in range(3))))
    return [float(t) for t in [g[0,0],g[0,1],g[0,2],g[1,1],g[1,2],g[2,2]]+[d(vR,i)/w1 for i in range(3)]+[d(vL,i)/w2 for i in range(3)]+list(extra)+[nr]]
def job(a):
    mp.mp.dps=40
    if a[0]=='MP':
        from check_exact_metrics import MP
        _,a1,a2,m0,pole=a; m=MP(a1,a2,m0); h=m.ell/2; Om=[m.a1/(m.rp2+m.a1**2),m.a2/(m.rp2+m.a2**2)]; xi=[mp.mpf(1)]+Om; e1=[0,1,0]; e2=[0,0,1]
        zj,vL,vR=(-h,e2,xi) if pole=='left' else (h,xi,e1); de=mp.mpf('.3')*m.ell
        V=[[rows(m.g(mp.sqrt(w1*w2),zj+(w2-w1)/2),vL,vR,w1,w2) for w2 in (de*(1+mp.mpf(t))/2 for t in nodes)] for w1 in (de*(1+mp.mpf(t))/2 for t in nodes)]
        return 'Myers-Perry a1=%s a2=%s rho0^2=%s, %s pole'%(a1,a2,m0,pole),decay(V),True
    from ps_ring import funcs
    _,la,nu,corner=a; la,nu=mp.mpf(la),mp.mpf(nu); Gf,g,rho2,z=funcs(la,nu,mp.mpf(1)); yh=(-la+mp.sqrt(la*la-4*nu))/(2*nu); o=mp.mpf(1)
    gx=g(mp.mpf('.3'),yh*(1-mp.mpf(10)**(-34))); L=mp.matrix([[gx[1,1],gx[1,2]],[gx[1,2],gx[2,2]]]); Om=-(L**-1)*mp.matrix([gx[0,1],gx[0,2]]); xi=[o,Om[0],Om[1]]; e1=[0,1,0]; e2=[0,0,1]
    # corner: point (xc,yc); X_1 (zero on the right rod) and X_2 (zero on the left rod) as functions; rods x=-1: m_2 | y=y_h: xi | x=1: m_2 | y=-1: m_1
    xy={'left pole':lambda X1,X2:(-1+X2,yh+X1),'right pole':lambda X1,X2:(1-X1,yh+X2),'axis corner':lambda X1,X2:(1-X2,-1-X1)}[corner]; vL,vR={'left pole':(e2,xi),'right pole':(xi,e2),'axis corner':(e2,e1)}[corner]
    zs=[z(-o,yh),z(o,yh),z(o,-o)]; k={'left pole':0,'right pole':1,'axis corner':2}[corner]; zj=zs[k]; gap=min(abs(zs[i]-zj) for i in range(3) if i!=k); de=mp.mpf('.3')*gap
    s=mp.mpf(10)**(-15); a1=-(z(*xy(s,0))-zj)/s; a2=(z(*xy(0,s))-zj)/s; V=[]; pos=True                                                  # z-z_j=-a1 X_1+a2 X_2+...
    for t1 in nodes:
        w1=de*(1+mp.mpf(t1))/2; row=[]
        for t2 in nodes:
            w2=de*(1+mp.mpf(t2))/2
            def solve(f,start):
                u1,u2=w1*f,w2*f; F=lambda p,q:(rho2(*xy(u1*p,u2*q))/(u1*u2)-1,(z(*xy(u1*p,u2*q))-zj-(u2-u1)/2)/(u1+u2)); return mp.findroot(F,start,tol=1e-60,maxsteps=40)
            sol=(1/(2*a1),1/(2*a2))
            for f in (mp.mpf('.01'),mp.mpf('.1'),mp.mpf('.3'),mp.mpf('.6'),mp.mpf(1)): sol=tuple(solve(f,sol))                              # continuation from the corner outwards
            p,q=sol; pos&=bool(p>0 and q>0); row.append(rows(g(*xy(w1*p,w2*q)),vL,vR,w1,w2,(p,q)))
        V.append(row)
    return 'ring lambda=%s nu=%s, %s'%(a[1],a[2],corner),decay(V),pos
if __name__=='__main__':
    from multiprocessing import Pool
    algebra(); print('2. exact metrics: relative size of the Chebyshev coefficients of order 3,7,11,15 on 0<=w_1,w_2<=0.3*(distance to the next node); worst function of each group')
    jobs=[('MP','0.3','-0.5','1.7','left'),('MP','0.3','-0.5','1.7','right')]+[('PS',l,n,c) for l,n in (('.7','.1'),('.5','.03')) for c in ('left pole','right pole','axis corner')]
    with Pool(6) as pool: res=pool.map(job,jobs,chunksize=1)
    for name,d,pos in res:
        s=d[:-1]; c=d[-1]; fl=lambda r:' '.join('%.1e'%t for t in r); rate=max(s[q,n+1]/s[q,n] for q in range(len(s)) for n in range(3) if s[q,n+1]>1e-13)
        print('  '+name); print('      g_AB %s | g(v_j,.)/w_1, g(v_j-1,.)/w_2 %s |%s control |v_j| %s'%(fl(s[:6].max(0)),fl(s[6:12].max(0)),' X_a/w_a %s |'%fl(s[12:].max(0)) if len(s)>12 else '',fl(c)))
        ok('(H2): geometric decay (worst factor per 4 orders %.1e, order 15 <=%.0e)%s; control still %.0e at order 15'%(rate,s[:,3].max(),', X_a/w_a>0' if len(s)>12 else '',c[3]),bool(rate<1e-2 and s[:,3].max()<1e-12 and pos and c[3]>1e-5))
    print('failures',bad)
