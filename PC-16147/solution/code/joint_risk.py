"""How many zeros can be lost or doubled at the joints of the seven lists with K > 1.2e6 that have no second determination and whose neighbouring windows were compared with the tolerance 1e-4 only?
An error needs two things: the joint lies between the two positions of a zero found by the two windows (probability: density of zeros times |Re difference|), and the two positions differ by more than the
tolerance. The differences are taken from the three lists of this range that were computed twice (zeros within 0.05 of a joint of one of the two lists), as they are and multiplied by 2 and 3.
usage: joint_risk.py"""
import numpy as np
from scipy.spatial import cKDTree
D='../data/'; TOL=1e-4; pts=lambda z:np.c_[z.real,z.imag]
def joints(a,b,h): m=int(round((b-a)/h)); return a+(b-a)/m*np.arange(1,m)
def near(z,q,r):
    s=np.zeros(len(z),bool)
    for a,b in q['runs']:
        for J in joints(a,b,2*float(q['half'])): s|=np.abs(z.real-J)<r
    return s
X=[]
for n in ('d8_A2_ext_6_7','d8_E_ext_6_7','d8_T1_ext_6_7'):
    a,b=np.load(D+n+'.npz'),np.load(D+'second/'+n+'.npz'); z,w=a['z'],b['z']; s,i=cKDTree(pts(w)).query(pts(z)); ok=s<5e-4; dz=(w[i]-z)[ok]; m=near(z[ok],a,.05)|near(w[i][ok],b,.05); X.append(dz[m])
    print(f"{n}: {ok.sum()} zeros computed twice, positions differ by more than {TOL:g}: {(abs(dz)>TOL).sum()}; near the joints ({m.sum()} zeros) median {np.median(abs(dz[m])):.1e}, 99 % {np.quantile(abs(dz[m]),.99):.1e}, largest {abs(dz[m]).max():.1e}")
x=np.concatenate(X); W=0; N=0          # W: sum over all joints of the density of zeros there
for n in ('d6_A2_ext_6_7','d6_E_ext_6_7','d8_T2_ext_6_7','d10_A2_ext_6_7','d10_E_ext_6_7','d10_T1_ext_6_7','d10_T2_ext_6_7'):
    q=np.load(D+n+'.npz'); z=q['z']
    for a,b in q['runs']: m=len(joints(a,b,2*float(q['half']))); N+=m; W+=m*((z.real>=a)&(z.real<=b)).sum()/(b-a)
for f in (1,2,3): print(f"differences times {f}: expected number of lost or doubled zeros at the {N} joints of the seven lists {W*np.mean(np.abs(f*x.real)*(np.abs(f*x)>TOL)):.1e} (without any comparison {W*np.mean(np.abs(f*x.real)):.1e})")
