# sanity of rlib against mpmath integrals/definitions
import sys; sys.path.insert(0,'reviews/scripts4')
from rlib import *
import mpmath as mp
mp.mp.dps=30
def mpc(z): return mp.mpc(complex(z))
import random
random.seed(1)
def V(s,t): return mp.gamma(1-s)*mp.gamma(1-t)/mp.gamma(1-s-t)
def Amp(s,t): return V(s,t)*mp.hyp2f1(-s,-t,1-s-t,mp.mpf(1)/4)
def Bmp(s,t): return (Amp(s,t-1)-Amp(s,t))/s
def MI(s,t): return ((s+.5)*(t+.5)+1)*Amp(s,t)+Bmp(s,t)
def bet(s): return mp.quad(lambda z: z**(-s)/(1+z),[0,1])
def ff(s): return mp.quad(lambda z: z**(-s)*(1-z)**(-mp.mpf(7)/2)*mp.exp(-z/(1-z)),[0,.5,1])
def MII(s,t): return (s+.5)*(t+.5)*(V(s,t)+bet(s)/4+bet(t)/4)+(ff(s)+ff(t)-ff(-mp.mpf(1)/2))/100
m1=m2=0
for _ in range(12):
    s=mp.mpc(random.uniform(-3,.8),random.uniform(-2,2)); t=mp.mpc(random.uniform(-3,.8),random.uniform(-2,2))
    ga=mp.gamma(1-s)*mp.gamma(1-t)
    a=NI(acb(s.real,s.imag),acb(t.real,t.imag)); b=MI(s,t)/ga
    m1=max(m1,abs(complex(a)-complex(b))/abs(complex(b)))
    a=NII(acb(s.real,s.imag),acb(t.real,t.imag)); b=MII(s,t)/ga
    m2=max(m2,abs(complex(a)-complex(b))/abs(complex(b)))
print('max rel diff N_I',m1,' N_II',m2)
