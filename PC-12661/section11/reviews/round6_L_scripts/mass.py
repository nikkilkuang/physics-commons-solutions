# Own test of (2.8) with (11.4) on a surface with a handle (genus 1, no Sigma), f=0: metric flat outside a compact set, so m=0:
#    2 pi int rho_bar (-Lap log q - 2 Lap b/b) + 4 pi int rho_bar |grad log(rho_bar/b)|^2 + 8 pi^2 sum k_i rho_bar(x_i) = 0
import numpy as np
from handle import Handle, roots
a1,a2,rh=0.9+0.8j,0.95-0.75j,0.3; H=Handle(a1,a2,rh,rh,np.exp(0.7j),Md=26); H.solve(); b0=.9
A=np.array([a1,a2])
def bump(t):                     # smooth 1 -> 0 on [t0,t1], with two derivatives
    t0,t1=1.12,1.95; x=np.clip((t-t0)/(t1-t0),1e-9,1-1e-9)
    e=lambda y:np.exp(-1/y); f,g=e(1-x),e(x); s=f+g; v=f/s
    u=1/(1-x)**2+1/x**2; du=2/(1-x)**3-2/x**3
    v1=-v*(1-v)*u; v2=-(v1*(1-2*v)*u+v*(1-v)*du); L=t1-t0
    v=np.where(t<=t0,1.,np.where(t>=t1,0.,v)); ins=(t>t0)&(t<t1)
    return v,np.where(ins,v1/L,0),np.where(ins,v2/L**2,0)
def geom(Z):                     # b, b_x, b_y, Lap b, Lap log q
    x=Z.real; b=x.copy(); bx=np.ones_like(x); by=np.zeros_like(x); Lb=np.zeros_like(x); Lq=np.zeros_like(x)
    for a in A:
        d=Z-a; r=np.abs(d); c,c1,c2=bump(r/rh); c1=c1/rh; c2=c2/rh**2; cx=c1*d.real/r; cy=c1*d.imag/r; Lc=c2+c1/r
        b=b+c*(b0-x); bx=bx-c+cx*(b0-x); by=by+cy*(b0-x); Lb=Lb+Lc*(b0-x)-2*cx
        h=rh**2/r**2; hr=-2*h/r; hrr=6*h/r**2; q=1+c*(h-1); qr=c1*(h-1)+c*hr; qrr=c2*(h-1)+2*c1*hr+c*hrr
        Lq=Lq+(qrr+qr/r)/q-(qr/q)**2
    return b,bx,by,Lb,Lq
def dens(Z):
    W,D=H.W(Z); rho=W.real; gx,gy=D.real,-D.imag; b,bx,by,Lb,Lq=geom(Z)
    IR=2*np.pi*rho*(-Lq-2*Lb/b); IU=4*np.pi*rho*((gx/rho-bx/b)**2+(gy/rho-by/b)**2); return IR,IU
def gl(a,b,n): x,w=np.polynomial.legendre.leggauss(n); return .5*(b-a)*x+.5*(a+b),.5*(b-a)*w
def pou(Z):
    return [bump(np.abs(Z-a)/rh)[0] for a in A]
def total(nr,nph,k):
    S=np.zeros(2)
    for j,a in enumerate(A):      # polar grids around the glued discs
        r,w=gl(rh,1.95*rh,nr); p=2*np.pi*(np.arange(nph)+.5)/nph
        Z=a+r[:,None]*np.exp(1j*p)[None]; W_=pou(Z)[j]*(w*r)[:,None]*2*np.pi/nph
        for i,I in enumerate(dens(Z.ravel())): S[i]+=np.sum(I.reshape(Z.shape)*W_)
    p,wp=[],[]
    for u in range(k):
        x,w=gl(-np.pi/2+np.pi*u/k,-np.pi/2+np.pi*(u+1)/k,12); p.append(x); wp.append(w)
    p=np.concatenate(p); wp=np.concatenate(wp)
    ed=np.r_[np.linspace(0,3,3*k//2+1)]
    segs=[gl(ed[i],ed[i+1],10)+(0,) for i in range(len(ed)-1)]+[gl(1e-9,1/3.,24)+(1,)]
    for x,w,inv in segs:
        r=1/x if inv else x; w=w/x**2 if inv else w
        Z=(r[:,None]*np.exp(1j*p)[None]); W_=(1-sum(pou(Z)))*(w*r)[:,None]*wp[None]
        z=Z.ravel(); ok=(W_.ravel()>1e-14)&np.all([np.abs(z-a)>rh*1.0 for a in A],0)
        I=dens(z[ok]); 
        for i in range(2): S[i]+=np.sum(I[i]*W_.ravel()[ok])
    return S
rt=roots(H,rmax=1.9,n=2500); rt=[z for z in rt]; P2=8*np.pi**2*sum(H.W(z)[0].real for z in rt)
print("residual %.1e; critical points"%H.res,[complex(np.round(z,5)) for z in rt],"2P = %.6f"%P2)
if __name__=="__main__":
    for nr,nph,k in ((60,240,24),(90,320,36)):
        S=total(nr,nph,k); print("I_R %.6f  I_U %.6f  2P %.6f  sum (=16 pi m=0): %.2e"%(S[0],S[1],P2,S.sum()+P2),flush=True)
