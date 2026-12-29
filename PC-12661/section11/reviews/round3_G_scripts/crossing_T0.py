"""f=0 control for crossing.py: critical point from the expansion on |Z|=1 (expected 1.1984 from find_surface2.py, 180-node grid)."""
import sys; sys.argv = ['x', '24', '2', '10']
src = open('crossing.py').read(); exec(compile(src[:src.index('if __name__')], 'c', 'exec'))
A = ST.T@(k[:, None]*ST); x = np.linalg.solve(A, 2*ST[0]); c1 = ST@x; c1[0] -= 1; kk = k[:600].astype(float); gam = -(1j)**((k[:600]+1) % 4)*c1[:600]
z = .6457+1.0096j
for _ in range(40):
    e = np.exp(-np.log(z)*(kk+1)); z = z-(1-(e*kk*gam).sum())/((e/z*kk*(kk+1)*gam).sum())
print('f=0: critical point |Z(x_1)| = %.5f, Z = %s' % (abs(z), np.round(z, 5)), '; log(|Z(x_1)|/R0) = %.4f' % np.log(abs(z)/R0))
