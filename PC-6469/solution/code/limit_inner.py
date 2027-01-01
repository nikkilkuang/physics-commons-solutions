"""Inner radius of the limit strings (Sec. 6.6): does the cross-section reach the axis?
   The string has its horizon at Y=Y_h and the axis of phi inside the ring at x=1.  On the axis x=1 the proper distance from the horizon to the point Y -> 0 (far inside) diverges logarithmically; compared with
   AdS5 in the same coordinates it defines an effective inner radius   E_in = lim sqrt(Omega1-1) rho_in = sqrt(w) Y_h exp( int_0^Y_h [ sqrt(A/(A_0 H))/(1+Y) - 1 ] dY/Y ),
   i.e. the radius rho_in (in units of the AdS radius, much larger than 1) at which the same proper distance from the centre would be reached in a space that is exactly the limit Y -> 0 of the solution.  E_in=0: the horizon touches the axis.
   A, H: functions of the metric ansatz (nullgeom.py), A_0=A(Y=0).
usage: limit_inner.py [FILE.npz ...]     default: all files data/states/lim_*.npz.  Output: table, and for every Omega2 the behaviour at the cold end: zero of a straight line through E_in^2 of the three coldest solutions, or the smallest E_in"""
import sys,os,glob,json,subprocess,warnings; warnings.filterwarnings('ignore'); os.environ.setdefault('REG','1'); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from nullsolve import *
KMAX=4e-3
def inner(r,nq=200):
    """E_in and the values T, A, P1+U^2/T at Y=0 on the axis x=1"""
    g=r.g; Yh=-g.yh; t,w=np.polynomial.legendre.leggauss(nq); th=(t+1)*pi/2; wt=w*pi/2; Y=Yh*(1-np.cos(th))/2; dY=Yh*np.sin(th)/2*wt
    q=r.line(1.0,-Y); W=1+Y; z=W/(W+g.c)*(1+Yh+g.c)/(1+Yh); H=1-Y/Yh*z**4; q0=r.line(1.0,np.array([-1e-9])); T0,A0,U0=q0[0,0],q0[2,0],q0[6,0]; I=np.sum(dY/Y*(np.sqrt(np.maximum(q[2],1e-30)/H/A0)/W-1))
    return np.sqrt(r.w)*Yh*np.exp(I),T0,A0,q0[1,0]+U0**2/T0
def rows(F):
    o=[]
    for f in F: r=NRing.load(f); c=r.charges(); o.append((round(float(r.O2),4),float(r.kap),*map(float,inner(r)),float(c['ratio']),float(c['kaperr']),os.path.basename(f)[:-4]))
    return o
if __name__=='__main__':
    if sys.argv[1:2]==['--rows']: print(json.dumps(rows(sys.argv[2:]))); sys.exit()
    data=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'data'); R=[]; G={}
    for f in sys.argv[1:] or sorted(glob.glob(os.path.join(data,'states','lim_*.npz'))): z=np.load(f); G.setdefault(str(int(z['logv'])) if 'logv' in z else '0',[]).append(f)
    for v,F in G.items():                                                        # every state is evaluated with the unknowns (LOGV) with which it was computed: the interpolation between the nodes depends on this choice
        R+=map(tuple,json.loads(subprocess.run([sys.executable,os.path.abspath(__file__),'--rows',*F],env={**os.environ,'LOGV':v},capture_output=True,text=True,check=True).stdout.strip().split('\n')[-1]))
    print('| Ω₂ | κ | E_in | T, A, P₁+U²/T at Y=0 | S/S* | κ error | state |')
    for v in sorted(R): print('| %s | %.4f | %.4f | %.4f, %.4f, %.4f | %.4f | %.1e | %s |'%(('%.2f'%v[0] if abs(v[0]-round(v[0],2))<1e-9 else '%.4f'%v[0],)+v[1:]))
    print()
    for o in sorted({v[0] for v in R}):
        L=[]
        for v in sorted([v for v in R if v[0]==o and v[7]<KMAX],key=lambda v:v[1]):          # solutions at least 1 % apart in kappa; of two closer ones the more accurate one
            if not L or v[1]>1.01*L[-1][1]: L.append(v)
            elif v[7]<L[-1][7]: L[-1]=v
        if len(L)<3: continue
        i=int(np.argmin([v[2] for v in L]))
        if i==0: c=np.polyfit([v[1] for v in L[:3]],[v[2]**2 for v in L[:3]],1); print('Omega2=%.2f: E_in falls down to the coldest solution (%.3f at kappa=%.4f); straight line through E_in^2 of the three coldest: zero at kappa=%.3f'%(o,L[0][2],L[0][1],-c[1]/c[0]))
        else: print('Omega2=%.2f: smallest E_in %.3f at kappa=%.4f, then it grows again (%.3f at kappa=%.4f): the string stays away from the axis'%(o,L[i][2],L[i][1],L[0][2],L[0][1]))
    from limit_table import membranes
    for k0,pat in ((.213,('LT117','LT12_k0.213')),(.16,('LT118','LT12c_k0.160'))):                # runs with fixed kappa and Omega2 lowered from 1.2; here solutions with a kappa error up to 6e-3
        L=sorted({v[0]:v for v in R if v[8][4:].startswith(pat) and v[7]<6e-3}.values())
        if len(L)<4: continue
        c=np.polyfit([v[0] for v in L[:3]],[v[2]**2 for v in L[:3]],1); o=-c[1]/c[0]; m=max(membranes(k0,o),key=lambda m:m[0])[0]
        q0=[np.polyval(np.polyfit([v[2]**2 for v in L[:n]],[v[6] for v in L[:n]],n-2),0.) for n in (3,4)]; print('kappa=%.3f: S/S* of the strings extrapolated to E_in=0 (linear and quadratic in E_in^2): %.3f, %.3f'%(k0,*q0))
        print('kappa=%.3f: E_in falls from %.3f (Omega2=%.4g) to %.3f (Omega2=%.4f, kappa error %.1e), S/S* rises from %.3f to %.3f; straight line through E_in^2 of the three lowest Omega2: zero at Omega2=%.3f; Kerr membrane there (larger r): r=%.3f, S/S*=%.3f'%(k0,L[-1][2],L[-1][0],L[0][2],L[0][0],L[0][7],L[-1][6],L[0][6],o,m,2*m/(1+m*m)))
    print('Kerr membranes at kappa=0, r^2=1-Omega2^2/2: S/S*='+', '.join('%.3f (Omega2=%.2f)'%(2*np.sqrt(1-o*o/2)/(2-o*o/2),o) for o in (1.16,1.17,1.18,1.2)))
