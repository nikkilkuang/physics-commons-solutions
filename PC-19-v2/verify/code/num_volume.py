"""Numerical test of (3.19) and of the quantities in Proposition 8 (solution.md 3.9), not used in the proof.  usage: num_volume.py   (about 40 s)
Part 1: Boehm's solutions (rotationally symmetric, lambda = 4, mu = 1, by shooting): int_D N dA = 4 int_D u^2 N dA = int_axis u^2 ds, volume, largest u on the axis, length of the axis.
Part 2: the stored non-LCF wedge states at M = 4 (lambda = mu = 2, one singular circle): int N dA = int u^2 N dA = (1/2) int_axis u^2 ds on one half wedge; the last digits are limited by the states and by the cut at |S| = 14."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
lam=4.
def rhs(t,y):
    a,ap,b,bp,I1,I2,I3=y
    return [ap,(1-ap*ap)/a-2*ap*bp/b-lam*a,bp,(1-bp*bp)/b-2*ap*bp/a-lam*b,a*a,a*a*b*b,b*b]   # N = a sin(al), dA = a dt dal ; int sin = 2
def run(b0):
    t0=1e-4*b0; bpp=(1-lam*b0*b0)/b0/3; app3=None
    # a = t + a3 t^3/6, b = b0 + bpp t^2/2 ; from -2a''/a-2b''/b = lambda: a3 = -(lam/2+bpp/b0)
    a3=-(lam/2+bpp/b0)
    y0=[t0+a3*t0**3/6,1+a3*t0**2/2,b0+bpp*t0**2/2,bpp*t0,t0**3/3,b0**2*t0**3/3,b0**2*t0]
    ev=lambda t,y:y[1]; ev.direction=-1; ev.terminal=True      # a' = 0: equator
    s=solve_ivp(rhs,[t0,4],y0,rtol=1e-12,atol=1e-14,events=ev,method='DOP853'); return s
def F(b0): s=run(b0); return s.y[3,-1]                       # b' at the equator, 0 for the mirror symmetric solutions
g=np.exp(np.linspace(np.log(0.4999),np.log(2e-5),500)); v=[F(q) for q in g]; roots=[]
for p,q,x,y in zip(g[:-1],g[1:],v[:-1],v[1:]):
    if x*y<0: roots.append(brentq(F,q,p,xtol=1e-15,rtol=1e-14))
print('b(0)          Vol        int_D N    4 int u^2 N  int_axis u^2  max_axis u  L(axis)')
for b0 in [0.5]+roots:
    s=run(b0); a,ap,b,bp,I1,I2,I3=s.y[:,-1]; T=s.t[-1]
    # whole sphere = 2 halves; int over al of sin = 2; axis = two meridians
    A=2*2*I1; B=4*2*2*I2; C=2*2*I3
    print('%.6e  %.6f  %.8f %.8f %.8f   %.5f   %.5f'%(b0,2*np.pi*A,A,B,C,s.y[2].max(),4*T))
print('sine-cone: Vol 2pi^2/3 = %.6f, int = pi/3 = %.8f, max u = %.5f, L = %.5f'%(2*np.pi**2/3,np.pi/3,3**-.5,2*np.pi))
import os, sys, glob, pickle
os.environ.setdefault('OMP_NUM_THREADS','2'); here=os.path.dirname(os.path.abspath(__file__)); sys.argv=['x']
from verify_full import fields
from ddwedge import DD
def scal(D,c,S,C):
    g,ph=fields(D,c,S,C); return np.exp(-4*ph)*g[0],np.exp(-2*ph)*np.sqrt(np.maximum(g[2],0)),np.exp(ph)
xg,wg=np.polynomial.legendre.leggauss(24)
def panels(a,b,n):
    e=np.linspace(a,b,n+1); x=np.concatenate([(p+q)/2+(q-p)/2*xg for p,q in zip(e[:-1],e[1:])]); w=np.concatenate([(q-p)/2*wg for p,q in zip(e[:-1],e[1:])]); return x,w
print('state                     K        int N dA    int u^2 N dA  (1/2) int_axis u^2 ds     (lambda = mu = 2; one half wedge)')
for f in sorted(glob.glob(os.path.join(here,'..','data','wedge_*_lev1.pkl'))):
    s=pickle.load(open(f,'rb')); D=DD(**s['spec']); c=s['c']
    S,ws=panels(-14,14,56); C,wc=panels(0,np.pi/2,6); SS,CC=np.meshgrid(S,C,indexing='ij'); W=np.outer(ws,wc).ravel(); H,N,u=scal(D,c,SS.ravel(),CC.ravel())
    A=(W*H*N).sum(); B=(W*H*N*u*u).sum(); Ha,_,ua=scal(D,c,S,np.full_like(S,np.pi/2)); G=0.5*(ws*np.sqrt(Ha)*ua**2).sum()
    print('%-24s %.5f  %.8f  %.8f  %.8f'%(os.path.basename(f),s['K'],A,B,G))
