#!/usr/bin/env python3
"""Random scan (double precision) of the FINAL statements only, using nothing but axis data:
     up  = p R_-R_+ /(8M/3pi)             (theorem: <=1)
     lo  = c_-c_+ (8M/3pi)/(R_-R_+)       (theorem: <=1)
     fin = p c_- c_+                      (theorem: <=1)
   and of the sharper form (Theorem 1'): with D=(1-delta_-)(1-delta_+), delta_-=p_1 c_1 N_1, delta_+=p_n c_{n-1} N_n, N=sqrt(-g_tt) at the first/last node,
     lo2 = lo/D, fin2 = fin/D             (theorem: <=1; lo2=1 if there is exactly one extra node)
c_-,c_+ from the corner recursion, M from the axis solution, R_-,R_+ from the metric induced on the horizon rod (nondegenerate) or on the two axis rods next to
the horizon (degenerate), at the poles.
usage: scan.py mode seed number            number = number of random parameter sets (default 3300; about 60 s for int 3300, long 1800, real 3400, deg 2100)
  mode = int   integer rod vectors, 0-3 axis rods on each side of the horizon      long  4-7 finite axis rods
         real  real rod vectors, adjacent determinants not +-1 (orbifold/ALE data) deg   degenerate horizon, integer rod vectors, 0-2 axis rods on each side
The solver accepts a solution if the residues of all f_j have the correct signs.  In addition it is counted here for how many of these mu^2>0 fails (for a degenerate
horizon also: N_-,N_+>0 fails); such a solution would not be a black hole (Suppl. Lemma 1).  The number is printed; it is 0 in all runs."""
import sys,numpy as np
from axis_solver import solve,solve_degenerate,build,product,chains
from degenerate_cones import cones_degenerate
Cm=np.diag([-1.,1.,-1.])
def chain(k,j,eta,vec,z,bL):
    """T_j(k)=X_0(z_1)^{-1}R_1...R_{j-1}"""
    xL=2*(k-z[0]); M=np.array([[-1,0,bL[0]/xL],[0,-1,bL[1]/xL],[0,0,1/xL]],complex)
    for m in range(j-1): M=M@(np.eye(3)+np.outer(eta[m],vec[m])/(2*(k-z[m+1])))
    return M
def pole_value(j,v,u,z0,order,data,dist,both=False):
    """g(u,u) at the end point z0 of rod j (rod vector v).  With W=T^{-1}F_0T^{-T} the metric on the rod is g(u,u)=[W(u,v)^2-W(u,u)W(v,v)]/W(v,v).
    Numerator and denominator are rational in k with poles only at the nodes, and both have leading order (k-z0)^order at z0; hence the limit is the ratio of two
    Laurent coefficients (contour sums of radius .3*distance to the next node: no cancellation, no spurious poles)."""
    eta,vec,z,bL=data; M=48; num=den=0
    for q in np.exp(2j*np.pi*(np.arange(M)+.5)/M):
        k=z0+.3*dist*q; F=-Cm@product(complex(k),eta,vec,z)@Cm
        if j>0: T=np.linalg.inv(chain(k,j,eta,vec,z,bL)); F=T@F@T.T
        w=(.3*dist*q)**(-order); den+=(v@F@v)*w; num+=((u@F@v)**2-(u@F@u)*(v@F@v))*w
    return ((num/den).real,den.real) if both else (num/den).real      # den>0 <=> leading coefficient of f_j at z0 positive (for the double pole at a degenerate horizon: N_->0, N_+>0)
def dual(v):                                  # v=(0,v1,v2) -> u=(0,u1,u2) with det(v,u)=1
    n=v[1]**2+v[2]**2; return np.array([0,-v[2]/n,v[1]/n])
def run(mode,seed,number):
    rng=np.random.default_rng(seed); N=rej=nv=neg=0; idn=0.; mx=dict(up=(0,),lo=(0,),fin=(0,),lo2=(0,),fin2=(0,)); one=0.; minmu=9.; pc={}
    for _ in range(number):
        if mode=='long': tot=int(rng.integers(4,8)); nl=int(rng.integers(0,tot+1)); nr=tot-nl
        elif mode=='deg': nl=int(rng.integers(0,3)); nr=int(rng.integers(0,3))
        else: nl=int(rng.integers(0,4)); nr=int(rng.integers(0,4))
        if mode=='deg' and nl+nr==0: continue             # extremal Myers-Perry: see check_exact_metrics.py
        if mode=='real': bs=rng.uniform(-2.5,2.5,nl); as_=rng.uniform(-2.5,2.5,nr)
        else: bs=rng.integers(-3,4,nl).astype(float); as_=rng.integers(-3,4,nr).astype(float)
        w=.8 if mode!='long' else .5; l=10**rng.uniform(-w,w,nl+nr+1); amp=10**rng.uniform(-1,1.1); th=rng.uniform(0,2*np.pi); chi=amp*np.array([np.cos(th),np.sin(th)]); V=None
        if mode=='real' and nl+nr>0: V=chains(bs,as_,1.0); V=V*np.exp(rng.uniform(-.5,.5,(len(V),1)))+rng.normal(0,.15,V.shape)
        try:
            r=solve_degenerate(bs,as_,l,chi) if mode=='deg' else solve(bs,as_,l,chi,V)
            if r is None or (mode!='deg' and not r['ok']): rej+=1; continue
            h=r['hor']+1; x=r['x']; z=r['z']; l=r['l']; n=len(z); eta,vec=build(x,l,chi,r['V'],r['hor']); S=sum(.5*np.outer(eta[j],vec[j]) for j in range(n-1)); data=(eta,vec,z,(2*S[0,2],2*S[1,2]))
            allv=[np.array([0,0,1.])]+[vec[j] for j in range(n-1)]+[np.array([0,1.,0])]; vm,vp=allv[h-1],allv[h+1]; p=abs(vm[1]*vp[2]-vm[2]*vp[1]); mu2=l[h-1]+.5*x[:2]@chi; xi=np.array([1,x[0],x[1]])
            dist=lambda i: min([abs(z[m]-z[i]) for m in range(n) if z[m]!=z[i]])
            if mode!='deg':
                if abs(r['lc'][n])>1e-5: rej+=1; continue              # closure c_n=1 not reached: solution not accurate enough
                Rm2=pole_value(h,xi,dual(vm),z[h-1],1,data,dist(h-1)); Rp2=pole_value(h,xi,dual(vp),z[h],-1,data,dist(h)); c=np.exp(.5*r['lc']); ka=1/c[h]; cc=c[h-1]*c[h+1]; c1,cn=c[1],c[n-1]
                A,B=1/(4*abs(r['res'][h,1])),1/(4*abs(r['res'][h,0])); idn=max(idn,abs(np.sqrt(abs(Rm2))/(2*B*ka*c[h-1])-1),abs(np.sqrt(abs(Rp2))/(2*A*ka*c[h+1])-1))
            else:
                cm,cp,ok,clean,c1,cn=cones_degenerate(r,True)
                if not ok or not clean: rej+=1; continue
                Rm2,Nm=pole_value(h-1,vm,dual(vm),z[h-1],-2,data,dist(h-1),True); Rp2,Np=pole_value(h+1,vp,dual(vp),z[h],0,data,dist(h),True); cc=cm*cp
            D=1.; Dt=np.array([1.,0,0]); dz=lambda a,b:abs(a[1]*b[2]-a[2]*b[1])
            if h>1: N2=-pole_value(0,allv[0],Dt,z[0],-1,data,dist(0)); D*=1-dz(allv[0],allv[1])*c1*np.sqrt(N2)
            if h<n-1: N2=-pole_value(n,allv[n],Dt,z[n-1],1,data,dist(n-1)); D*=1-dz(allv[n-1],allv[n])*cn*np.sqrt(N2)
        except (np.linalg.LinAlgError,ZeroDivisionError,FloatingPointError): rej+=1; continue
        if not(Rm2>0 and Rp2>0): rej+=1; continue
        RR=np.sqrt(Rm2*Rp2); N+=1; neg+=not mu2>0 or (mode=='deg' and not(Nm>0 and Np>0)); minmu=min(minmu,.5*x[:2]@chi/mu2); q=dict(up=p*RR/(2*mu2),lo=cc*2*mu2/RR,fin=p*cc); q.update(lo2=q['lo']/D,fin2=q['fin']/D); tr=nl+nr==0
        if not D>0: q['lo2']=q['fin2']=9.
        if nl+nr==1: one=max(one,abs(q['lo2']-1))
        if tr and max(abs(q['up']-1),abs(q['lo']-1))>1e-6: print('Myers-Perry not saturated?',q,l,chi,flush=True)
        for k in q:
            if q[k]>mx[k][0] and not tr: mx[k]=(float(q[k]),[round(float(b),3) for b in bs],[round(float(b),3) for b in as_])
        if max(q.values())>1+1e-6:
            nv+=1
            if nv<4: print('VIOLATION',mode,q,list(bs),list(as_),list(l),list(chi),flush=True)
        if mode!='real' and not tr: P=int(round(p)); pc[P]=max(pc.get(P,0),float(q['fin']))
    print('%s seed %d: %d solutions, %d rejected, %d violations, mu^2>0 fails for %d; max without Myers-Perry: up %.6f %s  lo %.6f %s  fin %.6f %s; min (Om.chi/2)/mu^2 = %.1e'%(mode,seed,N,rej,nv,neg,mx['up'][0],mx['up'][1:],mx['lo'][0],mx['lo'][1:],mx['fin'][0],mx['fin'][1:],minmu))
    print('   sharper form: max lo2 %.9f  max fin2 %.6f %s; exactly one extra node: |lo2-1| <= %.1e'%(mx['lo2'][0],mx['fin2'][0],mx['fin2'][1:],one))
    if mode!='deg': print('   identity R_-=2B kappa c_-, R_+=2A kappa c_+ holds to %.1e'%idn)
    if pc: print('   max p c_-c_+ by p:',{k:round(pc[k],5) for k in sorted(pc)[:12]})
if __name__=='__main__': np.seterr(all='ignore'); run(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]) if len(sys.argv)>3 else 3300)
