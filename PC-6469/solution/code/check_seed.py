"""Start values of Phi=E-TS-Omega_i J_i (6.1): each of the nine L-paths of singly spinning rings starts at a small ring and gets its own start value from the exact flat ring and a fit of the corrections in 1/Omega1^2, 1/Omega1^4
   (phi_net.seed_ray).  Test 1: size of the fitted corrections.  Test 2: all nine L-paths are connected to one and the same path of the net (first law only); differences of the independent start values.
   Test 3: the same start value obtained from the first 3, 4 or 5 solutions of the path.  For Saturns (one start value, path S11): test 3.
usage: check_seed.py"""
import sys,warnings; warnings.filterwarnings('ignore'); from tables6 import *; from phi_net import *; from dspin_table import S1
LP=['L15','L17','L19','L21','L23','L26','L30','L36','L45']; P0=paths(S1+have(COLD),kmax=1e-3,xmax=XC)
print('| path | κ/Ω₁ at the start | 1/Ω₁² there | S/S_flat−1 | J₁/J_flat−1 | Φ from 3, 4, 5 solutions | spread |'); V={}
for t in LP:
    L=P0[t]; r=L[0]; w=r['kap']/r['O1']; s,j=flat_ring(w); v=[seed_ray(L,flat_ring,k)[0] for k in (3,4,5)]; V[t]=v[0]; print('| %s | %.3f | %.4f | %.4f | %.4f | %.7g, %.7g, %.7g | %.1e |'%(t,w,1/r['O1']**2,r['S']*r['O1']**3/s-1,r['J1']*r['O1']**3/j-1,*v,(max(v)-min(v))/v[0]))
print('connection of the L-paths by the first law (Phi carried from L15 through the net):'); D,l=net(P0,'L15',V['L15']); out=[]
for t in LP[1:]:
    if t in D: out.append((t,D[t][0]/V[t]-1)); print('   %s: start value from the net / own start value - 1 = %+.1e;  at the end of the path (Omega1=%.3f): %+.1e of Phi'%(t,out[-1][1],P0[t][-1]['O1'],(D[t][0]-V[t])/D[t][-1]))
    else: print('   %s: not connected'%t)
if out: print('largest difference between independent start values: %.1e (%d paths)'%(max(abs(x[1]) for x in out),len(out)))
from saturn_table import seed_flat
T,_=sat_rows(); A=sorted({(round(r['kap'],4),round(r['O1'],4)):r for t in T for r in T[t] if r['O2']==0 and r['O1']>2.7}.values(),key=lambda r:-r['O1'])
print('Saturns: one start value, at (%.3f,%.4f); start values computed in the same way at other small Saturns, compared with Phi carried to them by the first law:'%(A[0]['kap'],A[0]['O1'])); v=[(r['O1'],r['kap'],seed_flat(r)[0]/r['Phi']-1) for r in A[::max(1,len(A)//12)]]; [print('   (%.3f,%.4f): %+.1e'%(k,o,x)) for o,k,x in v]
print('largest difference for Omega1>3.5: %.1e, for Omega1>2.7: %.1e (the neglected terms are of relative order 1/Omega1^4)'%(max(abs(x) for o,k,x in v if o>3.5),max(abs(x) for o,k,x in v)))
