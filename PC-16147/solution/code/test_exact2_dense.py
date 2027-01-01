"""Dense matrix of the exact one-bounce operator T(k), column by column (used by the tests)."""
import numpy as np
def dense(X,k):
    X.setk(k); n=X.n; V=np.zeros((X.dim,X.M+1,X.L+1,n),complex)
    for i,(v,m,l) in enumerate(X.free): V[v,m,l,i]=1
    Y=X.apply(V); idx=tuple(np.array(X.free).T); return Y[idx]
