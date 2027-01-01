"""Own thin-Saturn code (test string around Kerr-AdS5, leading order) and an adversarial search over a much larger box than scan_thin_saturn.py, with chi and the sign of the S^2 spin free.
usage: r3_06_saturn.py seed eps [chi0]"""
import numpy as np, sys
sys.path.insert(0,'reviews/review3_scripts/code_snapshot'); from gg_entropy import sstar_d
np.seterr(all='ignore'); pi=np.pi
def saturn(lr,sa,la,sb,lb,ly,eps,ch,s2):
    """returns list over roots: dict of arrays. a=sa(1-10^la), b=sb(1-10^lb), x=r+^2(1+10^ly)"""
    r=10**lr; ea,eb=10**la,10**lb; a=sa*(1-ea); b=1-eb; Xa,Xb=ea*(2-ea),eb*(2-eb); y0=r*r; dy=y0*10**ly; x=y0+dy
    m=(y0+a*a)*(y0+b*b)*(1+y0)/(2*y0); one_m_a=np.where(sa>0,ea,2-ea); one_p_a=np.where(sa>0,2-ea,ea)
    A0=(x+a*a)/Xa; C=2*m/(Xa**2*(x+b*b)); B0=b*b*(y0+a*a)*(1+y0)/y0; q=x+1+a*a+y0-B0/(x+b*b); qx=1+B0/(x+b*b)**2; P=dy*q/Xa**2; ell=1/dy+qx/q
    # N(w)=1-w(2+w)A0-C(1-a-a w)^2 ; ell*N+N'=0, N'=-w(2+w)/Xa + C(1-a-aw)^2/(x+b^2)
    k=1/(x+b*b); c2=-ell*A0-1/Xa-(ell-k)*C*a*a; c1=2*(-ell*A0-1/Xa+(ell-k)*C*a*one_m_a); c0=ell-(ell-k)*C*one_m_a**2
    # c2 w^2+c1 w+c0=0
    D=c1*c1-4*c2*c0; sq=np.sqrt(np.maximum(D,0)); qq=-(c1+np.where(c1>=0,1,-1)*sq)/2; out=[]
    dc=pi*m*(3+np.abs(a)+b-np.abs(a)*b)/(4*Xa*Xb*(2-ea)*(2-eb)); J1c=pi*a*m/(2*Xa**2*Xb); J2c=sb*pi*b*m/(2*Xa*Xb**2); Sc=pi**2*(y0+a*a)*(y0+b*b)/(2*r*Xa*Xb); Tc=(r*(1+y0)*(1/(y0+a*a)+1/(y0+b*b))-1/r)/(2*pi)
    for w in (qq/c2,c0/qq):
        z=one_m_a-a*w; N=1-w*(2+w)*A0-C*z*z; Kp=(1+w)*A0-a*C*z      # K.d_phi = Omega*A0 - a C (1-a Omega)
        ok=(D>0)&(q>0)&(N>0)&(1+w>0)&(Tc>0)&np.isfinite(w)
        gpp=A0+a*a*C; R=np.sqrt(gpp); lim=np.minimum(np.minimum(R/np.sqrt(1+R*R),1),dy/(np.sqrt(x)+r)/np.sqrt(1+x)); r0=eps*lim; mu=r0/2; sP=np.sqrt(P); sN=np.sqrt(N)
        F=pi*sP*mu*sN*0+pi*sP*mu; Sr=8*pi**2*sP*mu**2/sN*(1+np.sqrt(1-ch**2))/2; Jr=pi*sP*mu*Kp/N; J2r=s2*2*pi*sP*mu**2*ch/sN; Tr=sN/(4*pi*r0)
        mis=lambda p,q:np.where(p*q<0,2*np.minimum(abs(p),abs(q)),0)
        dr=2*F+w*Jr+np.where(Jr<0,2*Jr,0)-abs(J2r); d=dc+dr+mis(J1c,Jr)+mis(J2c,J2r)
        out.append(dict(ok=ok&(d>0),w=w,N=N,Sc=Sc,Sr=Sr,d=d,J1=J1c+Jr,J2=J2c+J2r,Jr=Jr,Mr=2*F+(1+w)*Jr,Tc=Tc,Tr=Tr,x=x,r0=r0,a=a,b=b*sb,r=r,O1c=a*(1+y0)/(y0+a*a),dc=dc,dr=dr))
    return out
def gain(P,sa,sb,s2,eps,chi0=None):
    n=len(P); g=np.full(n,1e9); 
    for o in saturn(P[:,0],sa,P[:,1],sb,P[:,2],P[:,3],eps,(P[:,4] if chi0 is None else np.full(n,chi0)),s2):
        i=np.where(o['ok'])[0]
        if len(i)==0: continue
        st=sstar_d(o['d'][i],o['J1'][i],o['J2'][i]); v=(st-o['Sc'][i]-o['Sr'][i])/o['Sr'][i]; v=np.where(np.isfinite(v),v,1e9); g[i]=np.minimum(g[i],v)
    return g
LO=np.array([-6,-9,-9,-4,0.]); HI=np.array([5,0,0,13,1.])
def de(seed,eps,chi0=None,ngen=60,n=160):
    rng=np.random.default_rng(seed); best=(1e9,)
    sa,sb,s2=[rng.choice([-1,1]) for _ in range(3)]
    P=rng.uniform(LO,HI,(n,5)); P[:n//4,1]=0; P[n//4:n//2,2]=0; v=gain(P,sa,sb,s2,eps,chi0)
    for _ in range(ngen):
        i,j,k=[rng.permutation(n) for _ in range(3)]; Q=np.where(rng.uniform(size=(n,5))<.8,.5*P[v.argmin()]+.5*P[i]+.7*(P[j]-P[k]),P); Q=np.clip(Q,LO,HI); u=gain(Q,sa,sb,s2,eps,chi0); t=u<v; P[t]=Q[t]; v[t]=u[t]
    t=v.argmin(); return v[t],(sa,sb,s2),P[t]
if __name__=='__main__':
    import time; t0=time.time(); s0=int(sys.argv[1]); eps=float(sys.argv[2]); chi0=float(sys.argv[3]) if len(sys.argv)>3 else None; tl=float(sys.argv[4]) if len(sys.argv)>4 else 100
    best=(1e9,)
    for s in range(1000):
        r=de(1000*s0+s,eps,chi0); 
        if r[0]<best[0]: best=r; print('eps=%.3g chi0=%s: gain %.5f signs %s lr=%.3f l(1-|a|)=%.3f l(1-b)=%.3f ly=%.3f chi=%.3f  [%ds]'%(eps,chi0,r[0],r[1],*r[2],time.time()-t0),flush=True)
        if time.time()-t0>tl: break
    print('restarts',s+1)
