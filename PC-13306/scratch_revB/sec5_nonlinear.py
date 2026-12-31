"""Nonlinear evolution of the (periodised) configuration of pp.10-11 of 2509.01687: f1=cos(nx)/n^2, f2=(3+sin nx)/n^2.
Lengths multiplied by n (period 2pi); original time t = t'/n^(2al). Prints ||f_i''||/||f_i''||(0) at original times."""
import numpy as np, sys, time
from cd_periodic import CD
import numba; numba.set_num_threads(int(sys.argv[5]) if len(sys.argv)>5 else 24)
al = float(eval(sys.argv[1])); th = eval(sys.argv[2]); T = float(sys.argv[3]); ns = eval(sys.argv[4])
for n in ns:
    N = max(256, int(2**np.ceil(np.log2(10*n)))) if n<100 else 10*n; S = CD(N, al, th); x = S.x
    f = np.array([np.cos(x)/n, (3+np.sin(x))/n]); h2 = lambda f: np.sqrt((S.d(f,2)**2).mean(1))
    e0 = h2(f); Tp = T*n**(2*al); kmax = N/2; g = 3/n; a = 1.3*(6*al); th_ = max(map(abs,th)); dt = min(0.05, 1.6/(kmax*(abs(th[0])+abs(th[1]))/2*a*g**(1-2*al)+1.5*th_*2*kmax**(2*al))); ns_ = int(np.ceil(Tp/dt)); dt = Tp/ns_
    t0 = time.time(); out = [(0.,1.,1.,1.)]; g0 = (f[1]-f[0]).min(); mx = np.array([1.,1.])
    for m in range(1, ns_+1):
        f = S.step(f, dt); r = h2(f)/e0; mx = np.maximum(mx, r)
        if m % max(1, ns_//8) == 0: out.append((m*dt/n**(2*al), r[0], r[1], (f[1]-f[0]).min()/g0))
        if time.time()-t0 > 50: print("time limit"); break
    sp = np.abs(np.fft.fft(f,axis=1))/N; tail = (sp[:,N//3:N//2].max()/sp[:,1:].max())
    print(f"al={al:.4f} th={th} n={n} N={N} steps={ns_} max ratios lower {mx[0]:.3f} upper {mx[1]:.3f}  spectral tail {tail:.1e}  [{time.time()-t0:.1f}s]")
    print("   t: "+" ".join(f"{o[0]:.3f}" for o in out)); print("   lower: "+" ".join(f"{o[1]:.3f}" for o in out)); print("   upper: "+" ".join(f"{o[2]:.3f}" for o in out)); print("   mingap/mingap0: "+" ".join(f"{o[3]:.3f}" for o in out), flush=True)
