"""branches in beta on the disc: br.py n Nr Na lam ds nsteps bmin,bmax tag start ; start = k,amp,sign | file.npz,dir ; steps in pseudo-arclength (sup-norm scaled)"""
import sys; from u2d import *
def transfer(A,B,U):
    """grid function of A to grid of B (same n)"""
    o=[A.interp(f,B.R,B.A) for f in A.split(U)]; return np.concatenate(o+([[U[-1] if A.mul else 0.]] if B.mul else []))
def save(tag,i,B,U,b,t=None): os.makedirs('st',exist_ok=True); np.savez('st/%s_%03d.npz'%(tag,i),U=U,b=b,n=B.n,Nr=B.Nr,Na=B.Na,lam=B.lam,mul=B.mul,t=np.zeros(1) if t is None else t,pk=np.array(B.pk if B.pk is not None else []),kap=0. if B.kap is None else B.kap)
def load(f):
    d=np.load(f); pk=[tuple(p) for p in d['pk']] if 'pk' in d and len(d['pk']) else None; A=U2(int(d['n']),int(d['Nr']),int(d['Na']),float(d['lam']),bool(d['mul']),pk,float(d['kap']) if 'kap' in d and d['kap']>0 else None); 
    if A.mul: A.setgauge(float(os.environ.get('GVAL','0')))
    return d,A
def ppk(a): return [(np.deg2rad(float(p.split(':')[0])),float(p.split(':')[1]),float(p.split(':')[2])) for p in a.split('/')] if a else None
if __name__=='__main__':
    n,Nr,Na,lam,ds,ns=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]),float(sys.argv[5]),int(sys.argv[6]); bmin,bmax=[float(v) for v in sys.argv[7].split(',')]; tag=sys.argv[8]; st=sys.argv[9].split(','); t0=time.time()
    B=U2(n,Nr,Na,lam,n==1,ppk(os.environ.get('PK','')),float(os.environ['KAP']) if 'KAP' in os.environ else None); w=1/np.sqrt(3*B.N); nU=B.unk
    if n==1: B.setgauge(float(os.environ.get('GVAL','0')))
    wb=float(os.environ.get("WB",".05"))        # norm: |dU|^2/(3N)+wb^2 db^2
    if st[0].endswith('.npz'):
        d,A=load(st[0]); U=transfer(A,B,d['U']); b=float(d['b']); U,b,nd,k,lu,sc=newton(B,U,b); J=B.jac(U,b); y=np.linalg.solve(J,-B.db(U,b)); t=np.append(y,1.); t/=np.sqrt((t[:-1]@t[:-1])*w*w+(wb*t[-1])**2); t*=np.sign(float(st[1])); print('restart beta %.6f it %d %.0e'%(b,k,nd),fmt(B.info(U)),flush=True)
    else:
        k0,amp,sg=int(st[0]),float(st[1]),float(st[2]); b=k0*(k0+2)/2; U=B.round(); J=B.jac(U,b); s=np.abs(J).max(1); uu,ss,vt=sl.svd(J/s[:,None]); print('smallest singular values',ss[-3:]); x=vt[-1]
        if 'DIR' in os.environ:
            c=[float(v) for v in os.environ['DIR'].split('/')]; r=B.R; z2=2*r/(1+r*r)*np.exp(1j*B.A); z1=(1-r*r)/(1+r*r); f=sum(c[j]*g for j,g in enumerate([np.real(z2)*(abs(z2)**2-2*z1**2),np.real(z2**3)])); K=vt[-len(c):].T; y,rs,_,_=np.linalg.lstsq(K[B.N:2*B.N],f,rcond=None); x=K@y; print('direction: fit error %.1e of %.1e'%(np.abs(K[B.N:2*B.N]@y-f).max(),np.abs(f).max()))
        p=x[B.N:2*B.N]; x=x/np.abs(p).max(); x*=sg*(1 if 'DIR' in os.environ else np.sign(B.interp(x[B.N:2*B.N],[1.],[np.pi/n])[0])); row=np.append(x,0); U0=U; U,b,nd,k,lu,sc=newton(B,U0+amp*x,b,row,row@np.append(U0+amp*x,b)); t=np.append((U-U0),b-k0*(k0+2)/2); t/=np.sqrt((t[:-1]@t[:-1])*w*w+(wb*t[-1])**2); print('start beta %.6f it %d %.0e'%(b,k,nd),fmt(B.info(U)),flush=True)
    m=np.append(np.full(nU,w*w),wb**2)
    for i in range(ns):
        Up,bp=U+ds*t[:-1],b+ds*t[-1]; Un,bn,nd,k,lu,sc=newton(B,Up,bp,m*t,(m*t)@np.append(Up,bp),it=9,tol=1e-9)
        if not nd<1e-6: ds/=2; print('  halved ds %.4f (|d| %.0e)'%(ds,nd),flush=True); 
        if not nd<1e-6:
            if ds<1e-4: break
            continue
        e=np.zeros(nU+1); e[-1]=1/sc[-1]; tn=sl.lu_solve(lu,e,check_finite=False); tn/=np.sqrt(m@tn**2); c=(m*t)@tn
        if c<.85 and ds>2e-3: ds/=2; print('  angle %.2f halved ds %.4f'%(c,ds),flush=True); continue
        U,b,t=Un,bn,tn; I=B.info(U); print('%3d beta %.6f db/ds %+.3f it %d'%(i,b,t[-1]*wb,k),fmt(I),'ds %.3f t %.0f'%(ds,time.time()-t0),('mu %.0e'%U[-1] if B.mul else ''),flush=True); save(tag,i,B,U,b,t)
        if k<=4 and c>.985: ds=min(1.4*ds,float(os.environ.get("DSMAX",".1")))
        if not bmin<b<bmax: print('left the interval'); break
