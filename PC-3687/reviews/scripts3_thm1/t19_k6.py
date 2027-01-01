"""T19: (a) the output line 'k=6 #1' of T3 (t=-0.4698, s=-35.35) is not a solution: Newton had not converged (starting point for k=6 too far away).
   (b) the single branch point with k=6, from a starting point near the table value; residuals; no second one: the discriminant-like
   quantity (minimum of |F| between the zeros) is followed by T12.  (c) check of convergence (residuals) of all pairs k>=7 of T3."""
from flint import acb, arb, ctx
from nz import NI, NA, NB, jets, mid
from t03_branch import newton2, branch, half
from fast import f0_real
ctx.prec = 300
s, t = acb(arb('-35.3458156978')), acb(arb('-0.46984837121522'))
j = jets(NI, s, t)
print('(a) at the k=6 #1 point: N/N_s =', float((j[0]/j[1]).real), ' N_s/N_ss =', float((j[1]/j[3]).real), '-> not a double zero; f_0(t) there =', f0_real(-0.46984837121522))
s, t, it = newton2(arb('6.93'), arb('-0.6032'))
j = jets(NI, s, t); sc = arb.pi()*(s+t).real.mid().rgamma()
print('(b) k=6: s*=%s t*=%s iterations %d, scaled residuals %.1e %.1e, scaled N_ss=%.4f N_t=%.4f, ds^2/dt=%.4f' % (s.real.str(13, radius=False), t.real.str(13, radius=False), it,
      float((j[0]*sc).real), float((j[1]*sc).real), float((j[3]*sc).real), float((j[2]*sc).real), float((-2*j[2]/j[3]).real)))
for k in list(range(7, 21)) + [24, 28, 32, 40]:
    res, *_ = branch(k)
    out = []
    for (s1, t1, *_r) in res:
        j = jets(NI, acb(s1), acb(t1)); sc = arb.pi()*(s1+t1).mid().rgamma()
        out.append('%.0e %.0e' % (abs(float((j[0]*sc).real.mid())), abs(float((j[1]*sc).real.mid()))))
    print('(c) k=%d scaled residuals |N|,|N_s|: %s' % (k, ' ; '.join(out)))
