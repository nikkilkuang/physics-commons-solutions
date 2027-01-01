"""computer-algebra checks of the statements used in solution.md"""
import sympy as sp
h,c,q,a,x,n,m=sp.symbols('h c q a x n m',positive=True)
# O=(L_{-2}-a L_{-1}^2)|h>: L_1 L_{-2}|h>=3 L_{-1}|h>, L_1 L_{-1}^2|h>=(4h+2)L_{-1}|h>, L_2 L_{-2}|h>=(4h+c/2)|h>, L_2 L_{-1}^2|h>=6h|h>
A=sp.solve(3-a*(4*h+2),a)[0]; print('a =',sp.simplify(A.subs(h,q**2/2)),'; L_2 O = b V, b =',sp.simplify((4*h+c/2-6*h*A).subs({c:1,h:q**2/2})),' check b=2q^2+1/2-3 a q^2:',sp.simplify((4*h+c/2-6*h*A).subs({c:1,h:q**2/2})-(2*q**2+sp.Rational(1,2)-3*A.subs(h,q**2/2)*q**2)))
# commutators verified in a truncated Verma module by explicit action
def L(k,st):   # act with L_k on a dict {tuple of negative modes (applied right to left on |h>): coeff}
    out={}
    for t,co in st.items():
        def rec(k,t):
            if not t: return {} if k>0 else ({():h} if k==0 else {(k,):1})
            r={}
            for s,v in rec(k,t[1:]).items(): r_=(t[0],)+s; r[r_]=r.get(r_,0)+v          # t0 L_k rest
            f=k-t[0]; cc=(c/12*(k**3-k) if k+t[0]==0 else 0)
            for s,v in rec(k+t[0],t[1:]).items(): r[s]=r.get(s,0)+f*v
            if cc!=0: r[t[1:]]=r.get(t[1:],0)+cc
            return r
        for s,v in rec(k,t).items(): out[s]=sp.expand(out.get(s,0)+co*v)
    return out
O={(-2,):1,(-1,-1):-a}; print('L_1 O =',{k:sp.factor(v) for k,v in L(1,O).items()},' L_2 O =',{k:sp.factor(v) for k,v in L(2,O).items()})
# dimensions and spins of vertex operators
pL=n*sp.sqrt(x)+m/(2*sp.sqrt(x)); pR=n*sp.sqrt(x)-m/(2*sp.sqrt(x)); print('dimension',sp.expand((pL**2+pR**2)/2),' spin',sp.expand((pL**2-pR**2)/2))
# slope ratio
print('slope ratio C_ppe/C_sse =',sp.simplify((1/sp.sqrt(2))/(sp.sqrt(2)*4**(-4*x))),'= 2^(8x-1):',sp.simplify((1/sp.sqrt(2))/(sp.sqrt(2)*4**(-4*x))-2**(8*x-1))==0)
# one-loop flows on the cylinder: X=16x-2 (Potts), Y=sqrt2 g: dx/dl=-g^2/8 -> dX/dl=-Y^2 ; KT: x=1/2-X/4, dx/dl=g^2/2 -> dX/dl=-Y^2
g=sp.symbols('g'); print('Potts dX/dl',16*(-g**2/8),' KT dX/dl',-4*(g**2/2),' both = -(sqrt2 g)^2')
# T Tbar and spin-4 cylinder energies for a primary (h,h) relative to the vacuum, c=1
print('TTbar:',sp.expand((h-sp.Rational(1,24))**2-sp.Rational(1,24)**2),'  T^2 zero mode: h^2-(c+2)/12 h ->',sp.expand(h**2-h/4))
