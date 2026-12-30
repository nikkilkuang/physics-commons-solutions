P='reviews/R9_credits.md'
t=open(P,encoding='utf-8').read()
def rep(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:90]); t=t.replace(a,b)
rep('in the gauge div(h - (1/2)(tr h) g) = 0 the kernel "has 7-dimensional kernel and cokernel" [the zero energy operator]. Proposition 1.3, p. 10, describes it:','in the gauge div(h - (1/2)(tr h) g) = 0 the zero energy operator "has 7-dimensional kernel and cokernel". Proposition 1.3, p. 10, describes the kernel:')
rep('The other four elements are not static. So the static tensors in their kernel are exactly the T^(v).','No nonzero combination of the other four elements is static, because their parts that are odd under t -> -t are of different types and do not vanish. So the static tensors in their kernel are exactly the T^(v).')
rep('Here M minus the maximum set of N is one region, so it says','Here the maximum set of N consists of isolated points (see F1), so M minus this set is one region, and the theorem says')
rep('and there m/2 = sum_{k>=1} 1/sinh(kL/2) > 0.','and there the constant term is a positive multiple of sum_{k>=1} 1/sinh(kL/2) > 0.')
open(P,'w',encoding='utf-8').write(t); print('ok')
