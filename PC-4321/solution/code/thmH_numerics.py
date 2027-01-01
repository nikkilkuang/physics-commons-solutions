#!/usr/bin/env python3
"""Part H: numerical exponents near the extreme Kerr string (lambda=0, zero-dipole family of Theorem B) against the predicted shifts (H.8).  Double precision; not part of the proof.
Background: (B1)-(B4) by Gauss-Newton on N Gauss-Legendre nodes (C^2=1, k=d_1, x+-=+-1, F(0)=1/4, Phi(0)=eps; l=-Lambda is an unknown).
Exponents: the full 5D linearisation of thmF_modes.py (no use of the reduction of part H), unknowns restricted to the sector (p_x,p_2).

  thmH_numerics.py N TOP EPS1 EPS2 ...   exponents in (0.4,TOP); the shifts, divided by the predicted power of eps, are extrapolated to eps=0 (polynomial in eps^2).
  thmH_numerics.py exc N                 two exceptional amplitudes (H.9): where an exponent of the sector (+1,-1) equals 3, and where one of the sector (-1,+1) equals 4.
Exponents closer than 0.0015 to 1 are not separated from the gauge modes at n=1; so the pair at n=1, sector (-1,+1), needs eps>=0.2.  Values closer than about 2e-5 are merged."""
import os,sys
for _k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'): os.environ.setdefault(_k,'1')
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, thmF_modes as M
leg=np.polynomial.legendre
class Z:
    def __init__(s,N,lam):
        s.N=N; s.mu=2*lam/np.sqrt(3); s.lam=lam; s.x,s.wq=leg.leggauss(N); s.D=M.diffmat(s.x); m=N//2; s.m=m; s.E=np.zeros((N,m))
        for i in range(m): s.E[m+i,i]=1; s.E[m-1-i,i]=1
        Vi=np.linalg.inv(leg.legvander(s.x,N-1)); s.at0=(leg.legvander(np.array([0.0]),N-1)@Vi)[0]; s.at1=(leg.legvander(np.array([1.0]),N-1)@Vi)[0]
    def parts(s,Y): m=s.m; return [s.E@Y[i*m:(i+1)*m] for i in range(4)]+[Y[4*m]]
    def F(s,Y,eps):
        x=s.x; D=s.D; w=1-x*x; th,U,V,Ph,l=s.parts(Y); mu=s.mu; G=np.exp(U); F=np.exp(V); Ps=s.at1@Ph; ch=(Ph-Ps)/w; ct=mu*(Ph+Ps)*ch/th; bt=(4*mu/3)*(Ph-Ps)*(Ph+2*Ps)*ch/th    # c~/Q, beta~/Q
        Q=w*th; Q1=-2*x*th+w*(D@th); dP=D@Ph; op=lambda f: Q1*(D@f)+Q*(D@(D@f)); r1=D@Q1+2-6*l*G
        r2=op(V)-(2*l*G-(4/3*Ph**2/G-4/3*G*F*dP**2+8/3*ct**2*F*Q+bt**2*G*F**2)); r3=op(U)-(-2+2*l*G+Q/(G**2*F)+8/3*Ph**2/G+4/3*G*F*dP**2+4/3*ct**2*F*Q)
        g=G*F; r4=(D@g)*dP+g*(D@dP)+Ph/G+2*mu*Ph*ct*F+ct*bt*G*F**2*Q; m=s.m; return np.concatenate([r[m:] for r in (r1,r2,r3,r4)]+[[s.at0@V-np.log(0.25),s.at0@Ph-eps]])
    def solve(s,eps):
        x=s.x[s.m:]; Y=np.concatenate([np.ones(s.m),np.log(1+x*x),np.log(0.25)*np.ones(s.m),eps*(1-x*x)/(1+x*x),[eps**4*(1-s.lam**2)/9]])
        for it in range(30):
            r=s.F(Y,eps); J=np.zeros((len(r),len(Y))); C=Y.astype(complex)
            for i in range(len(Y)): C[i]+=1e-30j; J[:,i]=s.F(C,eps).imag/1e-30; C[i]=Y[i]
            dY=np.linalg.lstsq(J,-r,rcond=1e-14)[0]; Y=Y+dY
            if np.abs(dY).max()<1e-12: break
        return Y
class NHL(M.NH):
    Lam=-1.0
    def check(s): return max(np.abs(z).max() for z in M.residual(*s.base(),s.Lam,s.lam))
    def linop(s,n):
        x=s.x; w=1-x**2; N=s.N; h=1e-30; rows=[(i,j) for i in range(5) for j in range(i,5)]; px={0:0,1:0,2:1,3:-1,4:0}; C=np.zeros((3,14,N,20)); L=np.zeros((20*N,14*N))
        for k,name in enumerate(M.NAMES):
            for o in range(3):
                b=s.base(complex); jet=[np.zeros(N)]*3; jet[o]=1j*h*np.ones(N); M.add(name,jet,n,x,*b); E,Mx=M.residual(*b,s.Lam,s.lam)
                for q,(i,j) in enumerate(rows): C[o,k,:,q]=E[:,i,j].imag/h
                C[o,k,:,15:]=Mx.imag/h
        for q in range(20):
            for k in range(14): L[q*N:(q+1)*N,k*N:(k+1)*N]=np.diag(C[0,k,:,q])+C[1,k,:,q][:,None]*s.D+C[2,k,:,q][:,None]*s.D2
        for q,(i,j) in enumerate(rows): L[q*N:(q+1)*N]*=(w**({2:2,-2:-1,1:1,-1:0,0:0}[px[i]+px[j]] if (i,j)!=(2,3) else 0))[:,None]
        L[18*N:19*N]*=w[:,None]; return L
def background(N,lam,eps):
    z=Z(N,lam); Y=z.solve(eps); th,U,V,Ph,l=z.parts(Y); x=z.x; w=1-x*x; G=np.exp(U); F=np.exp(V); P0=z.at1@Ph; ps=(Ph-P0)/w; mu=z.mu; D=z.D
    integ=lambda f: (lambda c: leg.legval(x,c)-leg.legval(0.0,c))(leg.legint(leg.legfit(x,f,N-1)))
    om=integ(-(4*mu/3)*ps**2*(Ph+2*P0)*G*F**2/th**2); p=th/(G*F); a2=integ(om*(D@(w*ps))+mu*ps*(Ph+P0)*F/th)
    o=NHL(N,lam,G,{'V':-G+w*p,'H1':p,'H2':w*p*om,'gxx':G/th,'g11':p,'g12':p*om,'g22':F+w*p*om**2,'av':Ph,'a1':ps,'a2':a2}); o.Lam=-l; return o,l
XODD={'Hx','gx1','gx2','ax'}; TWO={'H2','gx2','g12','a2'}
def sector_columns(N,px,p2):
    names=[k for k in M.NAMES if (k in TWO)==(p2==-1)]; m=N//2; T=np.zeros((14*N,len(names)*m))
    for b,k in enumerate(names):
        q=M.NAMES.index(k); sg=px*(-1 if k in XODD else 1)
        for i in range(m): T[q*N+i,b*m+i]=1; T[q*N+N-1-i,b*m+i]=sg
    return T
def predicted(n):
    """(mode, power of eps, coefficient) for the odd modes at n; coefficients of (H26)"""
    x,wq=leg.leggauss(4*n+60); P=leg.legval(x,[0]*n+[1]); I=[np.sum(wq*P**2/(1+x*x)**k) for k in range(4)]; N=n*(n+1); dt=lambda c: sum(a*b for a,b in zip(c,I)); out={(-1,1):[],(1,-1):[]}
    bD=dt([0,8/9,-16*(N+4)/9,64/9]); wM=dt([N**2*(15*N-13)/(9*(4*N-3)),(3*N**2+23*N-15)/27,-2*(2*N**2-13*N-60)/27,-8*(7*N+15)/27]); TN=-(5/3)*N*(N-2)/((2*n-1)*(2*n+1)*(2*n+3))
    a=dt([0,-128/3,1024/3,-1024/3]); b=dt([0,-8*(5*N-2)/9,32*(3*N-4)/9,-64*(N-2)/9]); c=dt([N**2*(5*N-3)/(48*(4*N-3)),-(19*N**2-15*N+6)/144,(19*N**2-18*N+24)/72,-(2*N**2-3*N+6)/18]); s=dt([5*N**2*(N-1)/(48*(4*N-3)),-N*(11*N-7)/144,N*(N-28)/72,N*(2*N+7)/18])
    if n%2: out[-1,1]=[('D,Mi',3,-abs(bD)/np.sqrt(12*N)),('D,Mi',3,abs(bD)/np.sqrt(12*N))]+([('T2',4,TN)] if n>1 else []); out[1,-1]=[('K1',4,-8*s/N if n>1 else 0.0)]
    else: out[-1,1]=[('T1',4,TN),('M1',4,-wM/(2*N))]; out[1,-1]=[('AX,Ki',2,-a/32),('AX,Ki',6,(a*c-b*b)/(4*N))]
    return out
def exceptional(N):
    from scipy.optimize import brentq
    for sec,n,a,b in (((1,-1),3,0.985,0.998),((-1,1),4,0.93,0.95)):
        def f(eps): o,l=background(N,0.0,eps); z=np.array([q[0] for q in M.exponents_eig(M.pencil(o,sector_columns(N,*sec)),n-0.4,n+0.4)]); return z[np.argmin(abs(z-n))]-n
        fa,fb=f(a),f(b); e=brentq(f,a,b,xtol=1e-9); o,l=background(N,0.0,e); P=M.pencil(o,sector_columns(N,*sec)); print('sector (%+d,%+d): exponent-%d = %+.5f at eps=%g, %+.5f at eps=%g; zero at eps=%.7f (exponent-%d = %.1e there; residual of the background %.1e, |Lambda|=%.5f)'%(*sec,n,fa,a,fb,b,e,n,f(e),o.check(),l),flush=True)
if __name__=='__main__':
    if sys.argv[1]=='exc': exceptional(int(sys.argv[2])); sys.exit()
    N,top,E=int(sys.argv[1]),float(sys.argv[2]),[float(z) for z in sys.argv[3:]]; ex={}; E2=np.array(E)**2
    for eps in E:
        o,l=background(N,0.0,eps); print('eps=%g N=%d: residual of the 5D equations %.1e, 9|Lambda|/eps^4=%.6f'%(eps,N,o.check(),9*l/eps**4),flush=True)
        for sec in ((-1,1),(1,-1)): ex[eps,sec]=np.array([z[0] for z in M.exponents_eig(M.pencil(o,sector_columns(N,*sec)),0.4,top)])
    fit=lambda q: np.linalg.solve(np.vander(E2,len(E),increasing=True),q)[0]           # polynomial in eps^2 through all amplitudes, value at eps=0
    print(' n (p_x,p_2) mode         '+' '.join('n(%g)-n    '%e for e in E)+'   divided by   extrapolated   predicted')
    for n in range(1,int(top)+1):
        for sec,L in predicted(n).items():
            num=[np.sort(ex[eps,sec][np.abs(ex[eps,sec]-n)<0.5])-n for eps in E]; L=sorted(L,key=lambda z: z[2] if z[0]!='D,Mi' else 9*np.sign(z[2]))
            if n==1: num=[q[q!=0] if sec==(-1,1) else q for q in num]
            if any(len(q)!=len(L) for q in num): print('%2d (%+d,%+d)  not resolved: %s exponents, expected %d'%(n,*sec,[len(q) for q in num],len(L))); continue
            num=np.array(num); pr=lambda nm,v,k,c: print('%2d (%+d,%+d)  %-12s '%(n,*sec,nm)+' '.join('%+.4e'%q for q in v)+'   eps^%d      %+.5f      %s'%(k,fit(v/np.array(E)**k),'%+.5f'%c if c is not None else '   -'),flush=True)
            for i,(nm,k,c) in enumerate(L):
                if len(nm)<4: pr(nm,num[:,i],k,c)
            if L[0][0]=='AX,Ki': K=dict((k,c) for _,k,c in L); pr('AX+Ki',num[:,0]+num[:,1],2,K[2]); pr('AX*Ki',num[:,0]*num[:,1],6,K[6])
            if n%2 and sec==(-1,1): j=len(L)-1; pr('(D,Mi) diff/2',(num[:,j]-num[:,0])/2,3,L[j][2]); pr('(D,Mi) mean',(num[:,j]+num[:,0])/2,4,None)
