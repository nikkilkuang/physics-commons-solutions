# (E3) and 6.3(v) "Large zeros": resolvent bounds |G|<=24 (dist>=1/4, |tau|<1/100), |G|<=1 (dist>=1+6|Im t|)
import sys; sys.path.insert(0,'reviews/scripts4')
from rlib import *
import numpy as np, random
from scipy.linalg import eigh
setdps(60)
n=700
off=np.ones(n-1)
L=5/4*np.eye(n)-0.5*(np.diag(off,1)+np.diag(off,-1))
def spec(x):
    # K_x = C^{-1/2}(Lambda-x)C^{-1/2}, C=3/4 L^{-1}: generalized problem (Lambda-x)v = s C v ; or L^{1/2}(Lambda-x)L^{1/2}*4/3
    w,U=np.linalg.eigh(L); Lh=U@np.diag(np.sqrt(w))@U.T
    A=4/3*Lh@np.diag(np.arange(1,n+1)-x)@Lh
    return np.linalg.eigvalsh(A)
random.seed(3)
xs=[-0.509,-0.5,-0.4925]
mx=0; cnt=0
for x in xs:
    sp=spec(x); print('x=',x,'spec K_x starts',sp[:6], ' min>=1/3:',sp[0]>=1/3)
    for _ in range(400):
        im=random.uniform(-.00866,.00866); t=acb(x,im)
        if not (0<abs(complex(t)+.5)<.01): continue
        s=complex(random.uniform(-10,250),random.choice([0,random.uniform(-3,3),random.uniform(-.4,.4)]))
        d=np.min(abs(sp-s))
        if d<0.25 or s.real>sp[-1]*0.4: continue
        g=abs(complex(G(acb(s.real,s.imag),t))); cnt+=1
        mx=max(mx,g)
print('E3: tested',cnt,'points with dist>=1/4, max|G| =',mx,'(bound 24, sharp 8)')
mx=0;cnt=0;worst=None
for _ in range(1500):
    x=random.uniform(-4,5); im=random.uniform(-2.5,2.5)
    if _%50==0: spx={}
    x=round(x*2)/2+0.13
    if x not in spx: spx[x]=spec(x)
    sp=spx[x]
    s=complex(random.uniform(-15,200),random.uniform(-25,25))
    d=np.min(abs(sp-s))
    if d<1+6*abs(im): continue
    g=abs(complex(G(acb(s.real,s.imag),acb(x,im)))); cnt+=1
    if g>mx: mx=g; worst=(s,x,im,d)
print('(v): tested',cnt,'points, max|G| =',mx,'(bound 1)',worst)
