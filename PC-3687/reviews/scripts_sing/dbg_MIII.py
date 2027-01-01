from t06_MIII import *
m=12
s,tau=pred(m); print(s,tau)
R=0.0023
s_,_=solve(N3,acb(-(cc/R)**2),complex(-0.5+R,0)); print("real",c(s_))
sc=s_; prev=-0.5+R+0j
for j in range(1,41):
    th=math.pi/2*j/40; t=-0.5+R*cmath.exp(1j*th)
    try: sc=follow(N3,sc,[prev,t])
    except AssertionError as e: print("fail",th/(math.pi/2),e); break
    prev=t
    if j%2==0 or j>32: print(f"{th/(math.pi/2):.3f} s={c(sc):.4f}   -c^2/tau^2={-(cc/(t+0.5))**2:.4f}")
for guess in (s,s-1,s+1,s-0.5j,s+0.5j):
    r=crit(N3,acb(guess.real,guess.imag),complex(-0.5+tau.real,tau.imag)); print(guess, None if r is None else (c(r[0]),c(r[1])+0.5))
