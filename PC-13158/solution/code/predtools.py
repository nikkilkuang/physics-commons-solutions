"""Helpers for predictions of sizes (even N, rows L) that are left out of a fit or do not exist yet: placeholder entries, the number that enters the fit at a given temperature, and a polynomial in 1/size through the last six sizes <= 20 as a theory-free comparison."""
import numpy as np
from at7 import sizes,fval,val,DIA,ROW
def dummy(X,xi,n,size,lnk):
    m=max(k for k in sizes(X,xi) if k<n); X[(xi,n)]={t:{**d,size:n,lnk:d[lnk]*n/m} for t,d in X[(xi,m)].items()}
def value(D,X,xi,g,n,k,T,f0):
    """the number that enters the fit at temperature T: level or K*(f-f0)"""
    if k=='c': return (12 if g=='diag' else 6)*n*n/np.pi*(float(fval(D,xi,X[(xi,n)],g,T)[0])-f0)
    return float(val(X[(xi,n)],(DIA if g=='diag' else ROW)[k],T)[0])
def poly(D,X,xi,g,n,k,T,f0):
    ns=[m for m in sizes(X,xi) if m<=20][-6:]; y=[value(D,X,xi,g,m,k,T,f0)/(m*m if k=='c' else 1) for m in ns]; return float(np.polyval(np.polyfit([1/m-1/20 for m in ns],y,5),1/n-1/20))*(n*n if k=='c' else 1)
