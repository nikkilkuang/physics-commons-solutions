"""Referee R1: is the m^{-|nu|} growth seen with GLOBAL cosine collocation (uniform_test.py, nu=-0.5,-0.9) real or a discretisation artefact?
Test 1: where does the maximal row get its mass, and is the response sign-alternating at grid scale?
Test 2: for smooth (resolved) data f both codes must give the same solution, and the ratio ||u||/||f|| must stay bounded."""
import numpy as np
import uniform_test as g, uniform_test_fd as fd
l, par, nu = 4, 'even', -0.5
print('Test 1  (l=4 even, nu=-0.5)')
for m in (1e-5, 1e-6, 1e-7):
    b = g.build(m, l, par, int(22*np.log(4/m))); n, p = b['n'], b['p']
    w = np.minimum(1, m+b['rho']); W = np.tile(w, p)
    K = b['Tm']@np.linalg.solve((W**(2-nu))[:, None]*b['Lh']*(W**nu)[None, :], b['To'])
    i = np.abs(K).sum(1).argmax(); row = K[i].reshape(p, n); near = b['rho'] < 100*m
    near_mass = np.abs(row[:, near]).sum(); tot = np.abs(row).sum()
    c = np.abs(row).sum(1).argmax(); v = row[c, near]; alt = np.mean(np.sign(v[1:]) != np.sign(v[:-1]))
    print(f'  m={m:.0e}: max row at rho={b["rho"][i%n]:.2g}, row sum {tot:.1f}, share coming from data at rho<100m: {near_mass/tot:.3f}, sign changes between neighbouring grid data: {alt:.2f}')
print('Test 2  smooth data')
rng = np.random.default_rng(1)
for (l, par) in [(0, 'even'), (2, 'even'), (4, 'even'), (2, 'odd')]:
    for nu in (-0.5, -0.9):
        out = []
        for m in (1e-3, 1e-5, 1e-7):
            T = np.log(4/m); worst = 0; dmax = 0
            bg = g.build(m, l, par, int(26*T)); bf = fd.build(m, l, par, 40, nu)
            for trial in range(6):
                cen = rng.uniform(0, T, 4); wid = rng.uniform(.6, 1.5, 4); amp = rng.normal(size=(bg['p'], 4))
                def fhat(t):      # smooth, even about both ends through reflection; odd components get a factor sigma, (4.4)-compatible
                    F = np.array([sum(amp[a, q]*sum(np.exp(-((t-sg*cen[q]-2*T*kk)/wid[q])**2) for sg in (1, -1) for kk in (-1, 0, 1)) for q in range(4)) for a in range(bg['p'])])
                    s = np.tanh(t)*np.tanh(T-t)
                    for a, i in enumerate(bg['idx']):
                        if i == 0: F[a] = F[a]*s**2+F[1]
                        if i in (2, 5): F[a] = F[a]*s
                    return F
                # code 1: L u = f with f = S^{nu-2} fhat ; code 2 : conjugated unknown
                Sg, Sf = bg['S'].d(0), bf['S'].d(0)
                f1 = (fhat(bg['t'])*Sg**(nu-2)).reshape(-1); f2 = fhat(bf['t']).reshape(-1)
                WW = np.tile(Sg, bg['p'])
                u1 = (bg['Tm']@np.linalg.solve(WW[:, None]**(2-nu)*bg['Lh']*WW[None, :]**nu, WW**(2-nu)*(bg['To']@f1))).reshape(bg['p'], -1)
                u2 = (bf['Tm']@np.linalg.solve(bf['Lh'].toarray(), bf['To']@f2)).reshape(bf['p'], -1)
                u2i = np.array([np.interp(bg['t'], bf['t'], z) for z in u2])
                worst = max(worst, np.abs(u1).max()/np.abs(f1.reshape(bg['p'], -1)*Sg**(2-nu)).max()); dmax = max(dmax, np.abs(u1-u2i)[:, 3:-3].max()/np.abs(u2).max())
            out.append((worst, dmax))
        print(f'  l={l} {par:4s} nu={nu}: ||u||/||f|| (m=1e-3,1e-5,1e-7) = ' + ' '.join('%.2f' % o[0] for o in out) + ' ;  relative difference of the two codes ' + ' '.join('%.0e' % o[1] for o in out), flush=True)
