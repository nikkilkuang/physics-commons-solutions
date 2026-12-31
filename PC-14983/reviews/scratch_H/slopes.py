# measured slopes of Figure 2 (from fig2_measure.py) against Pi(c-rho_j)+Pi(c-sigma_j)=2 Pi(c-c_j)  [n_p-n_q=-dF], units: slope of Pi_1 at p <-> c_1=-1
import numpy as np
k=2*2.26044366e-03*229          # slope of Pi_1 at p in pixels
c2=2*2.26096285e-04*229/k; print('scale',round(k,4),' c_2/|c_1| =',round(c2,4))
A={'R1':1.135,'L1':1.121,'R2':-0.105,'L2':-0.106,'R3':-1.041,'L3':-1.032}; Aq={'R1':-0.945,'L1':-0.935,'R2':0.105,'L2':0.105,'R3':1.041,'L3':1.034}
B={'R1':1.046,'L1':1.026,'R2':-0.255,'L2':-0.253,'R3':-1.046,'L3':-1.029}; Bq={'R1':-1.044,'L1':-1.032,'R2':-0.048,'L2':-0.049,'R3':1.044,'L3':1.029}
for nm,p,q in (('a',A,Aq),('b',B,Bq)):
    r=[-(p['R%d'%j]+p['L%d'%j])/2/k for j in (1,2,3)]; s=[(q['R%d'%j]+q['L%d'%j])/2/k for j in (1,2,3)]
    lhs=np.poly(r)+np.poly(s)
    for c3 in (1.0,):
        rhs=2*np.poly([-1,c2,c3]); print(nm,'rho',np.round(r,3),'sigma',np.round(s,3),' coefficients lhs',np.round(lhs,3),'rhs',np.round(rhs,3),'max diff',round(float(abs(lhs-rhs).max()),4))
