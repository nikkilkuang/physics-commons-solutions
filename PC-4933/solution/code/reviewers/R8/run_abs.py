import sys, time
from abstract_theories import *
from abstract_theories import rnd, NCASES
PL = [(1,0,0),(0,1,0),(0,0,1),(1,1,1),(1,-1,0),(1,1,0),(0,1,2),(2,-1,1)]
stats = Counter(); mixed = 0; kinds = Counter(); t0 = time.time(); done = 0
while done < NCASES:
    n = rnd.choice([2,3,4,6,8,9,12]); k = rnd.choice([2,3,3,4]); nus = rnd.sample(PL, k); M = rnd.choice([1,1,2,3]) if n < 8 else rnd.choice([1,1,2])
    divs = [d for d in range(2, n+1) if n % d == 0]
    ds = [[rnd.choice(divs + [n]) for _ in range(rnd.choice([1,2,2,3] if M == 1 else [1,2]))] for _ in range(k)]
    T = make(n, nus, ds, M, rnd.choice([1,2,3,4]) , rnd.random() < .7, degbias=rnd.random() < .3)
    if T is None: continue
    inf = test(T, stats); done += 1; kinds[(n, k, M)] += 1
    if len(inf['C']) > 1: mixed += 1
print('cases', done, 'mixed exponents in C', mixed, 'time', round(time.time()-t0, 1))
for s, c in sorted(stats.items()): print(c, s)
