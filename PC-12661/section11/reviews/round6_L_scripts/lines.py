# Own test of Lemma B.3(b),(c), (B0.4), Lemma B.4 on the handle surface (f=0): all gradient lines from infinity down to Gamma
import numpy as np
from handle import *
al=0.9; H=Handle(1.0*np.exp(1j*al),0.5-0.05j,0.2,0.09,np.exp(2j*al),Md=30); H.solve()
Md=H.Md; x=H.x; co=[x[H.Mc+2*Md*j:H.Mc+2*Md*(j+1)].reshape(Md,2)@np.array([1,1j]) for j in (0,1)]; kap=x[-1]; k_=np.arange(1,Md+1)
def F(Z):
    Z=np.asarray(Z,complex); D=np.full(Z.shape,x[0]+0j)
    for j in (0,1):
        a=H.a[j]; u=1/(Z-a); v=1/(Z+np.conj(a)); t=H.rho[j]*u; ti=-H.rho[j]*v
        D+=u*np.polynomial.polynomial.polyval(t,np.r_[0,-k_*co[j]])+v*np.polynomial.polynomial.polyval(ti,np.r_[0,k_*np.conj(co[j])])
        D+=(1 if j else -1)*kap*(u-v)
    return D
assert abs(F(np.array([1.3+.4j]))-H.W(np.array([1.3+.4j]))[1]).max()<1e-10
M=1200; Zm=5.0; zh=-Zm+2*Zm*(np.arange(M)+.5)/M; s0=5.0
Z=s0+1j*zh
for _ in range(20): w,d=H.W(Z); Z=Z-(w-(s0+1j*zh))/d
print("start: max |W-target| %.1e, min |Z| %.3f"%(abs(H.W(Z)[0]-(s0+1j*zh)).max(),abs(Z).min()))
K=1500; ds=s0/K; inside=np.zeros(M); rc=1.6; cross=np.zeros(M,int); s=s0; mind=np.full(M,9.)
hmax=0
for i in range(K):
    r0=abs(Z)
    k1=1/F(Z);k2=1/F(Z-ds/2*k1);k3=1/F(Z-ds/2*k2);k4=1/F(Z-ds*k3)
    Zn=Z-ds/6*(k1+2*k2+2*k3+k4); s-=ds
    r1=abs(Zn); a=(r0<rc); b=(r1<rc); fr=np.where(a&b,1,np.where(a^b,np.abs(rc-np.minimum(r0,r1))/np.maximum(abs(r1-r0),1e-300),0)); inside+=ds*fr
    for j in (0,1):
        ins=abs(Zn-H.a[j])<H.rho[j]
        if ins.any(): Zn[ins]=H.glue(Zn[ins],j); cross[ins]+=1; 
        if j==0 and ins.any(): pass
    Z=Zn
    if i%250==249: hmax=max(hmax,np.nanmax(abs(H.W(Z)[0].real-s)))
print("at rho_bar=0: max |x| over the lines: 99.5%% quantile %.1e, max %.1e; drift of rho_bar along lines: %.1e"%(np.quantile(abs(Z.real),.995),abs(Z.real).max(),hmax))
print("lines that pass the handle once/twice/more:",[(int((cross==k).sum())) for k in (0,1,2,3)])
# (B0.4) with G=1/(2 pi rho_bar) on {r<rc}: flat area = flux formula
p=-np.pi/2+np.pi*(np.arange(4000)+.5)/4000; Zc=rc*np.exp(1j*p); w,d=H.W(Zc)
A1=np.sum(w.real*(d*Zc).real)*np.pi/4000; A2=inside.sum()*2*Zm/M
print("(B0.4): flat area of B_rc: %.6f (boundary integral), %.6f (sum over gradient lines)"%(A1,A2))
# order of the end points on Gamma: interval exchange
y=Z.imag; o=np.argsort(zh); br=[k for k in range(M-1) if abs(y[k+1]-y[k])>0.05]
print("breaks of y_end(zh) at zh ~",[round((zh[k]+zh[k+1])/2,3) for k in br]," images:",[(round(y[k],3),round(y[k+1],3)) for k in br])
# measure dm = |d_x rho_bar| dy on Gamma against d zh, and total flux
yy=np.sort(y); print("end points on Gamma cover [%.3f,%.3f], largest gap in m-measure:"%(yy[0],yy[-1]),end=" ")
g=[]; 
mid=(yy[1:]+yy[:-1])/2; dm=F(1j*mid).real*np.diff(yy); print("%.4f, smallest %.4f (line spacing %.4f)"%(dm.max(),dm.min(),2*Zm/M))
ph=2*np.pi*(np.arange(400)+.5)/400
for j in (0,1):
    c=H.a[j]+H.rho[j]*np.exp(1j*ph); per=np.sum(F(c)*1j*(c-H.a[j]))*2*np.pi/400; print("period of dZbar around dD_%d: %.6f %+.6fi"%(j+1,per.real,per.imag))
A,B=H.a[0]+H.rho[0]*np.exp(1j*2.5),None; B=H.glue(A,0); W1,W2=H.W(A)[0],H.W(B)[0]; print("other period (difference of W at glued points): %.2e %+.6fi"%((W1-W2).real,(W1-W2).imag))
