"""independent check of the g^3 coefficient of sigma at the four-state Potts point (w=0): on the S4/SU(2)-symmetric line w=sqrt2 g-g^2/2+c3 g^3 the levels sigma and polarization are degenerate.
 c3 follows from the invariance of the line under dw/dL=-2g^2+2g^4, dg/dL=-w g-(3/2)g^3:  c3=-1/(4 sqrt2).   x_p=1/8+w/16+D_p(w) g^2+..., x_sigma=1/8+C(w) g+D_s(w) g^2+F g^3, C=sqrt2 4^-(2+w)
 order g^2:  D_p(0)-1/32 = D_s(0)+sqrt2 C'(0);   order g^3:  F(0) = c3/16+sqrt2 (D_p'(0)-D_s'(0)) - (C''(0) - C'(0)/2)      output: data/tests/v4s.txt"""
import os
import sys,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/..')
import theory as th,numpy as np,math
from scipy.interpolate import CubicSpline
R2=2**.5; C0=R2/16; L=math.log(4); C1=-L*C0; C2=L*L*C0; d=lambda k:(th.Dv(k,.01)-th.Dv(k,-.01))/.02
print('order g^2: sigma %.6f, polarization %.6f'%(th.Dv('s',0.)+R2*C1,th.Dv('p',0.)-1/32))
c3=-1/(4*R2); Fp=c3/16+R2*(d('p')-d('s'))-(C2*2/2-C1/2)
v=json.load(open(sys.argv[1] if len(sys.argv)>1 else os.path.dirname(os.path.abspath(__file__))+'/../../data/hpt/kjs/v4s.json')); F=CubicSpline(v['w'],v['F']); print('order g^3: F(0) from the symmetry %.5f, from the integrals (interpolated) %.5f'%(Fp,float(F(0.))))
