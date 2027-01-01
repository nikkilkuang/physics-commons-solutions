"""Referee: refine the m=2 double zero of mii_imag_axis.py with the exact f(s)=Gamma(1-s)U(1-s,7/2,1), i.e. for the exact M_II."""
import mpmath as mp
mp.mp.dps=40
beta=lambda s: (mp.digamma(1-s/2)-mp.digamma((1-s)/2))/2
fex=lambda s: mp.gamma(1-s)*mp.hyperu(1-s,mp.mpf(7)/2,1)
fm=fex(-mp.mpf(1)/2)
def G(s,t):
    V=mp.gamma(1-t)*mp.exp(mp.loggamma(s+t)-mp.loggamma(s))*mp.sinpi(s+t)
    return V+(mp.pi-beta(1-s)*mp.sinpi(s))/4+beta(t)*mp.sinpi(s)/4+(mp.pi*mp.rgamma(s)*mp.hyperu(1-s,mp.mpf(7)/2,1)+(fex(t)-fm)*mp.sinpi(s))/(100*(s+.5)*(t+.5))
s=mp.mpc('11990.5364986','-3.20722155912'); t=mp.mpc('0.1854263515','1.020120093')
for it in range(12):
    h=mp.mpf(10)**(-9); k=mp.mpf(10)**(-12)
    a=G(s,t); p=G(s+h,t); q=G(s-h,t); Gs=(p-q)/(2*h); Gss=(p-2*a+q)/h**2; Gt=(G(s,t+k)-G(s,t-k))/(2*k); Gst=((G(s+h,t+k)-G(s-h,t+k))-(G(s+h,t-k)-G(s-h,t-k)))/(4*h*k)
    D=Gs*Gst-Gt*Gss; ds=-(a*Gst-Gs*Gt)/D; dt=-(Gs*Gs-Gss*a)/D; s+=ds; t+=dt
    if abs(ds)<1e-12: break
print("exact M_II: t*=",mp.nstr(t,12)," s*=",mp.nstr(s,14)," |G|,|G_s|=",mp.nstr(abs(G(s,t)),2),mp.nstr(abs(Gs),2)," G_ss/2=",mp.nstr(Gss/2,5)," G_t=",mp.nstr(Gt,5))
