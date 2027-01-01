"""Joints of neighbouring windows (zeros.joints): the joint is put exactly between the two positions that the left and the right window give for a listed zero.
Then the zero is listed by both windows or by none. The driver must return it once in all cases.   usage: test_joints.py d irr k n [C depth]     (C depth: lists of ../data/wide, only zeros with Im k < -depth)"""
import os
os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
import sys, numpy as np, zeros
from semiop import SemiOp
d=float(sys.argv[1]); irr=sys.argv[2]; k=float(sys.argv[3]); n=int(sys.argv[4]); C={6:.7,8:.56,10:.47}[int(d)]; h=0.4; W=''; dep=0.; tol=5e-4
if len(sys.argv)>5: C,dep=float(sys.argv[5]),float(sys.argv[6]); W='wide/'; tol=1.5e-3; h=0.75
S=SemiOp(d,*((3,1,4) if k<=1.2e4 else (4,1,4))); z=np.load(f'../data/{W}d{int(d)}_{irr}_full_1e4.npz')['z']; z=z[(z.real>k)&(z.imag<-dep)][:n]; dmax=0.; cnt={'twice':0,'none':0,'once':0}; bad=0
def view(J):
    r=[]
    for c in (J-h,J+h): info={}; q=zeros.window(S,irr,c-0.5j*C,h,C,info=info); r.append((0,c,q,0.0,info['edge']))
    return r
for x in z:
    J=x.real
    for it in range(4):                                                       # move the joint between the two positions of this zero
        r=view(J); p=[]
        for q in r: w=np.concatenate([q[2],q[4]]); p.append(w[np.abs(w-x).argmin()].real)
        J=0.5*(p[0]+p[1])
    r=view(J); p=[]
    for q in r: w=np.concatenate([q[2],q[4]]); p.append(w[np.abs(w-x).argmin()])
    dmax=max(dmax,abs(p[0]-p[1]))
    r=view(J); m=[int((np.abs(q[2]-x)<tol).sum()) for q in r]; cnt[{0:'none',1:'once',2:'twice'}[sum(m)]]+=1
    rem,add,odd=zeros.joints(r,h); tot=sum(m)-len(rem)+len(add); bad+=(tot!=1)
print(f"d={d:g} {irr} k~{k:g}: {n} zeros at a joint; listed by both windows {cnt['twice']}, by none {cnt['none']}, by one {cnt['once']}; after the comparison of the two windows every zero is counted once: {bad==0} ({bad} wrong); largest distance of the two positions {dmax:.1e}")
