"""Kernel properties of Theorem 3 (tensorial model) for EVERY L >= 257: values at L = 512 plus explicit bounds of the discretisation error (method: kernel_large_L.py, here without orientation).
On-site values a0=-G_xx(0), c0=-G_xy,xy(0) and the elements at b1=(1,0) are sums (1/N) sum_k g(k) cos(k.m), g=-(X-Y)^2/(X+Y)^2 or -4XY/(X+Y)^2, X=2-2cos k_x, Y=2-2cos k_y, grid spacing h=2 pi/L.
Calligraphic G(b1) = diag(G_xx(b1)/a0, G_xy,xy(b1)/c0) (the cross element vanishes by symmetry); ||G|| <= sup_k norm of [[gxx/a0, 2 gx],[2 gx, gyy/c0]].   usage: kernel_tensor_large_L.py"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, tens, kernel_large_L as K
from numpy.polynomial import chebyshev as Ch
pi=np.pi; L1,REF=257,512
def polar(g):
    """envelopes A0,A1,A2(rho) of g(rho,theta)"""
    C=Ch.chebfit(K.x,g(K.R*K.x[:,None],K.t[None,:]),K.nr-1); D=[]; n=np.fft.fftfreq(K.nt,1/K.nt)
    for k in range(3): f=np.fft.fft(Ch.chebval(K.rr,C if k==0 else Ch.chebder(C,k)/K.R**k).T,axis=1); D.append([np.fft.ifft((1j*n)**j*f,axis=1).real for j in range(3)])
    r=K.rho; return K.env([np.abs(D[0][0]).max(1),np.sqrt((r*D[1][0])**2+D[0][1]**2).max(1),K.nrm2(r**2*D[2][0],r*D[1][1]-D[0][1],r*D[1][0]+D[0][2]).max(1)])
S=K.Sx
def parts(r,t): c,s=np.cos(t)**2,np.sin(t)**2; A,B=c*S(r*np.cos(t)),s*S(r*np.sin(t)); return A,B
gxx=lambda r,t:-((lambda A,B:(A-B)**2/(A+B)**2)(*parts(r,t))); gyy=lambda r,t:-((lambda A,B:4*A*B/(A+B)**2)(*parts(r,t)))
h0=2*pi/L1; rho0=pi/16; d,use,rmin=K.d,K.use,K.rmin; assert abs(K.h0-h0)<1e-12       # box enlargement of kernel_large_L = one cell here
def bound(E,L,w1,w2):
    h=2*pi/L; n0=rho0/h+1; s2=4*(pi**2/3+.5+pi/2*np.log(np.sqrt(2)*n0)); s1=4*h*(2*(1+np.log(n0))+2*np.log(1+np.sqrt(2))*n0); a=K.at(E,K.rmax); b=K.at(E,np.sqrt(2)*(rho0+h0))
    far=(d*d*(a[2]/rmin**2+2*a[1]*w1/rmin+a[0]*w2))[use].sum(); return ((h*h/12)*(far+b[2]*s2+2*b[1]*w1*s1+b[0]*w2*4*(h*n0)**2)+7*h*h*b[0])/(4*pi**2)
def vals(L): n=2*pi*np.fft.fftfreq(L); X,Y=np.meshgrid(2-2*np.cos(n),2-2*np.cos(n),indexing='ij'); q=(X+Y)**2; q[0,0]=1; a=-(X-Y)**2/q; c=-4*X*Y/q; cs=np.cos(n)[:,None]; return -a.mean(),-c.mean(),(a*cs).mean(),(c*cs).mean()
if __name__=='__main__':
    Ex,Ey=polar(gxx),polar(gyy); e=[bound(E,L1,w,w)+bound(E,REF,w,w) for w in (0,1) for E in (Ex,Ey)]; v=vals(REF); t=vals(L1)
    print('bounds of |value(L)-value(512)| for L>=257: a0 %.5f, c0 %.5f, Gxx(b1) %.5f, Gxy,xy(b1) %.5f;  true differences at L=257:'%tuple(e),np.round(np.abs(np.array(t)-v),6)); print('values at L=512:',np.round(v,5))
    a0,c0,g1,g2=v; lo=lambda g,i,z,j:(abs(g)-e[i])/(z+e[j]); hi=lambda g,i,z,j:(abs(g)+e[i])/(z-e[j]); print('singular values of G(b1) for every L>=257: in [%.4f,%.4f] and [%.4f,%.4f]'%(lo(g1,2,a0,0),hi(g1,2,a0,0),lo(g2,3,c0,1),hi(g2,3,c0,1)))
    G=tens.kernel(REF,'cs1','comp5'); chk=(G[0][1,0],G[1][1,0],G[2][1,0]); print('check against tens.kernel (L=512):',np.round(chk,5),np.round((g1/a0,0,g2/c0),5))
    r=np.r_[1e-6,np.geomspace(1e-3,K.R,400)][:,None]; th=np.linspace(0,pi/2,721)[None,:]; x,y=r*np.cos(th),r*np.sin(th); ok=(x<=pi+1e-9)&(y<=pi+1e-9); X,Y=4*np.sin(x/2)**2,4*np.sin(y/2)**2; q=(X+Y)**2; A=(X-Y)**2/q/a0; B=4*np.sin(x)*np.sin(y)*(X-Y)/q; C=4*X*Y/q/c0
    nm=(.5*(A+C)+np.sqrt(.25*(A-C)**2+B**2))[ok].max(); rel=max(e[0]/(a0-e[0]),e[1]/(c0-e[1])); print('||G|| <= %.4f*(1+%.4f) = %.4f for every L>=257'%(nm,rel,nm*(1+rel)))
