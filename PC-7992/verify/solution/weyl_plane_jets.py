"""Exact jet evaluation on Cartesian plane waves in a flat Carter metric."""
from itertools import combinations_with_replacement
from math import comb, factorial

import numpy as np


class Taylor:
    """Ordinary Taylor coefficients along one straight Carter coordinate line."""
    def __init__(self, order, p):
        self.n = order+1
        self.p = p

    def constant(self, a):
        a = np.asarray(a, dtype=np.int64).reshape(-1)
        out = np.zeros((self.n, len(a)), dtype=np.int64)
        out[0] = a % self.p
        return out

    def linear(self, a, b):
        out = self.constant(a)
        out[1] = np.asarray(b) % self.p
        return out

    def mul(self, a, b):
        out = np.zeros((self.n, max(a.shape[1], b.shape[1])), dtype=np.int64)
        for j in range(self.n):
            out[j:] += a[j]*b[:self.n-j]
        return out % self.p

    def inv(self, a):
        out = self.constant([pow(int(c),-1,self.p) for c in a[0]])
        for j in range(1,self.n):
            out[j] = -out[0]*np.sum(a[1:j+1]*out[j-1::-1],axis=0)%self.p
        return out

    def exp_without_constant(self, a):
        out = np.zeros_like(a)
        out[0] = 1
        da = np.arange(1,self.n)[:,None]*a[1:]
        for j in range(1,self.n):
            out[j] = pow(j,-1,self.p)*np.sum(da[:j]*out[j-1::-1],axis=0)%self.p
        return out


def labels(count, prime, seed):
    rng = np.random.default_rng(seed)
    time, lam, w, z, polar = rng.integers(1,prime,size=(5,count),dtype=np.int64)
    cT, cW, cP = (1-polar*polar)%prime, (1+polar*polar)%prime, 2*polar%prime
    assert not np.any((-cT*cT+cW*cW-cP*cP)%prime)
    inv2lam = np.array([pow(2*int(v),-1,prime) for v in lam],dtype=np.int64)
    return time, lam, w, z, cT, cW, cP, inv2lam


def directional_rows(taylor, mode, dy, dp, dw, r0=4, twice_y0=3):
    T = taylor
    p = T.p
    time, lam, w0, z0, cT, cW, cP, inv2lam = mode
    half = pow(2,-1,p)
    r = T.linear(r0,1)
    y = T.linear(twice_y0*half%p,dy)
    ir, iy = T.inv(r),T.inv(y)
    u = T.mul(r,y)
    slope = T.mul(y,ir)
    y2 = T.mul(y,y)
    v = half*(T.mul(r,iy)-slope)%p
    vr = half*(iy+T.mul(slope,ir))%p
    vy = -half*(ir+T.mul(T.mul(r,iy),iy))%p
    w = T.linear(w0,-lam*dw)
    z = T.linear(z0,lam*dp)
    ku = (T.constant(time*time)-T.mul(w,w)+T.mul(z,z))*inv2lam%p
    psi = T.exp_without_constant((T.mul(u,ku)+v*lam)%p)
    transverse = (T.constant(cT*time)+cW*w+cP*z)%p
    kL = (T.constant(time)-T.mul(y,ku)-vr*lam+T.mul(slope,z))%p
    hL = (-T.mul(y,transverse)+T.constant(lam*cT)+slope*(lam*cP%p))%p
    km = [(-y2*time+T.mul(u,z))%p,(T.mul(r,ku)+vy*lam)%p,T.mul(u,w)]
    hm = [(-y2*cT+u*cP)*lam%p,T.mul(r,transverse),-u*(lam*cW%p)%p]
    b = [(T.mul(kL,h)-T.mul(k,hL))%p for k,h in zip(km,hm)]
    return [T.mul(T.mul(b[i],b[j]),psi)
            for i,j in list(combinations_with_replacement(range(3),2))[:-1]]


def jet_matrix(order, cap, p, count, seed=7992102):
    T = Taylor(order,p)
    mode = labels(count,p,seed)
    time_power = [np.ones(count,dtype=np.int64)]
    for _ in range(cap):
        time_power.append(time_power[-1]*mode[0]%p)
    num = 5*sum(comb(order-j+4,4) for j in range(cap+1))
    data = np.empty((num,count),dtype=np.uint16)
    row = 0
    for total in range(order+1):
        for dy in range(total+1):
            for dp in range(total-dy+1):
                dw = total-dy-dp
                values = directional_rows(T,mode,dy,dp,dw)
                for j in range(total,order+1):
                    d = np.array([v[j] for v in values])*(factorial(j)%p)%p
                    for i in range(min(cap,order-j)+1):
                        data[row:row+5] = d*time_power[i]%p
                        row += 5
    assert row == num
    return data
