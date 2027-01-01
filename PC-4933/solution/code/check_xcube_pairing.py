# Check of the explicit isomorphism (4.3) for the Z_n X-cube, by hand formula and by brute-force sums.
#   S^e = {(f_a) in B^3 : f_1(1)=f_2(1)=f_3(1)},  S^m = {(g_a) in B^3 : sum_a g_a(1) = 0},  B = Z_n[t,1/t]
#   beta(f,g) = sum_a sum_i (sum_{l<=i} g_{a,l}) f_{a,i}   (finite, because f has finite support)
# Checks: translation invariance, locality, (4.3) = -sum_a q_a(1) g_a(1) for C^e x W_1^m, and the analogous map for C^m x W_1^e.
import random, itertools
random.seed(1)
L=range(-6,7)
def rnd(n): return {i:random.randrange(n) for i in range(-3,4)}
def ev(p): return sum(p.values())
def sh(p,k): return {i+k:c for i,c in p.items()}
def add(p,q,n,s=1):
    r=dict(p)
    for i,c in q.items(): r[i]=(r.get(i,0)+s*c)%n
    return r
def beta(f,g,n):
    s=0
    for a in range(3):
        for i,c in f[a].items():
            if c: s+=c*sum(d for l,d in g[a].items() if l<=i)
    return s%n
def rand_e(n):
    f=[rnd(n) for _ in range(3)]; c=ev(f[0])
    for a in (1,2): f[a][0]=(f[a][0]+c-ev(f[a]))%n
    return f
def rand_m(n):
    g=[rnd(n) for _ in range(3)]; g[0][0]=(g[0][0]-sum(ev(x) for x in g))%n
    return g
def beta2(f,g,n):            # the local pairing for t' = x y z^-1 (acts as t, t, t^-1 on the three components)
    s=0
    for a in range(3):
        for i,c in f[a].items():
            if c: s+=c*sum(d for l,d in g[a].items() if (l<=i if a<2 else l>i))
    return s%n
def sh2(f,k): return [sh(f[0],k),sh(f[1],k),sh(f[2],-k)]
F,G=[{0:1}]*3,[{0:1},{},{0:-1}]            # fracton (1,1,1), lineon (1,0,-1)
for n in (3,4,5,8):
    assert (beta(F,G,n),beta2(F,G,n))==(0,1)
    for _ in range(200):
        f=rand_e(n); g=rand_m(n); a=random.randrange(3); h=rnd(n)
        assert beta2(f,g,n)==beta2(sh2(f,3),sh2(g,3),n)
        for k in (-40,-20,20,40): assert beta2(sh2(f,k),g,n)==0
        p=[{} for _ in range(3)]; p[a]=add(h,sh(h,1),n,-1)                 # planon (1-t_a)h of the lineon sector
        assert beta2(f,p,n)==(beta(f,p,n)*(1 if a<2 else -1))%n
print("t = x y z^-1: local pairing agrees with that of t = xyz on planons up to the sign for a = 3; pairing of (1,1,1) with (1,0,-1): 0 -> 1")
for n in (2,3,4,6,8,9):
    for _ in range(300):
        f=rand_e(n); g=rand_m(n)
        assert beta(f,g,n)==beta([sh(x,5) for x in f],[sh(x,5) for x in g],n)
        for k in (-40,-20,20,40): assert beta([sh(x,k) for x in f],g,n)==0          # local along t
        # C^e x W_1^m : q in Q^e = B^3 arbitrary, lift q_a = pi_a(x_a), x_a in S^e;  (t-1) g = sum_a p_a, p_a = (t-1) g_a
        q=[rnd(n) for _ in range(3)]
        tot=0
        for a in range(3):
            xa=[{0:ev(q[a])%n} for _ in range(3)]; xa[a]=q[a]                        # element of S^e with a-component q_a
            pa=[{} for _ in range(3)]; pa[a]=add(sh(g[a],1),g[a],n,-1)
            tot+=sum(beta(xa,[sh(x,k) for x in pa],n) for k in range(-40,41))
        assert tot%n==(-sum(ev(q[a])*ev(g[a]) for a in range(3)))%n
        # C^m x W_1^e : q in Q^m = B^3 arbitrary, x_a in S^m with a-component q_a;  (t-1) f = sum_a p_a
        tot=0
        for a in range(3):
            xa=[{} for _ in range(3)]; xa[a]=q[a]; b=(a+1)%3; xa[b]={0:(-ev(q[a]))%n}
            pa=[{} for _ in range(3)]; pa[a]=add(sh(f[a],1),f[a],n,-1)
            tot+=sum(beta([sh(x,k) for x in pa],xa,n) for k in range(-40,41))
        c=ev(f[0])%n
        assert tot%n==(c*sum(ev(x) for x in q))%n
    print("n =",n,": C^e x W_1^m pairing = - sum_a q_a(1) g_a(1);  C^m x W_1^e pairing = + c * sum_a q_a(1);  all checks passed")
