#!/usr/bin/env python3
"""analysis of arXiv:0907.3297 (d-mer model = single-step growth) on our widths: subtract the zigzag constant 1/4 from w2, effective exponents alpha_eff(L,L') and linear extrapolation in 1/L (their Eq. 17 with exponent -1);
 for comparison the same with other constants. usage: dmer.py D m [C,..]"""
import sys,numpy as np
D=int(sys.argv[1]); m=sys.argv[2]; CC=[float(v) for v in (sys.argv[3].split(',') if len(sys.argv)>3 else '0,0.1,0.2,0.25,0.3'.split(','))]; T={}
import os
for L in (8,12,16,24,32,48,64,96,128,192):
    p=f'./data/red/d{D}m{m}_L{L}.npz'
    if not os.path.exists(p): continue
    z=np.load(p); c=[str(x) for x in z['cols']]; B=z['B'][:,c.index('w2')]; W=z['W']; mu=(B*W).sum()/W.sum(); n=len(W); T[L]=(mu,np.sqrt(((W*(B-mu))**2).sum()*n/(n-1))/W.sum())
Ls=sorted(T); pr=[(a,b) for a in Ls for b in Ls if b in (2*a,) or (b*2==a*3 and False)]
print(f'| C | '+' | '.join(f'{a}->{b}' for a,b in pr)+' | fit alpha + a/L to neighbouring sizes: alpha, chi2/ndf |'); print('|---'*(len(pr)+2)+'|')
for C in CC:
    o=[]
    for a,b in pr: x,y=T[a][0]-C,T[b][0]-C; o.append(f'{np.log(y/x)/(2*np.log(b/a)):.4f}({np.hypot(T[a][1]/x,T[b][1]/y)/(2*np.log(b/a)):.4f})')
    # least squares of ln(w2-C)/2 = c + alpha ln L + a' /L  (equivalent to alpha_eff = alpha + a1/L with independent errors)
    y=np.array([.5*np.log(T[L][0]-C) for L in Ls]); e=np.array([.5*T[L][1]/(T[L][0]-C) for L in Ls]); L=np.array(Ls,float); A=np.array([np.ones(len(L)),np.log(L),1/L]).T/e[:,None]; V=np.linalg.inv(A.T@A); p=V@(A.T@(y/e)); c2=((y/e-A@p)**2).sum()
    print(f'| {C:g} | '+' | '.join(o)+f' | {p[1]:.4f}({V[1,1]**.5:.4f}), {c2:.1f}/{len(L)-3} |')
