import mpmath as mp
mp.mp.dps=30
for al in (mp.mpf('0.001'),mp.mpf('0.02'),mp.mpf('0.1'),mp.mpf(1)/6):
    # a = int_R (K0-K1); substitution x=e^t; for large x use expm1/log1p to avoid cancellation
    g=lambda t: mp.e**t*mp.e**(-2*al*t)*(-mp.expm1(-al*mp.log1p(mp.e**(-2*t))))
    a=2*mp.quad(g,[-700,-300,-100,-50,-20,-10,-5,0,5,10,20,50,100])
    print(al, a, -mp.sqrt(mp.pi)*mp.gamma(al-.5)/mp.gamma(al))
