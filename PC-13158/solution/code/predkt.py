"""Extrapolation of T_c(xi) and x_p(xi) to xi=.005 and .001 from the eight reference fits with .02<=xi<=.6 of version 7 (data/blind/pred_kt_input.json), stored before the first spectrum at these fugacities was computed.
   usage: predkt.py            prints the values and compares them with the stored file data/blind/pred_kt.json
T_c: five series in xi (integer powers, with and without half-integer ones);  x_p: (1/x_p-2)^2/xi as a series in sqrt(xi), i.e. x_p(0)=1/2 is assumed.  Error: half of the range of the versions."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import json,numpy as np
from atdata import DATA
R={float(x):v for x,v in json.load(open(os.path.join(DATA,'blind/pred_kt_input.json')))['fits'].items()}; X0=sorted(R); O=dict(Tc={},xp={})
def ser(y,F,hi,z): q=[x for x in X0 if x<=hi]; A=np.array([[x**p for p in F] for x in q]); c=np.linalg.lstsq(A,[y[x] for x in q],rcond=None)[0]; return float(sum(a*z**p for a,p in zip(c,F)))
for z in (.005,.001):
    t=[ser({x:R[x][0] for x in X0},F,hi,z) for F,hi in (((0,1,2,3,4),.6),((0,1,1.5,2,3),.6),((0,1,2,3),.3),((0,1,1.5,2),.3),((0,1,1.5,2,2.5,3),.6))]
    w=[1/(2+np.sqrt(z*ser({x:(1/R[x][1]-2)**2/x for x in X0},F,hi,z))) for F,hi in (((0,.5,1,1.5,2),.6),((0,.5,1,1.5),.3),((0,.5,1),.2),((0,.5,1,1.5,2),.3))]
    for k,v in (('Tc',t),('xp',w)): O[k][str(z)]=dict(values=[float(a) for a in v],mean=float(np.mean(v)),half_range=float(np.ptp(v)/2))
S=json.load(open(os.path.join(DATA,'blind/pred_kt.json'))); d=max(abs(O[k][z][n]-S[k][z][n]) for k in ('Tc','xp') for z in ('0.005','0.001') for n in ('mean','half_range'))
for k in ('Tc','xp'): print(k,'; '.join(f"xi={z}: {v['mean']:.6f} +- {v['half_range']:.6f}" for z,v in O[k].items()))
print(f"largest difference to the stored file ({S['time']}): {d:.1e}")
