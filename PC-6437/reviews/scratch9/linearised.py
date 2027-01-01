import sympy as sp
x=sp.symbols('x0:3'); k=[[sp.Function('k%d%d'%(min(i,j),max(i,j)))(*x) for j in range(3)] for i in range(3)]
tr=sum(k[i][i] for i in range(3)); h=[[k[i][j]-(tr/2 if i==j else 0) for j in range(3)] for i in range(3)]
trh=sum(h[i][i] for i in range(3))
L=sum(h[i][j].diff(x[i],x[j]) for i in range(3) for j in range(3))-sum(trh.diff(a,2) for a in x)
print('div div h - Lap tr h - div div k =',sp.simplify(L-sum(k[i][j].diff(x[i],x[j]) for i in range(3) for j in range(3))))
