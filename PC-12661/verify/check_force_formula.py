"""Force formula in the proof of Proposition 13.8(a), for every puncture: dF/dz_i=(b_i-b_{i-1})/4 for harmonic maps with punctures z_1<...<z_N (b_0=b_N=0), and b_j<0.
F is differentiated numerically (4th order differences of independently computed energies); b_j is the constant value of alpha on the rod between z_j and z_{j+1}.
Written by an AI reviewer of Section 13 (independent solver harmonic_fem.py); merged by the author.
usage: python3 check_force_formula.py 2 [0..3] | 3"""
import os; os.environ.setdefault("OMP_NUM_THREADS","1")
import sys, time, warnings, numpy as np
from harmonic_fem import Prob, bvals, m0, upper
warnings.filterwarnings("ignore")
def chain(qs):
    cs=[(0.,0.,0.)]
    for q in qs: cs.append(upper(cs[-1],*q))      # q=(J_i, Q_E,i, Q_B,i)
    return cs
def two(k):
    cases={"antiparallel spins":[(1.,0,0),(-.7,0,0)],"orthogonal charges":[(0,1.,0),(0,0,1.)],"general 1":[(.4,.5,.2),(-.3,.3,-.6)],"general 2":[(-.5,.3,0),(.6,-.2,.7)]}
    nm=list(cases)[k]; cs=chain(cases[nm]); d,h,p=.5,.02,5; P=Prob(cs,[-1,1],d,p=p); E=P.solve(); b=bvals(P)[0]; F={}
    for j in (-2,-1,1,2): R=Prob(cs,[-1,1],d+j*h,p=p); R.z=P.z.copy(); F[j]=R.solve()
    dF=(8*(F[1]-F[-1])-(F[2]-F[-2]))/(12*h); M=m0(cs[0],cs[-1])
    print("two punctures at z=+-%.1f, %s: F=%.7f  m0(total)=%.7f  b_1=%.6f  dF/dd=%.6f  formula -b_1/2=%.6f  relative difference %.1e"%(d,nm,E,M,b[0],dF,-b[0]/2,abs(dF/(b[0]/2)+1)),flush=True)
    return abs(dF/(b[0]/2)+1),b[0],E/M
def three():
    cs=chain([(.3,.8,.1),(-.2,.3,.4),(.5,.6,-.3)]); z0=np.array([-.6,.1,.6]); h=.02; M=m0(cs[0],cs[-1])
    def F(z,st=None):
        d=(z[2]-z[0])/2; c=(z[2]+z[0])/2; P=Prob(cs,[-1,(z[1]-c)/d,1],d,p=4)
        if st is not None: P.z=st.copy()
        return P.solve(),P
    E,P=F(z0); b=[0]+[x[0] for x in bvals(P)]+[0]; err=0
    print("three punctures at",z0,": F=%.7f  m0(total)=%.7f  b_1=%.6f  b_2=%.6f"%(E,M,b[1],b[2]),flush=True)
    for i in range(3):
        e=np.zeros(3); e[i]=h; f=[F(z0+k*e,P.z)[0] for k in (-2,-1,1,2)]; dF=(8*(f[2]-f[1])-(f[3]-f[0]))/(12*h); fo=(b[i+1]-b[i])/4; err=max(err,abs(dF/fo-1))
        print("  dF/dz_%d=%.6f  formula (b_%d-b_%d)/4=%.6f"%(i+1,dF,i+1,i,fo),flush=True)
    return err,max(b[1:3]),E/M
if __name__=="__main__":
    t=time.time(); r=two(int(sys.argv[2]) if len(sys.argv)>2 else 2) if sys.argv[1]=='2' else three()
    print("largest relative difference %.1e  largest b_j %.4f  F/m0 %.4f  [%.0f s]"%(*r,time.time()-t)); print("RESULT:","OK" if r[0]<1e-2 and r[1]<0 and r[2]>1 else "FAILED")
