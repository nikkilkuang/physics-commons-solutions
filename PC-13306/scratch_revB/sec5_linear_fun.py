import numpy as np
from scipy.special import gamma, kv
def sym(al):
    a = -np.sqrt(np.pi)*gamma(al-.5)/gamma(al)
    return a, (lambda k: 2*gamma(1-2*al)*np.sin(np.pi*al)*k**(2*al-1)), (lambda k: 2*np.sqrt(np.pi)/gamma(al)*(k/2)**(al-.5)*kv(.5-al, k))
def Amat(k, al, t1, t2):
    a,p,q = sym(al); return np.array([[t1*p(k), -t2*q(k)],[t1*q(k), -t2*p(k)+(t1+t2)*a]])
