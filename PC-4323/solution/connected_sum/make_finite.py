"""Computes the matrix R_N and the vector c_h of the approximate right inverse (least squares, double precision; nothing here is rigorous, the output is only DATA). usage: make_finite.py R1 R2 R3 Rt1 Rt2 Rt3 mq n1 n2 rcond procs"""
import sys,time,numpy as np,scipy.linalg as sl
from trial import *
t0=time.time(); v=sys.argv[1:]; R=[float(t) for t in v[:3]]; Rt=[float(t) for t in v[3:6]]; mq,n1,n2=[int(t) for t in v[6:9]]; rc=float(v[9]); pr=int(v[10]); a=float(Fraction(*FF.load('ubar.json')['a0_frac'])) if (Fraction:=__import__('fractions').Fraction) else 0
sp=Spec(a,Rt,mq,R); print('trial functions',{n:len(sp.I[n]) for n in sp.names},'total',sp.dim,'; test functions',[sum(1 for t in sp.test if t[0]==c) for c in range(3)],'tail radii',[round(float(arb(t).mid())**.5,3) for t in sp.tail]); sys.stdout.flush()
b=build(sp,n1,n2,BET_,procs=pr,w=WEIGHTS); print('matrices built [%.0fs]'%(time.time()-t0)); sys.stdout.flush()
A,X,G,h=b['A'],b['X'],b['G'],b['h']; sc=np.linalg.norm(A,axis=0); sc=2.**np.round(-np.log2(sc)); Q,Rr=sl.qr(A*sc,mode='economic',overwrite_a=False,check_finite=False); Us,sv,Vt=np.linalg.svd(Rr); r=(sv>rc*sv[0]).sum(); print('cond %.1e'%(sv[0]/sv[-1]),'rank',r,'[%.0fs]'%(time.time()-t0)); sys.stdout.flush()
QG=Us[:,:r].T@(Q.T@np.column_stack([G,h])); S=sc[:,None]*(Vt[:r].T@(QG/sv[:r,None])); RN,ch=S[:,:-1],S[:,-1]; E=A@RN-G; rh=A@ch-h
print('tau1=%.4f |R_N|_X=%.4f |r_h|=%.2e |h_r|_X=%.3f max|R_N| %.2g max|c_h| %.2g ; Frobenius of Ab|R_N| %.2g'%(np.linalg.norm(E.T@E,2)**.5,np.linalg.norm((X@RN).T@(X@RN),2)**.5,np.linalg.norm(rh),np.linalg.norm(X@ch),abs(RN).max(),abs(ch).max(),np.linalg.norm(b['Ab']@abs(RN))),'[%.0fs]'%(time.time()-t0))
np.savez('finite.npz',RN=RN,ch=ch,R=R,Rt=Rt,mq=mq,n1=n1,n2=n2)
