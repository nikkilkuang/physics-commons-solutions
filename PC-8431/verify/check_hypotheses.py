#!/usr/bin/env python3
"""Which hypotheses does the proof of Theorem A use?  Test with solutions of the algebraic equations that need not be physical.
The proof (solution.md, sections 4-6) uses of a solution only: the product formula (3) with F_0 symmetric, the signs of the residues (10), the relation (2)
that defines the cone factors c_j, and mu^2>0 (Fact 3).  Physical solutions are reached by continuation from the static ones (axis_solver.py); here Newton's method is
started at RANDOM points instead, so that all branches of the equations 'F_0 symmetric' are found, also those that are not black holes (g not positive on the axis,...).
  part 1  random search (double precision): among the branches with the correct signs the bounds of Theorems A and B must hold whenever mu^2>0.
          Branches with mu^2<=0 and branches with wrong signs are counted as a control: there the bounds are not expected.
  part 2  two branches with correct signs and mu^2<0, 100 digits: all identities of the proof hold, but W is not Euclidean and p c_-c_+ >1.  So Fact 3 cannot be dropped.
          (i)  g(u,u)<0 on an axis rod for the axial Killing field u that does not vanish there (closed timelike curves).
          (ii) lambda_ij=g(m_i,m_j) is positive along the whole axis and f_j has the correct sign everywhere on every rod; but det(lambda)<0 at points off the axis.  So mu^2>0
               cannot be read off from the positivity of the axis data. (Example found by the reviewer of an earlier version.)  The metric off the axis is computed as in check_full_metric.py.
usage: check_hypotheses.py [seed] [number of starting points]        defaults 1 12000   (about 45 s)"""
import sys
import numpy as np, mpmath as mp
from axis_solver import newton, chains, cones, signs_ok
from verify_highprec import Sol, laurent, rank1, adjinv, dot, mul, q, outer
from check_full_metric import Metric
def search(seed,number,ring):
    """ring=False: random integer rod vectors, test of Theorem A.  ring=True: v_+ is set to v_- (so p=0), at least two finite axis rods, test of Theorem B."""
    rng=np.random.default_rng(1000*ring+seed); N=0; cnt={k:[0,0] for k in ('good','mass','signs')}; mx=0.
    det=lambda a,b: abs(a[0]*b[1]-a[1]*b[0])
    for _ in range(number):
        nl,nr=([(0,2),(1,1),(2,0),(1,2),(2,1),(2,2)] if ring else [(0,1),(1,0),(0,2),(1,1),(2,0),(1,2),(2,1),(2,2)])[int(rng.integers(0,6 if ring else 8))]     # number of finite axis rods left and right of the horizon
        bs=rng.integers(-3,4,nl).astype(float); as_=rng.integers(-3,4,nr).astype(float); l=10**rng.uniform(-1,1,nl+nr+1); amp=10**rng.uniform(-1,1.2); th=rng.uniform(0,2*np.pi); chi=amp*np.array([np.cos(th),np.sin(th)])
        V=chains(bs,as_,1.); x0=rng.normal(0,1,2+2*(nl+nr))*10**rng.uniform(-1,.7)
        if ring:
            if nr: V[nl+1]=V[nl-1] if nl else [0.,1.]
            else: V[nl-1]=[1.,0.]
        allv=[np.array([0,1.])]+[V[i] for i in range(nl+nr+1)]+[np.array([1.,0])]; n=nl+nr+2; h=nl+1                                                        # rod vectors v_0..v_n, horizon rod h
        if min(det(allv[i],allv[i+1]) for i in range(n) if i not in (h-1,h))<.5: continue                                                                 # neighbouring axis rods must be independent
        try: x,nrm,it,ok=newton(x0,l,chi,V,nl,1e-11,60)
        except Exception: continue
        if not ok or nrm>1e-9 or np.abs(x).max()>1e3: continue
        try: res,lc,z=cones(x,l,chi,V,nl)
        except Exception: continue
        rs=abs(np.concatenate([res[1:,0],res[:-1,1]]))
        if not np.isfinite(rs).all() or rs.min()<1e-9 or rs.max()>1e7 or not np.isfinite(lc).all() or abs(lc[n])>1e-5: continue                          # closure c_n=1: accuracy
        N+=1; D=lambda i,k: det(allv[i],allv[k])*np.exp(.5*(lc[i]+lc[k])); mu2=l[nl]+.5*x[:2]@chi
        val=min(([D(h-2,h+1)] if nl else [])+([D(h-1,h+2)] if nr else [])) if ring else D(h-1,h+1); k='signs' if not signs_ok(res,nl) else 'mass' if mu2<=0 else 'good'; cnt[k][0]+=1; cnt[k][1]+=val>1+1e-6
        if k=='good': mx=max(mx,val)
    what='min(|det(v\'_-,v_+)|c\'_-c_+, |det(v_-,v\'_+)|c_-c\'_+)' if ring else 'p c_-c_+'
    print('part 1, seed %d, %s: %d solutions of the algebraic equations from %d random starting points'%(seed,'Theorem B (p=0, at least two finite axis rods)' if ring else 'Theorem A',N,number))
    print('   correct signs and mu^2>0:  %5d, of these with %s>1: %d%s, largest value %.4f'%(cnt['good'][0],what,cnt['good'][1],' (VIOLATION)' if cnt['good'][1] else '',mx))
    print('   correct signs and mu^2<=0: %5d, of these >1: %d'%tuple(cnt['mass'])); print('   wrong signs:               %5d, of these >1: %d'%tuple(cnt['signs'])); return cnt['good'][1]
EXAMPLES=[([1.,2.],['0.12','0.12'],['15','-5'],[-0.46,-0.106,-2.65,-0.54]), ([1.,1.],['0.29','0.1256'],['-1.828','1.6182'],[1.78346,.884625,2.30918,.071356])]
def example(which):
    """rods m_2 | v_- | H | m_1; EXAMPLES: v_-, lengths, angular momenta, starting point"""
    v,l,chi,x=EXAMPLES[which]; mp.mp.dps=100; s=Sol(x,l,chi,[v,[0.,0.]],1); r=s.refine(40); n,h,z=s.n,s.hor,s.z; F0=s.F0; G0=lambda k:adjinv(F0(k)); TOL=mp.mpf(10)**(-50)
    mu2=s.l[h]+(s.Om[0]*s.chi[0]+s.Om[1]*s.chi[1])/2; rad=min(s.l)/20; S,T,sg,sp,ka={},{},{},{},{}
    for i in range(n):
        lf=laurent(F0,z[i],rad,(-1,0)); lg=laurent(G0,z[i],rad,(-1,)); sg[i],S[i],_=rank1(lf[-1]); a,T[i],_=rank1(lg[-1]); sp[i]=-a; w=mul(lf[0],T[i]); m=max(range(3),key=lambda t:abs(S[i][t])); ka[i]=w[m]/S[i][m]
    Tm={(i,j):(sg[i]*ka[i] if i==j else dot(S[i],T[j])/(z[i]-z[j])) for i in range(n) for j in range(n)}; ip=lambda x,y: mp.fsum(sg[i]*x[i]*y[i] for i in range(n)); vT=lambda j:[Tm[i,j] for i in range(n)]; sh=[S[i][0] for i in range(n)]; sc=[S[i][2] for i in range(n)]
    err=max([abs(r),abs(ip(sh,sh)-mu2),abs(ip(sc,sc)+mp.mpf(1)/2),abs(ip(sh,sc))]+[abs(ip(vT(a),vT(b))-(sp[a] if a==b else 0)-2*T[a][1]*T[b][1]) for a in range(n) for b in range(n)])
    signs=[int(sg[i]) for i in range(n)],[int(sp[i]) for i in range(n)]; good=signs==([-1,-1,1],[-1,1,-1])
    c1=abs(2*T[0][1]*S[0][2]/s.V[0][0]); p=abs(s.V[0][1]); D2=1-2*T[0][1]**2; c1b=abs(Tm[0,0]/s.V[0][1])                                        # (11) for j=1: c_1 from both equations; W is a line, a_1=T^(1), b_1=e_1
    err=max(err,abs(c1-c1b)); Dp2=-(sg[0]-ip([1 if i==0 else 0 for i in range(n)],sh)**2/mu2+2*S[0][2]**2); err=max(err,abs(D2*Dp2-(p*c1)**2)/(p*c1)**2)
    # metric on rod j at k=z: g=-W+(Wv)(Wv)^T/W(v,v), W=T_j^{-1}F_0T_j^{-T}, T_j=X_0(z_1)^{-1}R_1...R_{j-1}
    allv=[[0,0,1]]+s.vec+[[0,1,0]]; smallest=[]; fsign=True
    for j in range(n+1):
        a,b=(None,z[0]) if j==0 else (z[-1],None) if j==n else (z[j-1],z[j]); m=mp.mpf(10)**9
        for i in range(1,80):
            u=mp.mpf(i)/80; k=b-z[-1]*u/(1-u) if a is None else a+z[-1]*u/(1-u) if b is None else a+u*(b-a); W=F0(k)
            if j: Ti=mp.inverse(s.left(j-1,k)); W=Ti*W*Ti.T
            wv=mul(W,allv[j]); f=dot(allv[j],wv); g=-W+outer(wv,wv)/f; fsign&=(f<0) if j==h+1 else (f>0); lam=[g[1,1],g[2,2],g[1,1]*g[2,2]-g[1,2]**2]; m=min(m,lam[2] if j==h+1 and lam[0]>0 else min(lam[0],lam[1]) if j==h+1 else lam[0]+lam[1])
        smallest.append(m)
    axis=min(smallest); print('part 2 (%s): rods m_2 | (%d,%d) | H | m_1, lengths'%('i'*(which+1),v[0],v[1]),l,'chi',chi,'Omega',[mp.nstr(t,12) for t in s.Om]); print('   signs sigma, sigma\'',signs,' correct:',good,'  f_j of the correct sign on all rods:',fsign); print('   identities (11), (15), (16), (21): worst error',mp.nstr(err,2))
    print('   mu^2 = %s,  Delta^2 = %s,  p c_-c_+ = %s'%tuple(mp.nstr(t,12) for t in (mu2,D2,p*c1))); print('   smallest value on every rod of tr(lambda) (axis rods), det(lambda) (horizon rod):',[mp.nstr(t,5) for t in smallest])
    ok=good and err<TOL and mu2<0 and D2<0 and p*c1>1
    if which==0: ok=ok and axis<0
    else:                                                                                                                                             # off the axis
        mp.mp.dps=50; M=Metric(s); best=min((lambda G:(G[1,1]*G[2,2]-G[1,2]**2,i,j))(M.g(mp.mpf(i)/50,mp.mpf(j)/50-mp.mpf(1)/5)) for i in range(1,41) for j in range(41)); rho,zz=mp.mpf(best[1])/50,mp.mpf(best[2])/50-mp.mpf(1)/5; G=M.g(rho,zz)
        print('   off the axis: det(lambda) = %s at rho=%s, z=%s  (det g=-rho^2 to %s)'%(mp.nstr(best[0],5),mp.nstr(rho,3),mp.nstr(zz,3),mp.nstr(abs(mp.det(G)/rho**2+1),2))); ok=ok and axis>0 and fsign and best[0]<0; mp.mp.dps=100
    print('   failures:',int(not ok)); return int(not ok)
if __name__=='__main__':
    seed=int(sys.argv[1]) if len(sys.argv)>1 else 1; number=int(sys.argv[2]) if len(sys.argv)>2 else 12000
    b=search(seed,number,False)+search(seed,number,True)+example(0)+example(1); print('total failures: %d'%b)
