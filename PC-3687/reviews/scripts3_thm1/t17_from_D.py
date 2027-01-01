"""T17: f_0 on (1/2,1) (inside D_I) is the smallest zero; continued along the real axis to t=-0.45 it is the zero used in T4-T12.
   Also: leading behaviour of f_0 and size of (t+1/2)f_0 near -1/2 on the real axis."""
from fast import follow, seg, f0_real, real_zeros, newton
z = real_zeros(0.75, 12.0, ds=0.01)
print('real zeros at t=0.75:', ['%.5f' % x for x in z])
s = follow(seg(0.75, -0.45), complex(z[0]))
print('f_0 continued along the real axis to t=-0.45:', s, '  smallest zero there (T5):', f0_real(-0.45))
for tau in (1e-1, 1e-2, 1e-3):
    f = f0_real(-0.5 + tau); print(f"tau={tau}: f_0={f:.6f}, tau f_0={tau*f:.6f}, (f_0+1/2)tau+1={(f+0.5)*tau+1:.6f} (Step 2: in (-3/|f_0|,0) = ({-3/abs(f):.6f},0))")
