#!/usr/bin/env python3
"""change of the isotropic correction between two dimensions in which alpha is known: I_m(k; Db) - I_m(k; Da), split into the part common to both models (mean) and the part in which they differ (half difference). The constant A_m is free in both fits, so the change is given relative to k0.
 usage: dimdiff.py models Da:Lmina:alphaa:erra Db:Lminb:alphab:errb [k0]"""
import sys,numpy as np
sys.argv_=sys.argv[:]; ms=sys.argv[1].split(','); refs=[x.split(':') for x in sys.argv[2:4]]; k0=float(sys.argv[4]) if len(sys.argv)>4 else .8
src=open('./src/transfer2.py').read(); head=src[:src.index("R=[reference(")]; sys.argv=['x',refs[1][0],sys.argv[1],'0','0','1']+sys.argv[2:4]; exec(head)
A,B=[reference(int(r[0]),int(r[1]),float(r[2]),float(r[3])) for r in refs]; kk=np.array([.1,.15,.2,.3,.4,.5,.6,.7,.8]); nm=A[2]; J=lambda m,k: np.array([(k**float(n[1:n.index('[')])-k0**float(n[1:n.index('[')]))*(n.endswith(f'[{m}]')) for n in nm])
print(f'change of ln P (isotropic part, relative to k = {k0}) from d = {refs[0][0]} to d = {refs[1][0]}'); print('| k | '+' | '.join(f'I_{m}, d={r[0]}' for m in ms for r in refs)+' | change, common part | change, half difference of the models |\n|---|'+'---|'*(2*len(ms)+2))
for k in kk:
    j=[J(m,k) for m in ms]; c=(j[0]+j[1])/2; h=(j[0]-j[1])/2; f=lambda v,o: f'{v@o[0]:+.4f}({np.sqrt(v@o[1]@v):.4f})'; g=lambda v: f'{v@(B[0]-A[0]):+.4f}({np.sqrt(v@(A[1]+B[1])@v):.4f})'; print(f'| {k} | '+' | '.join(f(q,o) for q in j for o in (A,B))+f' | {g(c)} | {g(h)} |')
