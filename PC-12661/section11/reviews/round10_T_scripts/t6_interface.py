# Lemma B.7 at a point of Gamma n dB_R: doubled polar chart (theta,s=log r), interface s=0 (mesh coordinate d=0.5), inside A from qbar=q+N^2df^2, f=-s*phi(theta^2,s), outside A=I
import numpy as np
src=open('t4_pole.py').read().split("NN=1.3")[0].replace("|(np.isclose(d,1))","|(np.isclose(d,1))|(d==0)")
exec(src)
N0=1.7
def A(t,d):
    s=d-0.5; ph=1+.6*t*t+.3*s; ft=-s*1.2*t; fs=-(ph)-s*.3
    gtt=1+N0**2*ft**2; gts=N0**2*ft*fs; gss=1+N0**2*fs**2; de=np.sqrt(gtt*gss-gts**2); ins=s<0
    return np.where(ins,gss/de,1.),np.where(ins,-gts/de,0.),np.where(ins,gtt/de,1.)
data=lambda t,d: np.sin(t)*np.exp(d-.5)*(1+.2*(d-.5)*t*t)
print('interface point on the axis: Y=u/theta on s=0 (cubic fit) : value, linear coeff (->0 if Y is a function of theta^2), one-sided dY/ds from inside at theta=h and 0.1')
for n in (40,80,160,320):
    u,h=solve(n,A,data); m=n//2; k=lambda x:int(round(x*n)); ts=np.array([k(.05),k(.1),k(.15),k(.2)])*h
    c=np.polyfit(ts,u[[k(.05),k(.1),k(.15),k(.2)],m]/ts,3)
    dY=lambda i:(3*u[i,m]-4*u[i,m-1]+u[i,m-2])/(2*h)/(i*h); dYo=lambda i:-(3*u[i,m]-4*u[i,m+1]+u[i,m+2])/(2*h)/(i*h)
    print('n=%4d Y0=%.6f lin=%.2e quad=%.4f  dY/ds inside: %.4f %.4f  outside: %.4f'%(n,c[3],c[2],c[1],dY(1),dY(k(.1)),dYo(1)))
