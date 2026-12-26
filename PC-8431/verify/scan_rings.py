#!/usr/bin/env python3
"""Random scan (double precision) of the FINAL statement of Theorem 2 (black rings, p=0) only, using nothing but metric data on the axis:
   cone factors c_j of all axis rods (corner recursion from the two semi-infinite rods, c_0=c_n=1), redshift factors N_j=sqrt(-g_tt) at all corners of two axis rods.
   Corner z_L (other end of the left rod touching the horizon):  D_L=|det(v_{h-2},v_{h-1})| c_{h-2} c_{h+1},  bound (1-delta_-')(1-delta_+)
   Corner z_R (other end of the right rod touching the horizon): D_R=|det(v_{h+1},v_{h+2})| c_{h+2} c_{h-1},  bound (1-delta_-)(1-delta_+')
   Theorem 2: D <= bound at the corner with the smaller N.   Also tested: N decreases along the axis towards the horizon; R_-=R_+ for degenerate horizons.
usage: scan_rings.py mode seed number        mode = int | real | deg;  number = number of random parameter sets (default 2700; about 100 s)
As in scan.py the solutions with correct residue signs for which mu^2>0 fails are counted (0 in all runs)."""
import sys,itertools,numpy as np
from axis_solver import solve,solve_degenerate,build,product,chains
from scan import pole_value,dual,chain,Cm
def pairs(nmax):
    """all integer chains (|b|<=3, at most nmax per side) with v_-=+-v_+"""
    vec={}; out=[]
    for m in range(nmax+1):
        for b in itertools.product(range(-3,4),repeat=m):
            v=chains(np.array(b,float),np.array([],float),1.)[m-1] if m else np.array([0.,1.]); vec.setdefault(tuple(v if tuple(v)>(0,0) else -v),([],[]))[0].append(b)
            w=chains(np.array([],float),np.array(b,float),1.)[1] if m else np.array([1.,0.]); vec.setdefault(tuple(w if tuple(w)>(0,0) else -w),([],[]))[1].append(b)
    for v,(L,R) in vec.items(): out+=[(a,b) for a in L for b in R]
    return out
def residue(j,node,data,dist,allv,F0):
    eta,vec,z,bL=data; M=48; s=0
    for q in np.exp(2j*np.pi*(np.arange(M)+.5)/M):
        k=z[node]+.3*dist*q
        if j==0: s+=F0(k)[2,2]*.3*dist*q; continue
        y=(allv[j]/(2*(k-z[j-1])))@np.linalg.inv(chain(k,j,eta,vec,z,bL)@np.eye(3)) ; s+=(y@F0(k)@y)*.3*dist*q
    return (s/M).real
def run(mode,seed,number):
    rng=np.random.default_rng(seed); N=rej=nv=neg=0; mono=True; best=(0,); bigger=(0,); rb=(0,); eqR=0.; cnt={}
    P=pairs(3 if mode!='deg' else 2); P=[x for x in P if len(x[0])+len(x[1])>=2]; groups={}
    for a,b in P: groups.setdefault((len(a),len(b)),[]).append((a,b))
    keys=sorted(groups); Dt=np.array([1.,0,0]); dz=lambda a,b:abs(a[1]*b[2]-a[2]*b[1])
    for _ in range(number):
        G=groups[keys[rng.integers(len(keys))]]; bs,as_=G[rng.integers(len(G))]; bs=np.array(bs,float); as_=np.array(as_,float); nl,nr=len(bs),len(as_)
        l=10**rng.uniform(-.8,.8,nl+nr+1); amp=10**rng.uniform(-1,1.1); th=rng.uniform(0,2*np.pi); chi=amp*np.array([np.cos(th),np.sin(th)]); V=None
        if mode=='real':
            V=chains(bs,as_,1.0); V=V*np.exp(rng.uniform(-.4,.4,(len(V),1)))+rng.normal(0,.12,V.shape)
            B=chains(bs,as_,1.0); sg=lambda a,b:1. if a@b>0 else -1.          # keep the sign of the starting chain (v_+=+-v_-), otherwise the path runs through a zero vector
            if nl==0: V[1]=np.array([0,1.])*sg(B[1],np.array([0,1.]))
            elif nr==0: V[nl-1]=np.array([1.,0])*sg(B[nl-1],np.array([1.,0]))
            else: V[nl+1]=V[nl-1]*sg(B[nl+1],B[nl-1])
        try:
            r=solve_degenerate(bs,as_,l,chi) if mode=='deg' else solve(bs,as_,l,chi,V)
            if r is None or (mode!='deg' and not r['ok']): rej+=1; continue
            h=r['hor']+1; x=r['x']; z=r['z']; l=r['l']; n=len(z); eta,vec=build(x,l,chi,r['V'],r['hor']); S=sum(.5*np.outer(eta[j],vec[j]) for j in range(n-1)); data=(eta,vec,z,(2*S[0,2],2*S[1,2]))
            allv=[np.array([0,0,1.])]+[vec[j] for j in range(n-1)]+[np.array([0,1.,0])]; F0=lambda k:-Cm@product(complex(k),eta,vec,z)@Cm; q=F0(1.3j*(1+z[-1])+z[-1])
            if abs(q-q.T).max()>1e-7: rej+=1; continue
            dist=lambda i: min([abs(z[m]-z[i]) for m in range(n) if z[m]!=z[i]]); c=np.ones(n+1); good=True; NN={}
            for i in range(h-1): a,b=residue(i,i,data,dist(i),allv,F0),residue(i+1,i,data,dist(i),allv,F0); good&=a<0<b; c[i+1]=c[i]*np.sqrt(abs(a/b)); NN[i]=-pole_value(i,allv[i],Dt,z[i],-1,data,dist(i))
            for i in range(n-1,h,-1): a,b=residue(i,i,data,dist(i),allv,F0),residue(i+1,i,data,dist(i),allv,F0); good&=a<0<b; c[i]=c[i+1]*np.sqrt(abs(b/a)); NN[i]=-pole_value(i,allv[i],Dt,z[i],-1,data,dist(i))
            if mode!='deg' and abs(r['lc'][n])>1e-5: good=False
        except (np.linalg.LinAlgError,ZeroDivisionError,FloatingPointError): rej+=1; continue
        if not good or min(NN.values())<=0: rej+=1; continue
        NN={i:np.sqrt(t) for i,t in NN.items()}; N+=1; neg+=not l[h-1]+.5*x[:2]@chi>0; seqL=[NN[i] for i in range(h-1)]; seqR=[NN[i] for i in range(n-1,h,-1)]
        for s in (seqL,seqR):
            if any(b>=a*(1+1e-9) for a,b in zip([1.]+s[:-1],s)): mono=False; print('MONOTONICITY',s)
        dm=dz(allv[0],allv[1])*c[1]*NN[0] if h>1 else 0.; dp=dz(allv[n-1],allv[n])*c[n-1]*NN[n-1] if h<n-1 else 0.; K=[]
        if h>1: K.append((NN[h-2],dz(allv[h-2],allv[h-1])*c[h-2]*c[h+1],(1-(dm if h>2 else 0))*(1-dp)))
        if h<n-1: K.append((NN[h+1],dz(allv[h+1],allv[h+2])*c[h+2]*c[h-1],(1-dm)*(1-(dp if h<n-2 else 0))))
        K.sort(); tag=([round(float(b),3) for b in bs],[round(float(b),3) for b in as_],[round(float(b),3) for b in l],[round(float(b),3) for b in chi]); cnt[(nl,nr)]=cnt.get((nl,nr),0)+1
        if K[0][1]>best[0]: best=(float(K[0][1]),)+tag
        if K[0][1]/K[0][2]>rb[0]: rb=(float(K[0][1]/K[0][2]),)+tag
        if len(K)>1 and K[1][1]>bigger[0]: bigger=(float(K[1][1]),)+tag
        if K[0][1]>K[0][2]*(1+1e-6):
            nv+=1
            if nv<4: print('VIOLATION',K,tag,flush=True)
        if mode=='deg':
            vm=allv[h-1]; Rm2=pole_value(h-1,vm,dual(vm),z[h-1],-2,data,dist(h-1)); Rp2=pole_value(h+1,allv[h+1],dual(allv[h+1]),z[h],0,data,dist(h)); eqR=max(eqR,abs(Rm2/Rp2-1))
    print('%s seed %d: %d ring solutions with >=2 finite axis rods, %d rejected, %d violations of Theorem 2, mu^2>0 fails for %d; N decreases towards the horizon in all cases: %s'%(mode,seed,N,rej,nv,neg,mono))
    print('   max D at the corner with the smaller N: %.6f %s'%(best[0],best[1:])); print('   max D/bound there: %.6f %s'%(rb[0],rb[1:])); print('   (not covered by the theorem) max D at the corner with the larger N: %.6f %s'%(bigger[0],bigger[1:]))
    if mode=='deg': print('   |R_-^2/R_+^2-1| <= %.1e'%eqR)
    print('   number of solutions by (left rods, right rods):',{str(k):cnt[k] for k in sorted(cnt)})
if __name__=='__main__': np.seterr(all='ignore'); run(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]) if len(sys.argv)>3 else 2700)
