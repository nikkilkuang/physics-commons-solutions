"""Verify geometric product-cone cuts with rational coefficients in dimension five."""
import argparse
from collections import Counter
from fractions import Fraction as Q
import json
from pathlib import Path
from math import gcd

import numpy as np
import sympy as sp
from scipy.optimize import linprog

from chart_intersection import base
from chart_lenses import data
from check_chart_intersections import geometry, primitive
from check_simultaneous_charts import FOLDER


A = Q(39, 32)
D = 2**20
UNIT = 39**2 * D**2


def as_integer(value):
    f = Q(value) * UNIT
    assert f.denominator == 1
    return f.numerator


def canonical(vectors):
    result = set()
    for row in vectors:
        v = tuple(map(int, row))
        lead = next(x for x in v if x)
        result.add(v if lead > 0 else tuple(-x for x in v))
    return np.array(sorted(result), np.int64)


class Replay:
    def __init__(self, names, W):
        self.W = W
        self.names = names
        _, _, rays, opposite, mean, _ = data(names, W)
        W0 = sp.Matrix(W)
        assert abs(W0.det()) == 1
        for name, observed in zip(names, (rays, opposite @ W.T)):
            actual = geometry(name)[1]
            assert len(observed) == actual.rows
            assert all(gcd(*map(int,row)) == 1 for row in observed)
            assert set(map(primitive, actual.tolist())) == set(map(primitive, observed.tolist()))
        self.v, self.z = rays.astype(object), opposite.astype(object)
        self.n, self.m = len(rays), len(opposite)
        # These banks choose test vectors. Validity only requires integrality
        # and a nonzero vector, independently of any ordering by a float.
        b = canonical(np.concatenate((base(names[0])[4],opposite)))
        e = canonical(np.concatenate((base(names[1])[4] @ W,rays)))
        self.bank = [b[np.argsort(((b @ mean)*b).sum(axis=1))],
                     e[np.argsort(((e @ np.linalg.inv(mean))*e).sum(axis=1))]]
        self.dots = self.v @ self.z.T

    def length(self, side, i):
        t = self.bank[side][i].astype(object)
        assert any(t)
        return ((self.v if side == 0 else self.z) @ t)**2

    def verify(self, cert):
        n,m = self.n,self.m
        v,z = self.v,self.z
        nu = np.array(cert['equalities'],object).reshape(5,5)
        assert all(type(x) is int for x in nu.flat)
        const = -int(np.trace(nu))*UNIT
        x,y = np.zeros(n,object),np.zeros(m,object)
        xy = self.dots*(v @ nu @ z.T)*UNIT
        tags = Counter()
        total = 0
        for tag,w in cert['weights']:
            assert type(w) is int and w > 0
            t = tag[0]
            tags[t] += 1
            total += w
            u = UNIT*w
            if t == 'trace':
                (x,y)[tag[1]][:] -= u
                const += w*as_integer(5/A)
            elif t == 'product':
                xy -= u
                const += w*as_integer(25/A**2)
            elif t == 'condtrace':
                side,j = tag[1:]
                if side == 0:
                    y[j] += w*as_integer(5/A)
                    xy[:,j] -= u
                else:
                    x[j] += w*as_integer(5/A)
                    xy[j,:] -= u
            elif t == 'leverage':
                side,j = tag[1:]
                const += u
                if side == 0:
                    xy[j,:] -= u*self.dots[j,:]**2
                else:
                    xy[:,j] -= u*self.dots[:,j]**2
            elif t in ('len','condlen'):
                side,i = tag[1:3]
                row = self.length(side,i)
                if t == 'len':
                    (x,y)[side][:] += u*row
                    const -= w*as_integer(A)
                elif side == 0:
                    j = tag[3]
                    xy[:,j] += u*row
                    y[j] -= w*as_integer(A)
                else:
                    j = tag[3]
                    xy[j,:] += u*row
                    x[j] -= w*as_integer(A)
            elif t == 'rlt':
                s,r = self.length(0,tag[1]),self.length(1,tag[2])
                xy += u*s[:,None]*r
                x -= w*as_integer(A)*s
                y -= w*as_integer(A)*r
                const += w*as_integer(A*A)
            elif t == 'pair_psd':
                p,q = np.array(tag[1],object).reshape(2,5)
                scale = u//(D*D)
                x += scale*(v@p)**2
                y += scale*(z@q)**2
                const += 2*scale*int(p@q)
            elif t == 'tensor':
                sgn,J = tag[1],np.array(tag[2],object)
                assert abs(sgn) == 1
                scale = u//(D*D)
                xy += scale*(v@J@z.T)**2
                const -= scale*sgn*int(np.trace(J@J))
            elif t == 'det':
                side,J,k = tag[1],sp.Matrix(tag[2]),tag[3]
                assert J == J.T and all(J[:i,:i].det()>0 for i in range(1,6))
                assert 0 <= Q(k,2**35)**5 <= 5**5*Q(J.det(),D**5)
                V = (v,z)[side]
                (x,y)[side][:] += (u//D)*((V@np.array(J.tolist(),object).astype(object))*V).sum(axis=1)
                const -= k*(u//(2**35))
            else:
                raise ValueError(t)
        # Every primal or dual ray coefficient is <= 1/a. All three
        # variable arrays have nonnegative entries. Maximization is exact.
        pos = lambda b: sum(max(int(i),0) for i in b.flat)
        upper = (const+(pos(x)+pos(y))/A+pos(xy)/(A*A))/UNIT
        return upper/max(1,total), tags

    def equality_separation(self):
        # Find a matrix separating I from the box image for the products.
        E = np.array([self.dots[i,j]*np.outer(v,z).ravel()
                      for i,v in enumerate(self.v) for j,z in enumerate(self.z)],float).T
        I = np.eye(5).ravel()
        rows = np.vstack((E,-E))
        L = np.column_stack((rows,-np.ones(50)))
        obj = np.r_[np.zeros(E.shape[1]),1.]
        r = linprog(obj,A_ub=L,b_ub=np.r_[I,-I],bounds=[(0,1/float(A*A))]*E.shape[1]+[(0,None)])
        assert r.success
        if r.fun < 1.e-8:
            return None
        v = r.ineqlin.marginals[:25]-r.ineqlin.marginals[25:]
        for sign in (1,-1):
            cert = dict(equalities=np.rint(sign*2**46*v).astype(np.int64).tolist(),weights=[])
            up,_ = self.verify(cert)
            if up < 0:
                return cert
        return None


def run(names):
    tag = '_'.join(names)
    rows = json.loads((FOLDER/(tag+'_1521-1024.json')).read_text())['survivors']
    first = json.loads((FOLDER/(tag+'_intersection_audit.json')).read_text())['records']
    previous = FOLDER/(tag+'_joint_geometry')
    output,extras,failed = {},{},[]
    counts = Counter()
    for i,row in enumerate(rows):
        if str(i) in first:
            continue
        rec = json.loads((previous/f'{i}.json').read_text())
        if rec['status'] not in ('excluded','solver'):
            continue
        replay = Replay(names,np.array(row['basis'],np.int64))
        cert = rec.get('certificate')
        if cert is None:
            cert = replay.equality_separation()
            if cert is None:
                failed.append([i,'no equality separator'])
                continue
            extras[str(i)] = cert
        upper,tags = replay.verify(cert)
        if upper >= 0:
            failed.append([i,str(upper)])
            continue
        counts.update(tags)
        output[str(i)] = str(upper)
    return dict(pair=names,trace=len(rows),hulls=len(first),excluded=len(output),records=output,
                equality_only=extras,failed=failed,counts=dict(counts),
                remaining=[i for i in range(len(rows)) if str(i) not in first and str(i) not in output])


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('pair',nargs=2)
    args = p.parse_args()
    result = run(args.pair)
    (FOLDER/('_'.join(args.pair)+'_joint_audit.json')).write_text(json.dumps(result,separators=(',',':'))+'\n')
    print(args.pair,result['excluded'],len(result['equality_only']),len(result['remaining']),result['failed'],flush=True)
