"""Evaluation of M_II of solution.md:
 M_II=(s+1/2)(t+1/2)[V+lam(beta(s)+beta(t))]+delta[f(s)+f(t)-f(-1/2)],  lam=1/4, delta=1/100,
 V=Gamma(1-s)Gamma(1-t)/Gamma(1-s-t), beta(s)=int_0^1 z^{-s}/(1+z)dz=[psi(1-s/2)-psi(1/2-s/2)]/2,
 f(s)=int_0^1 z^{-s}(1-z)^{-7/2}exp(-z/(1-z))dz=Gamma(1-s)U(1-s,7/2,1);   N_II=M_II/(Gamma(1-s)Gamma(1-t)) is entire.
Reference values: mpmath. Fast values (vectorised in s): formulas (3.4), (3.5) of the text."""
import numpy as np, mpmath as mp
from scipy.special import loggamma,digamma
LAM=0.25; DELTA=0.01; PI=np.pi
# ---------- reference (mpmath) ----------
def beta_ref(s): s=mp.mpc(s); return (mp.digamma(1-s/2)-mp.digamma((1-s)/2))/2
def f_ref(s): s=mp.mpc(s); return mp.gamma(1-s)*mp.hyperu(1-s,mp.mpf(7)/2,1)
def M_ref(s,t):
    s=mp.mpc(s); t=mp.mpc(t); h=mp.mpf(1)/2
    return (s+h)*(t+h)*(mp.gamma(1-s)*mp.gamma(1-t)*mp.rgamma(1-s-t)+(beta_ref(s)+beta_ref(t))/4)+(f_ref(s)+f_ref(t)-f_ref(-h))/100
def N_ref(s,t,dps=30):
    with mp.workdps(dps): return M_ref(s,t)*mp.rgamma(1-mp.mpc(s))*mp.rgamma(1-mp.mpc(t))
# ---------- fast ----------
_CH=20000
_y=np.linspace(-80,6,861); _X=np.exp(_y); _lz=_y-np.log1p(_X); _k=np.exp(1.5*np.log1p(_X)-_X+_y)*(_y[1]-_y[0])
def f_left(s):
    """f(s), Re s<=0.6: trapezoidal rule after z=x/(1+x), x=e^y"""
    s=np.asarray(s,complex); sh=s.shape; s=s.ravel(); out=np.empty(s.shape,complex)
    for i in range(0,len(s),_CH): out[i:i+_CH]=np.exp(-np.outer(s[i:i+_CH],_lz))@_k
    return out.reshape(sh)
def f_any(s):
    """f(s) for all s: f_left and the recurrence s f(s+1)=(2s+1/2)f(s)-(s+3/2)f(s-1)"""
    s=np.asarray(s,complex); m=np.maximum(np.ceil(s.real-0.5),0).astype(int); b=s-m; f0=f_left(b-1); f1=f_left(b); out=np.where(m==0,f1,0)
    for k in range(1,(m.max() if m.size else 0)+1):
        c=b+k-1; f0,f1=f1,((2*c+0.5)*f1-(c+1.5)*f0)/c; out=np.where(m==k,f1,out)
    return out
def f_left_grid(x,y): return (np.exp(-1j*np.outer(y,_lz))*_k)@np.exp(-np.outer(_lz,x))
def f_grid(x,y):
    """f on the grid s=x_j+i y_i (array [i,j])"""
    m=np.maximum(np.ceil(x-0.5),0).astype(int); b=x-m; out=np.empty((len(y),len(x)),complex)
    f0,f1=f_left_grid(b-1,y),f_left_grid(b,y); out[:,m==0]=f1[:,m==0]
    for k in range(1,m.max()+1):
        c=b[None,:]+1j*y[:,None]+k-1; f0,f1=f1,((2*c+0.5)*f1-(c+1.5)*f0)/c; out[:,m==k]=f1[:,m==k]
    return out
FH=float(f_ref(-0.5).real)
def beta(s): s=np.asarray(s,complex); return 0.5*(digamma(1-s/2)-digamma(0.5-s/2))
def beta1(t): t=np.asarray(t,complex); return 0.5*(digamma((1+t)/2)-digamma(t/2))          # beta(1-t)
def sinf(t):
    """sin(pi t) f(t), scalar (removable singularity at integers avoided by a shift of 1e-7)"""
    t=mp.mpc(t)
    if abs(t-mp.nint(t.real))<1e-8: t+=1e-7
    return complex(mp.sinpi(t)*f_ref(t))
def r_(s,t,sft,fs=None):
    """r(s,t) of Section 3.4, Re s<=0.6, times (s+1/2) in the second term is NOT included: returns (r0, p*(s+1/2))"""
    st=np.sin(PI*t); fs=f_left(s) if fs is None else fs
    return st/PI*(beta(s)-beta1(t)),DELTA/(LAM*PI)*(st*(fs-FH)+sft)/(t+0.5)
def F_left(s,t,sft,fs=None):
    """(s+1/2)[G/lam+1+r]=N_II Gamma(1-s)/(lam (t+1/2)Gamma(t)), Re s<=0.6: zeros = zeros of N_II"""
    s=np.asarray(s,complex); w=s+t; lg=loggamma(1-s)-loggamma(t)-np.log(LAM); ref=w.real>0.5
    g=np.where(ref,np.exp(lg+loggamma(np.where(ref,w,1)))*np.sin(PI*w)/PI,np.exp(lg-loggamma(np.where(ref,1,1-w))))
    r0,p=r_(s,t,sft,fs); return (s+0.5)*(g+1+r0)+p
def F_right(s,t,sft,fs=None):
    """pi N_II/(Gamma(w)(s+1/2)(t+1/2)), Re s>=0.4"""
    s=np.asarray(s,complex); w=s+t; B=np.exp(loggamma(s)+loggamma(t)-loggamma(w)); so=np.where(np.abs(s-np.rint(s.real))<1e-9,s+1e-9,s) if fs is None else s
    ss,st=np.sin(PI*so),np.sin(PI*t); fs=f_any(so) if fs is None else fs
    c=LAM*(st*(PI-ss*beta1(so))+ss*(PI-st*beta1(t)))+DELTA*ss*(st*(fs-FH)+sft)/((s+0.5)*(t+0.5)); return np.sin(PI*w)+B/PI*c
