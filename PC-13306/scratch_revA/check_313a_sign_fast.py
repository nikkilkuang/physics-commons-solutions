import numpy as np, functools
print=functools.partial(print,flush=True)
from check_313 import Data,panels,sg,p1,gl,gw,r
al_list=(0.02,0.1,1/6)
# (3.13a): k_ik^j(X') = 1_J int psi'(X) K(X-X',F_i(X)-F_k(X')) dX  vs  int psi'(X) K_ik(X-X') dX ; L^2(R) distance
def knum(D,i,k,Xp,limit):
    # graded in X around X' if X' in [-1.5,1.5], otherwise plain Gauss
    al=D.al; d=D.d
    if abs(Xp)<1.5:
        q=.4; n=int(np.ceil(np.log(1e-14)/np.log(q)))
        t=np.concatenate(([0.],q**np.arange(n,-1,-1.)))
        e=[]
        for sgn in (1,-1):
            L=(1-Xp) if sgn>0 else (1+Xp)
            if L<=0: continue
            lo=max(0.,-(1+Xp)) if sgn>0 else max(0.,Xp-1)
            ee=np.unique(np.clip(L*t,lo,L)); s,w=panels(ee); e.append((sgn*s,w))
        s=np.concatenate([a for a,_ in e]); w=np.concatenate([b for _,b in e]); X=Xp+s
    else:
        x,w=np.polynomial.legendre.leggauss(60); X=x; s=X-Xp
    if limit: Y=0. if i==k else 1.; return np.sum(w*p1(X)*((s*s+Y*Y)**(-al)-(Xp*Xp+Y*Y+(1e-300))**(-al)*(abs(Xp)>1.5)))
    fi,fip=D.f(i,d*X); fk,fkp=D.f(k,np.array(d*Xp)); Dik=(fi-fk)/d
    if i==k: Dik=np.where(np.abs(s)<1e-6,fkp*s,Dik)
    # subtract the value at X=0 (allowed since int psi'=0) to avoid cancellation in the far field
    f0=D.f(i,np.array(0.))[0]; D0=(f0-fk)/d
    ref=(Xp*Xp+D0*D0)**(-al) if abs(Xp)>1.5 else 0.
    return np.sum(w*p1(X)*((s*s+Dik**2)**(-al)-ref))
if __name__=="__main__":
    print("(3.13a) L^2 distance over J, plus tail of k_ik outside J")
    for al in al_list:
        for c in (1e-2,1e-4,1e-6):
            D=Data(al,(1.3,.6),c); R=(r-c)/D.d; R2=(r+c)/D.d
            e=np.unique(np.concatenate((np.linspace(0,1.5,4),3*4.0**np.arange(0,60)))); 
            out=[]
            for i in (0,1):
                for k in (0,1):
                    tot=0
                    for sgn,RR in ((1,R),(-1,R2)):
                        ee=np.append(e[e<RR],RR); X,W=panels(ee); tot+=np.sum(W*np.array([(knum(D,i,k,sgn*x,False)-knum(D,i,k,sgn*x,True))**2 for x in X[::1]]))
                    out.append(np.sqrt(tot))
            print(f"  al={al:.3f} delta={D.d:.2e}  |k_ik^j-k_ik|_L2 = "+" ".join(f"{o:.2e}" for o in out)+f"   (tail outside J ~ delta^(1/2+2al) = {D.d**(.5+2*al):.1e})")
    print("sign of (1.1'): disc of radius 1, theta=1, c_alpha=1, point (1.3,0): u_2 from (1.5) and from +oint K dz")
    for al in al_list:
        n=4000; ph=2*np.pi*(np.arange(n)+.5)/n; x,w=np.polynomial.legendre.leggauss(60); rr=(x+1)/2; w=w/2
        Rg,Ph=np.meshgrid(rr,ph,indexing='ij'); y1=Rg*np.cos(Ph); y2=Rg*np.sin(Ph); d1=1.3-y1; r2=d1**2+y2**2
        area=np.sum(w[:,None]*Rg*d1/r2**(1+al))*2*np.pi/n
        cont=np.sum(1/(2*al)*((1.3-np.cos(ph))**2+np.sin(ph)**2)**(-al)*np.cos(ph))*2*np.pi/n
        print(f"  al={al:.3f}: (1.5) {area:+.10f}   +oint {cont:+.10f}")
