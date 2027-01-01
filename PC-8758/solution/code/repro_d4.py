#!/usr/bin/env python3
"""Reproduction check: stationary width of the d=4 RSOS model (m=1, p=1/2) against the published fit of Pagnani & Parisi, arXiv:1210.2512 (PRE 87, 010102):
w2(L)=A2 L^{2chi}(1+B2 L^-omega), |w3|=A3 L^{3chi}(1+B3 L^-omega), w4=A4 L^{4chi}(1+B4 L^-omega); chi=0.2537, omega=1.11, A2=0.171, B2=0.37, A3=0.0319, B3=-1.0, A4=0.100, B4=0.38"""
import sys,numpy as np
sys.path.insert(0,'./src'); from ana import load,mean_err
ch,om=0.2537,1.11; f2=lambda L:0.171*L**(2*ch)*(1+0.37*L**-om); f3=lambda L:0.0319*L**(3*ch)*(1-1.0*L**-om); f4=lambda L:0.100*L**(4*ch)*(1+0.38*L**-om)
pat=sys.argv[1] if len(sys.argv)>1 else './data/d4/d4m1_L{L}_*.bin'
print('  L      w2 (this work)      fit(2013)   ratio        |w3|      fit    ratio          w4       fit   ratio')
for L in (8,12,16,24,32,48,64,96,128):
    l,c,B,W,info=load(pat.format(L=L))
    if not len(B): continue
    mu,e=mean_err(B,W); i,j,k=[c.index(x) for x in ('w2','w3','w4')]
    print(f'{L:4d} {mu[i]:.5f}({e[i]:.5f}) {f2(L):.5f} {mu[i]/f2(L):.4f}({e[i]/f2(L):.4f}) | {-mu[j]:.5f}({e[j]:.5f}) {f3(L):.5f} {-mu[j]/f3(L):.4f}({e[j]/f3(L):.4f}) | {mu[k]:.5f}({e[k]:.5f}) {f4(L):.5f} {mu[k]/f4(L):.4f}({e[k]/f4(L):.4f})  units={sum(W)*len(B)/len(B):.0f} recs')
