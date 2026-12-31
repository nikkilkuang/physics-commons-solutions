# own check of Section 5 / item 6: threshold n0 = 3/xi_-, limiting factor, conserved forms, growth for equal strengths
import numpy as np
from scipy.special import gamma, kv
from scipy.optimize import brentq
def sym(al):
    p=lambda x:2*gamma(1-2*al)*np.sin(np.pi*al)*x**(2*al-1)
    q=lambda x:2*np.sqrt(np.pi)/gamma(al)*(x/2)**(al-.5)*kv(.5-al,x)
    return p,q,-np.sqrt(np.pi)*gamma(al-.5)/gamma(al)
def expm2(M,t):          # exp(-i M t) for real 2x2 M via Cayley-Hamilton
    m=np.trace(M)/2; N=M-m*np.eye(2); D=complex(-(np.linalg.det(N))); w=np.sqrt(D)      # N^2 = D Id
    return np.exp(-1j*m*t)*(np.cos(w*t)*np.eye(2)-1j*(np.sin(w*t)/w)*N)
for al in (0.1,1/6):
    p,q,a=sym(al)
    A=lambda x,th:np.array([[th[0]*p(x),-th[1]*q(x)],[th[0]*q(x),-th[1]*p(x)+(th[0]+th[1])*a]])
    for th in ((1,2),(1,1.1),(1,1.01)):
        f=lambda lx:(th[0]+th[1])*(p(np.exp(lx))-a)-2*np.sqrt(th[0]*th[1])*q(np.exp(lx))
        xm=np.exp(brentq(f,-14,np.log(0.9)))
        n=1000*3/xm; M=A(3/n,th); w=np.sqrt(complex(-np.linalg.det(M-np.trace(M)/2*np.eye(2)))).real
        sup=max(np.linalg.norm(expm2(M,t),2) for t in np.linspace(0,2*np.pi/w,2001))
        print(f'al={al:.4f} th={th} n0={3/xm:.3f} sup norm at 1e3 n0={sup:.4f} formula={(np.sqrt(2*(th[0]**2+th[1]**2))+abs(sum(th)))/abs(th[0]-th[1]):.4f}')
    for n in (1e2,1e4,1e6):
        # physical time t=1: rescaled time = n^2^(2al)*... gap 3/n^2 -> tau=t*(3/n^2)^(-2al); xi=3/n
        x=3/n; M=x*A(x,(1,1)); tau=(3/n**2)**(-2*al)
        print('   th=(1,1) n=%.0e norm/n^(2al)=%.5f  2p(1)=%.5f'%(n,np.linalg.norm(expm2(M,tau),2)/n**(2*al),2*p(1.0)))
# conserved forms and definiteness
rng=np.random.default_rng(1); p,q,a=sym(1/6)
for x in (0.05,0.3,1.0,2.5):
    for th in ((1,2),(1.3,0.7),(1,-1.5)):
        M=np.array([[th[0]*p(x),-th[1]*q(x)],[th[0]*q(x),-th[1]*p(x)+(th[0]+th[1])*a]]); G1=np.diag([th[0],-th[1]]); s2=th[0]*th[1]*q(x)**2-.25*(sum(th))**2*(p(x)-a)**2
        g=2*th[0]*th[1]*q(x)/(sum(th)*(p(x)-a)); G2=np.array([[th[0],-g],[-g,th[1]]])
        print('xi',x,th,'sym defect G1 %.1e G2 %.1e'%(np.abs(G1@M-(G1@M).T).max(),np.abs(G2@M-(G2@M).T).max()),'s2<0:',s2<0,'G2>0:',bool(np.all(np.linalg.eigvalsh(G2)>0)))
