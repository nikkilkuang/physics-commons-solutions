import numpy as np, sympy as sp
src=open('reviews/scratch_R8/kernelS.py').read().split("if __name__")[0]
exec(src)
M,fn=system(2,'odd')
for q,m in zip((2,1,0),M):
    print('order',q); sp.pprint(sp.simplify(m))
# check against known pure-gauge solutions: k=Lie_xi g with xi=p r^2 *dY  => P=r^2 p', Q=p ; then DEin(k)=0, so L_S k=-1/2 Lie_{div k}
