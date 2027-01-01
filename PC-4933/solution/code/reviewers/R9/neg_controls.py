"""negative controls for phi_test.py: (1) wrong orientation of one plane; (2) h_(a,1), h_(a,2) exchanged for one plane only is impossible, so instead: signs of the expansions exchanged; (3) wrong index"""
import phi_test as T, io, contextlib, itertools
X, Y, Z = (1,0,0),(0,1,0),(0,0,1)
def quiet(f):
    b = io.StringIO()
    with contextlib.redirect_stdout(b): r = f()
    return r, b.getvalue().split('\n')[1].strip()
c, pl = T.xcube(3, 1, (1,1,1), X, Y); c.planes[1] = (c.planes[1][1], c.planes[1][0]); print('one plane reversed:', quiet(lambda: T.run(c, pl)))
c, pl = T.xcube(3, 1, (1,1,1), X, Y); s0 = T.series; T.series = lambda rm, n, K: {i: {a: u for a, u in f.items()} if i <= 0 else {} for i, f in s0(rm, n, K).items()}; print('second expansion omitted:', quiet(lambda: T.run(c, pl))); T.series = s0
c, pl = T.xcube(2, 2, (-2,-1,2), (1,-1,0), (-1,0,1)); h0 = T.Code.h
c.planes = [c.planes[0], c.planes[1], c.planes[2]]; e0 = T.eps
T.eps = lambda f, a, b, t, n, g=(0,0,0): e0(f, a, tuple(2*x for x in b), t, n, g); print('(6.1) summed over a subgroup of index 2 only (closed loop of T_a):', quiet(lambda: T.run(c, pl))); T.eps = e0
