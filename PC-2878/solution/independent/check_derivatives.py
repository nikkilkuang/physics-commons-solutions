# closed forms of the tide (5.9), of Q, E2 and of the derivatives (5.8) against numerical differentiation (50 digits) of h and of the raw level set
import random
from raw import *
mp.dps=50; random.seed(8); d=mpf(10)**-16
def D1(f,x): return (f(x+d)-f(x-d))/(2*d)
m=dict(a=0,b=0,e=0,Q=0,E2=0,rho=0,E=0,M1=0,M2=0,L5=0)
for _ in range(200):
    kap=mpf(random.uniform(.05,.999)); P=Par(kap,mpf(random.uniform(.05,.24))); c=P.c; R=mpf(random.uniform(.02,.8)); ph=mpf(random.uniform(-3.1,3.1)); H_=lambda R,f: (1-kap*R*cos(f)-1/sqrt(1+2*kap*R*cos(f)+kap**2*R**2))/kap**2
    r=kap*R; C=cos(ph); S=sin(ph)
    def tide(r):
        De=1+2*r*C+r*r; s1=sqrt(De); Pi=(2*C+r)*(De+s1+1)/((1+s1)*De*s1); i3=1/(De*s1); i5=i3/De
        return c*(1-3*C**2-2*r*C*(1-C**2)+r*r*C*C)/(s1*(1+(1-r*C)*s1)), c*(i3-C*Pi), c*S*Pi, c*(3*S*S*i5-i3-C*Pi), c*S*(Pi+3*(C+r)*i5)
    a,b,e,Q,E2=tide(r); hR=lambda R,f: D1(lambda x:H_(x,f),R); hf=lambda R,f: D1(lambda x:H_(R,x),f)
    m['a']=max(m['a'],abs(a-c*H_(R,ph)/R**2)); m['b']=max(m['b'],abs(b-c*hR(R,ph)/R)); m['e']=max(m['e'],abs(e-c*hf(R,ph)/R**2))
    hh=lambda lam: H_(exp(lam),ph); l0=mp.log(R); dd=mpf(10)**-12
    m['Q']=max(m['Q'],abs(Q-c*(hh(l0+dd)-2*hh(l0)+hh(l0-dd))/dd**2/R**2)); m['E2']=max(m['E2'],abs(E2-c*D1(lambda x:hf(x,ph),R)/R))
    # (5.8): along u^=u0+tau e^{i chi}, s fixed
    th=ph/2; u0=mpc(random.uniform(-.4,.4),random.uniform(-.4,.4)); chi=mpf(random.uniform(0,6.28)); ei=exp(1j*chi); Pp=P.p**3
    def vals(tau):
        uh=u0+tau*ei; Z,w,rho=point(P,th,uh*P.k); l=1/(1+2*rho*Pp); a,b,e,Q,E2=tide(kap*rho*P.p**2); return rho,rho*l*abs(uh)**2,rho**2*(b+l*a),rho**2*e
    up,um=vals(d),vals(-d); rho=point(P,th,u0*P.k)[2]; l=1/(1+2*rho*Pp); a,b,e,Q,E2=tide(kap*rho*P.p**2); w2=abs(u0)**2; nu=re(u0*conj(ei))
    L=1-u0.imag+l*l*w2/2+4*Pp**2*rho**2*l*(a+b-2*rho*Pp*l*a); rt=rho*(sin(chi)-l*nu)/L; f=(rt,l*l*w2*rt+2*rho*l*nu,rho*rt*(Q+l*b-2*rho*Pp*l*l*a),rho*rt*E2)
    for nm,x,y,z in zip(('rho','E','M1','M2'),up,um,f): m[nm]=max(m[nm],abs((x-y)/(2*d)-z))
print('largest differences:',{k:mp.nstr(v,2) for k,v in m.items() if k!='L5'})
