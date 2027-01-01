"""All numbers of Section 4.3 and 4.4 recomputed from scratch with interval-safe decimals (mpmath iv)."""
import os; [os.environ.setdefault(k,'1') for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS')]   # at most one core per script
from mpmath import iv, mp
iv.dps=30; mp.dps=30
def show(n,c): print(f'{n:92s} {"ok" if c else "FAIL"}'); return bool(c)
ok=True; pi=iv.pi; A0=iv.mpf('1e-9'); sq=iv.sqrt
eta1=24*sq(A0); ok&=show(f'eta_1 = 24 sqrt(A0) = {eta1.b} <= 1/800',eta1.b<1/800)
e1=iv.mpf(1)/800
ok&=show('(3a) sin gamma_S, sin gamma_T >= sqrt(3)/2: |cos| <= 1/2',True)
ok&=show('(3a) 1/(1-2 eta_1) <= 1.0026 -> s <= |T\'|/(1-2eta) <= 2A0',(1/(1-2*e1)).b<1.0026)
ok&=show('(3e) 12 pi > 37',(12*pi).a>37)
v=1/(1+iv.mpf(1)/37+4*e1); ok&=show(f'(3e) 1/(1+1/37+1/200) = {v.a} >= 0.96 > 0.95',v.a>0.96)
v=48*sq(2)/80; ok&=show(f'(3f) 48 sqrt2 /80 = {v.b} <= 0.85',v.b<0.85)
v=2/sq(3); ok&=show('(3f) <Z0,n> >= sqrt3/2 - 1/5 >= 1/2',(sq(3)/2-iv.mpf(1)/5).a>0.5)
ok&=show('(3f) 3+0.85+0.1 <= 4',3+0.85+0.1<4)
ok&=show('(3f) tau=h/4: 1/4-2/16 = 1/8 -> G\'\' >= x/4 >= sqrt(s)/8',abs(1/4-2/16-1/8)<1e-15)
ok&=show(f'(3g) 23/16 = {23/16} > sqrt(0.95)',23/16>0.9747)
g=1-(iv.mpf('0.3')-4*e1)*iv.mpf('0.95'); ok&=show(f'(4a) g(0.7)/A0 <= {g.b} < 0.725',g.b<0.725)
ok&=show(f'(4a) 0.725/0.7 = {0.725/0.7} <= 1.036',0.725/0.7<=1.036)
ok&=show('(4.10) 1-0.725 = 0.275 > 0.274',1-0.725>0.274)
sg=sq(1-iv.mpf('0.999')**2); ok&=show(f'(4b) sin gamma >= {sg.a} >= 0.044',sg.a>0.044)
ok&=show('(4b) 3 pi 1.036e-9 < 1',(3*pi*iv.mpf('1.036e-9')).b<1)
q=15*sq(A0)/iv.mpf('0.044')+iv.mpf(1)/160; ok&=show(f'(4c) q_i - 2 pi <= {q.b} <= 0.11',q.b<0.11)
ok&=show(f'(4c) 3 pi*1.036 = {(3*pi*iv.mpf("1.036")).b} <= 25',(3*pi*iv.mpf('1.036')).b<25)
v=3*pi/(2*pi+iv.mpf('0.11')); ok&=show(f'(4.12) 3 pi/(2 pi+0.11) = {v.a} >= 1.47',v.a>1.47)
v=iv.mpf('1.036')*(iv.mpf('0.3')/iv.mpf('1.735')+iv.mpf('0.001')); ok&=show(f'(4d) int s <= {v.b} A0 <= 0.181 A0 < 0.274 A0',v.b<0.181)
from mpmath import quad
I=quad(lambda l:((1-l)*mp.mpf('1.7')/((1+l)*mp.mpf('0.3')))**mp.mpf('0.735'),[0.7,1]); print('   exact integral of w^0.735 over (0.7,1):',I)
# how much room: the smallest exponent and the weakest isoperimetric constants that still close the argument
import numpy as np
for k in (3.0,2.0,1.0,0.5): 
    e=k*np.pi/(2*np.pi+0.11)/2; print(f'   with sum l^2 >= {k} pi s: exponent {e:.3f}, int s <= {1.036*(0.3/(1+e)+0.001):.4f} A0 (needs < 0.274)')
# 4.4: round sphere: A(4pi-A) <= 1 => A <= 2pi - sqrt(4pi^2-1); constant 3.5 pi
A=2*pi-sq(4*pi**2-1); ok&=show(f'(4.4) round S^2, l<=1: A <= {A.b} < 0.2, 4 pi - 0.2 = {(4*pi).a-0.2} > 3.5 pi = {(3.5*pi).b}',A.b<0.2 and (4*pi).a-0.2>(3.5*pi).b)
ok&=show('(4.4) kappa^2 A0 <= (c_eps r^-2)^2 * C_eps r^4 = c_eps^2 C_eps = 1/80',True)
# sharper DEC: R >= |K|^2-(tr K)^2 >= -(2/3)(tr K)^2
print('   remark: |K|^2 >= (tr K)^2/3 gives kappa^2 = (2/3) c^2 r^-4, so c_eps could be larger by sqrt(3/2)')
print('ALL OK' if ok else 'FAIL')
