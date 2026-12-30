"""Order of the error in Ambrozio's inequality for the solutions of Theorem 1.2.
Known from the text: kappa_c=1, kappa_a=1/(4m) exactly; |S_a|=16 pi m^2 (1+a), a=o(1); |S_c|=4 pi (1+c), c=o(1)."""
import sympy as sp
m,n,a,c=sp.symbols('m n a c')
e=sp.expand((3*4*sp.pi*(1+c)-4*sp.pi)+n/(4*m)*(3*16*sp.pi*m**2*(1+a)-4*sp.pi))
print(e); print('remainder after 8 pi - pi n/m:',sp.expand(e-8*sp.pi+sp.pi*n/m),' -> o(1), not O(m), because of the term with c')
