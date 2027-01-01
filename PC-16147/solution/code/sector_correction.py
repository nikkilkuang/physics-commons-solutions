"""Test of the sector correction N_a = (dim_a/24) N_e + chi_a(sigma_d) K l0/(4 pi) with the complete lists 0<k<=1e4 (no free parameter).
Differences in which the leading term cancels, per unit k, for C above and below the depth ln(L0)/l0 of the two-sphere chain:
  E/2-A2 -> c,  T2-T1 -> 2c,  E/2-T1/3 -> c/3,  T2/3-E/2 -> c/3,  A1-A2 -> 2c,     c=l0/(4 pi)
and the traces over the classes that fix no trapped ray (prediction 0): C3: A1+A2-E, C2: A1+A2+2E-T1-T2, S4: A1-A2-T2+T1.
usage: sector_correction.py d [Klow Khigh]"""
import sys, os, numpy as np
d=int(sys.argv[1]) if len(sys.argv)>1 else 6; K0,K1=(float(sys.argv[2]),float(sys.argv[3])) if len(sys.argv)>3 else (5e3,1e4); D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','data','')
L={}
for s in ('A1','A2','E','T1','T2'):
    f=D+f'd{d}_{s}_full_1e4.npz'
    if os.path.exists(f): L[s]=np.load(f)['z']
c=(d-2)/(4*np.pi); lam=d-1+np.sqrt((d-1)**2-1); print(f"d/R={d}: c=l0/(4 pi)={c:.4f}; depth of the two-sphere chain {np.log(lam)/(d-2):.4f}; differences of counts in {K0:g}<k<={K1:g} per unit k, divided by the predicted value (1 = prediction)")
T=[('E/2-A2',dict(E=.5,A2=-1),1),('T2-T1',dict(T2=1,T1=-1),2),('E/2-T1/3',dict(E=.5,T1=-1/3),1/3),('T2/3-E/2',dict(T2=1/3,E=-.5),1/3),('A1-A2',dict(A1=1,A2=-1),2)]
Z=[('C3: A1+A2-E',dict(A1=1,A2=1,E=-1)),('C2: A1+A2+2E-T1-T2',dict(A1=1,A2=1,E=2,T1=-1,T2=-1)),('S4: A1-A2-T2+T1',dict(A1=1,A2=-1,T2=-1,T1=1))]
T=[t for t in T if all(s in L for s in t[1])]; Z=[t for t in Z if all(s in L for s in t[1])]
print("| C | "+' | '.join(t[0] for t in T)+' | '+' | '.join(t[0]+' (per unit k)' for t in Z)+' | mean density per dimension |'); print('|---'*(len(T)+len(Z)+2)+'|')
Cs={6:(0.45,0.50,0.54,0.56,0.58,0.60,0.62,0.65,0.68,0.70),8:(0.35,0.38,0.41,0.43,0.45,0.48,0.50,0.52,0.54,0.56),10:(0.29,0.32,0.34,0.36,0.38,0.405,0.42,0.44,0.455,0.47)}[d]
for C in Cs:
    n={s:((z.real>K0)&(z.real<=K1)&(z.imag>-C)).sum()/(K1-K0) for s,z in L.items()}; dim=dict(A1=1,A2=1,E=2,T1=3,T2=3)
    print(f"| {C:g} | "+' | '.join(f"{sum(w*n[s] for s,w in t[1].items())/(t[2]*c):+.3f}" for t in T)+' | '+' | '.join(f"{sum(w*n[s] for s,w in t[1].items()):+.4f}" for t in Z)+f" | {sum(n[s]*dim[s] for s in L)/sum(dim[s]**2 for s in L):.3f} |")
