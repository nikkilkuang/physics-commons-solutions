"""automatic continuation with increasing resolution.  auto.py n tag start dir bstop [maxsteps]  ; start = st-file or 'k,amp,sgn' ; dir = -1/+1 initial direction of beta (0: away from the round solution)"""
import sys; from br import *
SIZE=[(24,20),(28,28),(36,36),(44,44),(52,52),(60,56)]; LAM=(1.,.6,.35,.2,.12,.07,.04); KAP=(None,.6,.3,.15,.08,.04); TOL=float(os.environ.get('TOL','1e-7'))
_c={}
def mk(n,Nr,Na,lam,kap):
    q=(n,Nr,Na,lam,kap)
    if q not in _c:
        if len(_c)>3: _c.pop(next(iter(_c)))
        _c[q]=U2(n,Nr,Na,lam,kap=kap)
    return _c[q]
class Lite(U2):
    """grid only (for the choice of the coordinate maps)"""
    def __init__(B,n,Nr,Na,lam,kap):
        B.n,B.Nr,B.Na,B.lam,B.kap,B.pk,B.mul=n,Nr,Na,lam,kap,None,False; t=np.cos(2*np.pi*np.arange(Nr)/(2*Nr-1)); s=(1+t)/2; X=1-s; r=s if kap is None else 1-X*kap/(1+kap-X); psi=(np.arange(Na)+.5)*np.pi/n/Na; ch=n*psi/2; ph=2/n*np.arctan2(np.sin(ch),lam*np.cos(ch)); B.s=s; B.r=r; B.R=np.repeat(r,Na); B.A=np.tile(ph,Nr); B.k=n*np.arange(Na); B.Ci=np.linalg.inv(np.cos(np.outer(psi,B.k)))
def tails(B,U):
    """relative size of the last radial and angular coefficients of v, phi, u"""
    if not hasattr(B,'Ti'): B.Ti=np.linalg.inv(np.polynomial.chebyshev.chebvander(2*B.s-1,B.Nr-1))
    a=b=0.
    for f in B.split(U) if hasattr(B,'N') else np.split(U[:3*B.Nr*B.Na],3):
        c=np.abs(B.Ti@f.reshape(B.Nr,B.Na)@B.Ci.T); m=c.max() if np.ptp(f)>1e-3 else 1.; a=max(a,c[-3:].max()/m); b=max(b,c[:,-3:].max()/m)
    return a,b
def choose(B,U,l,L):
    """best coordinate maps for the size SIZE[l]"""
    best=None
    for lam in LAM:
        for kap in KAP:
            C=Lite(B.n,*SIZE[l],lam,kap); V=np.concatenate([B.interp(f,C.R,C.A) for f in B.split(U)]); q=max(tails(C,V))
            if best is None or q<best[0]: best=(q,lam,kap)
    return best
def follow(n,U,b,A,t,lev,tag,bmin,ns,ds=.01,dsmax=.03,wb=.05,log=print,bmax=60.,nturn=3):
    B=A; t0=time.time(); out=[]; turns=0; i=0; full=False
    while i<ns:
        w=1/np.sqrt(3*B.N); m=np.append(np.full(B.unk,w*w),wb**2); Un,bn,nd,k,lu,sc=newton(B,U+ds*t[:-1],b+ds*t[-1],m*t,(m*t)@np.append(U+ds*t[:-1],b+ds*t[-1]),it=9,tol=1e-9)
        if not nd<1e-6:
            ds/=2
            if ds<2e-4: log('  step size too small'); return out+[('stuck',b)]
            continue
        e=np.zeros(B.unk+1); e[-1]=1/sc[-1]; tn=sl.lu_solve(lu,e,check_finite=False); tn/=np.sqrt(m@tn**2); c=(m*t)@tn
        if c<.85 and ds>1e-3: ds/=2; continue
        I=B.info(Un); ta=tails(B,Un)
        if max(ta)>TOL and lev<len(SIZE)-1:
            while True:
                q,lam,kap=choose(B,Un,lev,log)
                if q<.1*TOL or lev==len(SIZE)-1 or (q<.3*TOL and SIZE[lev]!=(B.Nr,B.Na)): break
                lev+=1
            C=mk(n,*SIZE[lev],lam,kap); tt=np.concatenate([B.interp(f,C.R,C.A) for f in B.split(t[:-1])]); U=transfer(B,C,U); g=tt/np.linalg.norm(tt); U,b,nd,k,_,_=newton(C,U,b) if abs(t[-1])*wb>.1 else newton(C,U,b,np.append(g,0),g@U); t=np.append(tt,t[-1]); B=C; w=1/np.sqrt(3*B.N); m=np.append(np.full(B.unk,w*w),wb**2); t/=np.sqrt(m@t**2); log('  grid %d x %d lam %.2f kap %s: beta %.6f it %d %.0e tails %.0e %.0e '%(*SIZE[lev],lam,kap,b,k,nd,*tails(B,U))+fmt(B.info(U))); 
            if lev<len(SIZE)-1 or not full: 
                full=lev==len(SIZE)-1; continue
        if tn[-1]*t[-1]<0: turns+=1; out.append(('turn',.5*(b+bn),I['Gmin'])); log('  *** turning point near beta %.4f'%(.5*(b+bn)))
        crossed=(b-4)*(bn-4)<=0
        U,b,t=Un,bn,tn; log('%3d beta %.6f db/ds %+.3f it %d %s ds %.3f t %.0f'%(i,b,t[-1]*wb,k,fmt(I)+' tails %.0e %.0e'%ta,ds,time.time()-t0)); save(tag,i,B,U,b,t); i+=1
        if crossed: log('  ### beta=4 crossed'); out.append(('cross4',b,I['Gmin'],I['Gmax']))
        if max(ta)>1e-4: log('  resolution lost'); return out+[('lost',b,I['Gmin'])]
        if I['Gmax']/I['Gmin']<1.02 and i>5: log('  back at the round solution'); return out+[('round',b)]
        if b<bmin or b>bmax: return out+[('end',b)]
        if turns>=nturn: return out+[('turns',b)]
        if k<=4 and c>.985: ds=min(1.4*ds,dsmax)
    return out+[('steps',b)]
def start(n,B,k0,x,amp):
    b0=k0*(k0+2)/2; row=np.append(x,0); U0=B.round(); U,b,nd,k,lu,sc=newton(B,U0+amp*x,b0,row,row@np.append(U0+amp*x,b0)); return U,b,nd
if __name__=='__main__':
    n=int(sys.argv[1]); tag=sys.argv[2]; st=sys.argv[3].split(','); dr=int(sys.argv[4]); bstop=float(sys.argv[5]); ns=int(sys.argv[6]) if len(sys.argv)>6 else 150; wb=.05; L=lambda s: print(s,flush=True)
    d,B=load(st[0]); U=d['U']; b=float(d['b']); lev=int(np.argmin([abs(l[0]-B.Nr)+abs(l[1]-B.Na) for l in SIZE])); t=d['t']; w=1/np.sqrt(3*B.N); m=np.append(np.full(B.unk,w*w),wb**2)
    if len(t)==1: J=B.jac(U,b); t=np.append(np.linalg.solve(J,-B.db(U,b)),1.)
    I=B.info(U)
    if 'FLIP' in os.environ or (I['ax0']<I['ax1'] and 'NOFLIP' not in os.environ): f=lambda y: np.concatenate([B.interp(q,B.R,np.pi/n-B.A) for q in B.split(y)]); U=f(U); t=np.append(f(t[:-1]),t[-1]); U,b,nd,k,_,_=newton(B,U,b); L('rotated by pi/n: it %d %.0e'%(k,nd))
    t=t/np.sqrt(m@t**2); t*=np.sign(t[-1])*dr if dr else 1; print(follow(n,U,b,B,t,lev,tag,bstop,ns,log=L))
