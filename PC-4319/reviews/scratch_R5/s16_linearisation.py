"""R5 script 16: (3.2) is the derivative of (3.1) at g=g~ (finite differences on the torus of s9), and conformal scaling invariance of Ein(g)-1/2 Lie_W g."""
import numpy as np
exec(open('s9_adjoint.py').read().split('for static in (True,False):')[0])
gt=sym(True,0.05,base=[1.3,1.1,0.9,1.2]); Gt,git=chris(gt)
def F(gg,gt=gt):
    Gt,git=chris(gt); W=np.einsum('ai...,iaj...->j...',git,cov(gg,Gt)); G,gi=chris(gg); Ric=ricci(gg); R=np.einsum('ab...,ab...->...',gi,Ric)
    c=cov(W,G); return Ric-R/2*gg, -0.5*(c+np.swapaxes(c,0,1))
k=sym(True,0.3); e=1e-5
Fp=sum(F(gt+e*k))+3*(gt+e*k); Fm=sum(F(gt-e*k))+3*(gt-e*k); O=ops(gt)
print('dF - L k:',np.abs((Fp-Fm)/(2*e)-O['L'](k)).max(), ' F(g~)-E:',np.abs(sum(F(gt))+3*gt-O['E']).max())
lam=7.3; A=sum(F(gt+0.1*k)); Bq=sum(F(lam**2*(gt+0.1*k),lam**2*gt)); print('scaling invariance of Ein-1/2 Lie_W:',np.abs(A-Bq).max())
