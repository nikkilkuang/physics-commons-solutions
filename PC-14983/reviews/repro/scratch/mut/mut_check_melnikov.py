#!/usr/bin/env python3
"""Numerical check of the formula of Lemma 6: dDelta_i/de_j = -delta_ij 4^k B(k,k)/G(c_i), k=L/l_i, B the Beta function. (few seconds)"""
import numpy as np
from scipy.special import beta as Bf
from check_double_eye import *
def field_e(e):                      # coefficients of (2.10) as a vector beta
    S=np.poly1d(np.polyfit(c,e,2))-np.poly1d([1,0])*G-(-2*L*np.poly1d(c,True))*0.5; S=np.poly1d(np.round(S.c[-3:],14)); s2,s1,s0=S(0),S.deriv()(0),S.deriv(2)(0)/2
    Z=np.poly1d([1,-1,0]); X=np.poly1d([1,0]); PP={};QQ={}
    def add(D,pol,b):
        for a,v in enumerate(np.atleast_1d(np.poly1d(pol).c)[::-1]): D[(a,b)]=D.get((a,b),0)+v
    add(PP,Z*Z*float(G[0]),0); add(PP,Z*float(G[1]),1); add(PP,[float(G[2])],2)
    add(QQ,Z*Z*(X*float(H[0])+float(s2)),0); add(QQ,Z*(X*float(H[1])+float(s1)),1); add(QQ,X*float(H[2])+float(s0),2)
    return np.array([PP.get(m,0) for m in MX]+[QQ.get(m,0) for m in MY])
h=1e-4; D=np.array([(Delta(field_e(h*v),0.)-Delta(field_e(-h*v),0.))/(2*h) for v in np.eye(3)]).T
D=D/(-0.25)     # Delta() measures the gap in Y at X=1/2; in Lemma 6 it is measured in c=Y/Z and Z(1/2)=-1/4
k=L/l; pred=-4**k*Bf(k-1,k-1)/np.array([G(ci) for ci in c])
np.set_printoptions(precision=6,suppress=True); print('numerical matrix dDelta_i/de_j:\n',D,'\nformula diag:',pred,'\nmax deviation: %.1e'%abs(D-np.diag(pred)).max())
assert abs(D-np.diag(pred)).max()<1e-7
