"""Spacetime jets of actual local five-dimensional separated curvature modes."""
from math import factorial
import random
import numpy as np
from flint import nmod_mat
from check_jets import multiindices


class Angular:
    def __init__(self, prime, order, x, spin_sum, spin_product):
        self.p,self.n=prime,max(3,order)+3
        self.S,self.c=spin_sum,spin_product
        self.eye=np.eye(5,dtype=np.int64)
        self.x=self.const(x)
        self.x[1]=1
        self.one=self.const(1)
        self.Xi=np.diag([2,-2,1,-1,0])
        self.X2=self.Xi@self.Xi
        self.ix=self.inv(self.x)
        self.x2=self.mul(self.x,self.x)
        self.ix2=self.mul(self.ix,self.ix)
        self.ix3=self.mul(self.ix,self.ix2)
        self.ix4=self.mul(self.ix2,self.ix2)
        self.Y=(self.const(spin_sum)-self.x2-spin_product**2*self.ix2)%prime
        self.iY=self.inv(self.Y)
        self.Yp=self.deriv(self.Y)
        self.half=pow(2,-1,prime)
        ylog=self.mul(self.Yp,self.iY)
        self.lp=(self.ix+self.half*ylog)%prime
        self.lm=(self.ix-self.half*ylog)%prime
        root=self.sqrt_one(self.Y*pow(int(self.Y[0]),-1,prime)%prime)
        root0=int(self.Y[0])*self.half%prime
        f1=np.array([[0,0,2,0,0],[0,0,0,2,0],[-root0,0,0,0,3*root0*self.half%prime],
                     [0,-root0,0,0,3*root0*self.half%prime],[0,0,-2,-2,0]],dtype=np.int64)
        self.f1=self.scale(root,f1)
        self.c1=(self.Xi@self.f1-self.f1@self.Xi)%prime
        self.c2=(self.X2@self.f1-self.f1@self.X2)%prime
        self.j1=(self.scale(self.Yp+self.mul(self.Y,self.ix),self.eye)
                 -2*self.c*self.times(self.ix2,self.f1))%prime
        self.V=-self.times(self.iY,self.j1)%prime
        self.f0fixed=(self.scale(self.c*self.ix2,6*self.eye-2*self.X2)+self.half*(
                      self.times(self.lp,self.f1)+self.times(self.lm,self.c2)))%prime
        self.Yx=self.mul(self.Y,self.ix2)
        self.jfixed=(self.scale(-3*self.S*self.ix2-3*self.c**2*self.ix4-3*self.Yx,self.eye)
                  +self.scale(self.Yx-self.half**2%prime*self.mul(self.mul(self.Yp,self.Yp),self.iY),self.X2)
                  -self.times(self.ix2,self.scale(self.mul(root,root),f1@f1%prime))
                  +self.c*self.times(self.ix2,self.times(self.lm,self.f1)+self.times(self.lp,self.c2)))%prime
    def const(self,a):
        z=np.zeros(self.n,dtype=np.int64);z[0]=a%self.p;return z
    def scale(self,f,M):
        return f[:,None,None]*M%self.p
    def mul(self,a,b):
        return np.convolve(a,b)[:self.n]%self.p
    def times(self,a,B):
        out=np.zeros_like(B)
        for j in range(self.n):
            out[j:]+=a[j]*B[:self.n-j]
        return out%self.p
    def inv(self,a):
        v=self.const(pow(int(a[0]),-1,self.p))
        for j in range(1,self.n):
            v[j]=-(a[1:j+1]@v[j-1::-1])*v[0]%self.p
        return v
    def sqrt_one(self,a):
        assert a[0]==1
        v=self.one.copy()
        for j in range(1,self.n):
            middle=sum(v[i]*v[j-i] for i in range(1,j))
            v[j]=(a[j]-middle)*self.half%self.p
        assert np.array_equal(self.mul(v,v),a)
        return v
    def deriv(self,a):
        return np.r_[a[1:]*np.arange(1,self.n),0]%self.p
    def eigendata(self,matrix):
        p=self.p
        K,count=nmod_mat(matrix.tolist(),p).nullspace()
        if count!=2:
            return None
        initial=np.array(K.tolist(),dtype=np.int64)[:,:2]
        assert not np.any(matrix@initial%p)
        return initial
    def cauchy(self,ell,nu,omega,kw,kp,order):
        p=self.p
        wy=(-omega*self.x2-self.const(kp)+self.c*kw*self.ix2)%p
        w=self.mul(wy,self.iY)
        f0=(self.f0fixed+self.scale(kw*self.ix,self.Xi)+self.times(w,self.c1))%p
        scalar=-self.mul(w,wy)-self.const(self.S*omega**2+2*kp*omega)-kw**2*self.ix2
        gx=self.mul(w,self.Yp)+2*self.c*kw*self.ix3+4*omega*self.x
        j0=(self.jfixed+self.scale(scalar,self.eye)+self.scale(gx,self.Xi)
            -2*self.times(self.mul(self.ix2,self.c*w+self.const(kw)),self.c1))%p
        lam=(ell-self.S*omega**2-2*kp*omega)%p
        U=self.times(self.iY,self.scale(self.const(lam),self.eye)-j0)
        matrix=np.block([[f0[0],self.f1[0]],
                  [f0[1]+self.f1[0]@U[0],f0[0]+self.f1[1]+self.f1[0]@self.V[0]]])
        matrix=(matrix-nu*np.eye(10,dtype=np.int64))%p
        initial=self.eigendata(matrix)
        if initial is None:
            return None
        values=[initial[:5],initial[5:]]
        for j in range(order-1):
            rhs=sum(U[i]@values[j-i]+(j-i+1)*(self.V[i]@values[j-i+1]) for i in range(j+1))
            values.append(pow((j+2)*(j+1),-1,p)*(rhs%p)%p)
        for j in range(order):
            rem=sum(f0[i]@values[j-i]+(j-i+1)*(self.f1[i]@values[j-i+1])
                    for i in range(j+1))-nu*values[j]
            assert not np.any(rem%p)
        return np.array(values)


def samples(order,p,spin_sum,spin_product,mass,r0,y0,count, time_degree=None, include_product=False):
    imag=next(i for i in range(1,p) if i*i%p==p-1)
    angular=Angular(p,order,y0,spin_sum,spin_product)
    radial=Angular(p,order,imag*r0%p,spin_sum-mass,spin_product)
    indices=np.array([a for m in range(order+1) for a in multiindices(5,m) if time_degree is None or a[0]<=time_degree],dtype=np.int64)
    output=np.empty((5*len(indices),4*count),dtype=np.uint16)
    if include_product:
        products=np.empty((25,4*count),dtype=np.uint16)
    rng=random.Random(7992101)
    used=0
    while used<count:
        omega,kw,ell,nu=[rng.randrange(1,p) for _ in range(4)]
        kp=(-nu*(nu**2+4*ell)*(nu**2+ell-3)+6*omega*kw*(7*nu**2+4*ell)
             -144*spin_product*omega**2)*pow(72*omega*nu,-1,p)%p
        alpha=(ell+nu**2*pow(4,-1,p))*pow(3*omega,-1,p)%p
        beta=(kw*alpha-2*spin_product)*pow(nu,-1,p)%p
        if not alpha or not beta or (alpha*alpha-4*beta)%p==0:
            continue
        if any((x*x+alpha*x+beta)*(x*x-alpha*x+beta)%p==0 for x in [y0,imag*r0%p]):
            continue
        args=ell,nu,omega,kw,kp,order
        A=angular.cauchy(*args); R=radial.cauchy(*args)
        if A is None or R is None:
            continue
        # Carter interchange s=2 A++ / Y at x=i r.
        radial_values=2*radial.times(radial.iY, np.pad(R[:,0,:],((0,radial.n-len(R)),(0,0)))[:,None,:])[:order+1,0,:]%p
        # Two separate angular and radial initial data survive the scalar readout.
        if (radial_values[0,0]*radial_values[1,1]-radial_values[0,1]*radial_values[1,0])%p==0:
            continue
        fact=np.array([factorial(j)%p for j in range(order+1)])
        rder=np.array([int(fact[j])*pow(imag,j,p)*radial_values[j]%p for j in range(order+1)])
        ader=A[:order+1]*fact[:,None,None]%p
        cyclic=np.ones(len(indices),dtype=np.int64)
        spatial_kp=kp if time_degree is None else kp+spin_sum*omega
        spatial_kw=kw if time_degree is None else kw+spin_product*omega
        for axis,freq in [(0,-imag*omega),(3,imag*spatial_kp),(4,imag*spatial_kw)]:
            powers=np.array([pow(freq,j,p) for j in range(order+1)])
            cyclic=cyclic*powers[indices[:,axis]]%p
        v=cyclic[:,None,None,None]*rder[indices[:,1],None,:,None]%p
        v=v*ader[indices[:,2],:,None,:]%p
        output[:,4*used:4*used+4]=v.reshape(-1,4)
        if include_product:
            products[:,4*used:4*used+4]=(R[0,:,None,:,None]*A[0,None,:,None,:]%p).reshape(25,4)
        used+=1
    if include_product:
        return output,indices,products
    return output,indices
