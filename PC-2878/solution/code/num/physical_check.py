"""End-to-end check of the set-up: the physical orbit under B is integrated with the usual (not regularised) barycentric equations of the restricted three-body problem.
Checked: energy E<L1, closure after one physical period, winding -1 around the primary (rotating and sidereal frame), distance, and 2*(action of the physical orbit)=kappa^2*T_B.   usage: physical_check.py"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from rtbp import crit,params
from scan1 import find_B,v_axis
for mu in (0.01,0.3,0.7,0.99):                          # mass of the primary surrounded, at Q=c; the other primary (mass c) at Q=-mu
    for fac in (1.001,1.5):
        k=crit(mu)[2]*fac; c,kap,Gam=params(mu,k); x,TX,TB,_=find_B(mu,k); E=-(kap**2*Gam+c*c+2*c)/2
        U=lambda X: -.5*X*X-mu/abs(X-c)-c/abs(X+mu); g=lambda X: -X+mu*np.sign(X-c)/(X-c)**2+c*np.sign(X+mu)/(X+mu)**2; XL=brentq(g,-mu+1e-6,c-1e-6); EL=U(XL)   # effective potential on the axis; L1 between the primaries
        def f(t,s):                                     # H=|P|^2/2-(Q1 P2-Q2 P1)-mu/|Q-c|-c/|Q+mu|; last three: action, angle about the primary in the rotating frame, sidereal angle
            Q,P=complex(s[0],s[1]),complex(s[2],s[3]); d1,d2=Q-c,Q+mu; dQ=P-1j*Q; dP=-1j*P-mu*d1/abs(d1)**3-c*d2/abs(d2)**3; w=(dQ/d1).imag
            return [dQ.real,dQ.imag,dP.real,dP.imag,P.real*dQ.real+P.imag*dQ.imag,w,w+1]
        v=v_axis(x,-1.0,c,kap,Gam); s0=[c+kap*x*x,0,0,kap*v/(2*x)+c,0,0,0]
        ev=lambda t,s: s[5]+2*np.pi; ev.terminal=True; r=solve_ivp(f,(0,50),s0,method='DOP853',rtol=1e-13,atol=1e-14,events=ev); s=r.y[:,-1]; Q,P=complex(*s0[:2]),complex(*s0[2:4]); H=abs(P)**2/2-(Q.conjugate()*P).imag-mu/abs(Q-c)-c/abs(Q+mu)
        print("mu=%-5g k/k_c=%-6g E=%.8f (L1: %.8f, H at start-E: %.1e)  period %.6f  closure error %.1e  winding rot. %.6f, sidereal angle/2pi %.4f, monotone: %s  2*action/(kappa^2 T_B)-1=%.1e"%(mu,fac,E,EL,H-E,r.t[-1],np.abs(s[:4]-s0[:4]).max(),s[5]/(2*np.pi),s[6]/(2*np.pi),bool((np.diff(r.y[5])<0).all() and (np.diff(r.y[6])<0).all()),2*s[4]/(kap**2*TB)-1))
