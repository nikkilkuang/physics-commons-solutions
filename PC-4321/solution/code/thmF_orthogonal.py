#!/usr/bin/env python3
"""Algebra behind the orthogonal integrability (F12) in part F.6 (numerical linear algebra with random data, 5 dimensions).
Data: random Lorentzian metric, three random vectors X1,X2,X3 (also with a degenerate span), random 2-form F with F(Xi,Xj)=0 and (*F)(X1,X2,X3)=0.
Checks: (1) Y^X1^X2^X3=0 for the 1-form Y_a=F_{ar}F_b^r X^b, X in the span (Ricci term); (2) i_X3 i_X2 i_X1 (F^F)=0 (Chern-Simons term);
control: without the condition (*F)(X1,X2,X3)=0 the first expression is not zero.  All values are relative to the sum of the absolute values of the terms."""
import numpy as np, itertools
rng=np.random.default_rng(1); LC=np.zeros((5,)*5)
for q in itertools.permutations(range(5)): LC[q]=round(np.linalg.det(np.eye(5)[list(q)]))
def test(null,second):
    e=rng.normal(size=(5,5)); g=e.T@np.diag([-1,1,1,1,1.])@e; gi=np.linalg.inv(g); X=rng.normal(size=(3,5))
    if null:                                            # degenerate span: X1 null and orthogonal to X2, X3
        E=np.linalg.inv(e); k=E@np.array([1,1,0,0,0.]); X=np.array([k,E@np.r_[0,0,rng.normal(size=3)]+.3*k,E@np.r_[0,0,rng.normal(size=3)]-.7*k])
    sq=np.sqrt(-np.linalg.det(g)); star=lambda F: sq*np.einsum('abcde,de->abc',LC,gi@F@gi.T)/2
    B=[]
    for i,j in itertools.combinations(range(5),2): b=np.zeros((5,5)); b[i,j]=1; b[j,i]=-1; B.append(b)
    A=[[X[a]@b@X[c] for b in B] for a,c in ((0,1),(0,2),(1,2))]+([[np.einsum('abc,a,b,c',star(b),*X) for b in B]] if second else [])
    N=np.linalg.svd(np.array(A))[2][len(A):]; F=sum(c*b for c,b in zip(N.T@rng.normal(size=len(N)),B)); Xl=X@g
    a=np.abs; ric=max((a(np.einsum('abcde,a,b,c,d->e',LC,F@gi@F.T@x,*Xl))/np.einsum('abcde,a,b,c,d->e',a(LC),a(F)@a(gi)@a(F.T)@a(x),*a(Xl))).max() for x in X)
    f=lambda L,F,X: np.einsum('bcde,b,c,d->e',np.einsum('abcde,a->bcde',L,np.einsum('abcde,bc,de->a',L,F,F)),*X); return ric,(a(f(LC,F,X))/f(a(LC),a(F),a(X))).max()
for null in (False,True):
    r=[test(null,True) for _ in range(200)]; c=[test(null,False)[0] for _ in range(200)]
    print('degenerate span' if null else 'generic span','| Ricci term %.0e, Chern-Simons term %.0e'%tuple(np.max(r,0)),'| control (median) %.0e'%np.median(c),'|',bool(np.max(r)<1e-9 and np.median(c)>1e-3))
