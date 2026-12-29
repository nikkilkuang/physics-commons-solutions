from worm import *
R0 = 1.03*AA; R = 4.1*R0; prof = Prof(R0, R, .03*AA, R0)
# exact Laurent data of rho_bar_0 on |Z|=R
th = np.linspace(0, np.pi, 4001); Z = R*(np.sin(th)+1j*np.cos(th)); z = Z2z(Z)
F0 = sum(1j/np.tanh((z+2*k*MU0)/2) for k in range(-12, 13)); rb = F0.real
ex = 2/np.pi*np.array([np.trapezoid(rb*np.sin(m*th), th) for m in range(1, 41)]); ex[0] -= R
import time
for ref, nt in ((1, 400), (2, 800)):
    t = time.time(); r = solve(prof, 0., 1, 'hom', nt=nt, ref=ref); print('T=0: N', r['N'], 'a_m (fem)', r['a'][:5], 'exact', ex[:5], 'max err', abs(r['a']-ex).max(), 'time %.1f' % (time.time()-t)); print('  zeros outside', count(r), ' newton from exact', newton(dict(a=ex, R=R), ZX/R*1.0)[0]*R, 'Z(x1)', ZX)
