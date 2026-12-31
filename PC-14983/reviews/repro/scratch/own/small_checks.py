import mpmath as mp, sympy as sp
mp.mp.dps=30
# Lemma 6 constants k_i for c=(-1,0.3,1.4), l=(3,1,4) by quadrature (program printed -0.24299, 0.890236, -0.252525)
c=[mp.mpf(-1),mp.mpf('0.3'),mp.mpf('1.4')]; l=[3,1,4]; L=8
for i in range(3):
    G=l[i]*mp.fprod([c[i]-c[j] for j in range(3) if j!=i]); k=mp.mpf(L)/l[i]
    print('k_%d = %s  (G(c_i)=%s, L/l_i=%s>1)'%(i+1,mp.nstr(-4**k*mp.quad(lambda X:(X*(1-X))**(k-1),[0,0.5,1])/G,8),mp.nstr(G,6),mp.nstr(k,5)))
# level formula (b),(c) of Prop.5 (2): T=x0^(lam-1) t, lam=(l_i/l_j)(1+th) -> eta_out=(l_j/l_i)(eta_in-eta0)+(1+th)eta0
li,lj,th,ei,e0=sp.symbols('l_i l_j theta eta_in eta_0',positive=True); lam=li/lj*(1+th); lnT=-(lam-1)*e0/li-ei/li
print('level formula for eta_in>=eta_0 exact:',sp.simplify(-lj*lnT-((lj/li)*(ei-e0)+(1+th)*e0))==0,'; for eta_in<=eta_0:',sp.simplify(lj*lam*ei/li-(1+th)*ei)==0)
# (ii): the segment t=(2,0,1+s)
s=sp.symbols('s'); t=(2,0,1+s); print('1.2 (ii): A1,A2 on (2,0,1+s):',sp.expand(2*t[2]-t[0]-t[1]),sp.expand(2*t[0]-t[1]-t[2]))
# (4.4) coefficients positive on Lambda, and limit ratios of the table from the printed residues
from math import log
for d,(a,b),(e,f) in ((0.1,(3.28375182,4.37220866),(3.39731038,4.49224296)),(0.05,(3.14674692,4.19377712),(3.20975634,4.26385014)),(0.02,(3.05960039,4.07896776),(3.08582326,4.10875047))):
    print('d=%.2f limit from (3.2) with the printed residues: %.4f'%(d,log(f/e*b/a*a)/-log(f/e*b/a/f)))
# O(eps) behaviour of the exponent M in the stored/own table
for d,v,lim in ((0.1,(3.2711,3.2774,3.2806),3.2838),(0.05,(3.1411,3.1439,3.1453),3.1467),(0.02,(3.0575,3.0585,3.0591),3.0596)): print('d=%.2f lambda(M)-limit:'%d,[round(w-lim,4) for w in v])
