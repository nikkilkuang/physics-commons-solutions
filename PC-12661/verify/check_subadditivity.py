# subadditivity of m0 under composition of axis constants, and the exact group law for (J,Q)
import numpy as np
rng=np.random.default_rng(1)
def m0(J,Q2): return np.sqrt(0.5*(Q2+np.sqrt(Q2**2+4*J**2)))
n=4_000_000
sc=10**rng.uniform(-2,2,n)
Q1=rng.normal(size=(n,2))*(10**rng.uniform(-2,1,n))[:,None]; Q2=rng.normal(size=(n,2))*(10**rng.uniform(-2,1,n))[:,None]*sc[:,None]
J1=rng.normal(size=n)*10**rng.uniform(-3,1,n); J2=rng.normal(size=n)*10**rng.uniform(-3,1,n)*sc**2
# constants: c=(v,chi,psi); c_+ - c_- : chi_+-chi_-=-2Qe, psi_+-psi_-=-2Qb, v_+-v_-+chi_- psi_+ - psi_- chi_+=-4J
c1=np.zeros((n,3)); 
c0=np.stack([ 4*J1, 2*Q1[:,0], 2*Q1[:,1]],1)  # lower constant c_- of jump 1, with c1=0 upper
c2=np.stack([-4*J2,-2*Q2[:,0],-2*Q2[:,1]],1)  # upper constant of jump 2
def JQ(cm,cp):
    Qe=-(cp[:,1]-cm[:,1])/2; Qb=-(cp[:,2]-cm[:,2])/2
    J=-(cp[:,0]-cm[:,0]+cm[:,1]*cp[:,2]-cm[:,2]*cp[:,1])/4
    return J,Qe,Qb
for a,b,J,Q in ((c0,c1,J1,Q1),(c1,c2,J2,Q2)):
    JJ,qe,qb=JQ(a,b); assert np.allclose(JJ,J) and np.allclose(qe,Q[:,0]) and np.allclose(qb,Q[:,1])
J,qe,qb=JQ(c0,c2)
cross=Q1[:,0]*Q2[:,1]-Q1[:,1]*Q2[:,0]
print("J - J1 - J2 = +cross:",np.max(np.abs(J-J1-J2-cross)/(1+np.abs(J))),"  = -cross:",np.max(np.abs(J-J1-J2+cross)/(1+np.abs(J))))
lhs=m0(J,qe**2+qb**2); rhs=m0(J1,(Q1**2).sum(1))+m0(J2,(Q2**2).sum(1))
print("max of m0(total)/(m0(1)+m0(2)):",(lhs/rhs).max())
