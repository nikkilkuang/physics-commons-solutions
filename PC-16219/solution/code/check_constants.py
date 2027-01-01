"""Checks the numerical constants of solution.md and shows that the order of constants
rho_0,kappa_1 -> T_1,eps_3 -> eps_4 -> K_0 -> A is consistent, by exhibiting an explicit A for which every
'A large' condition of section 4 holds. High precision floating point (mpmath, 60 digits), not interval arithmetic;
all inequalities tested have relative slack > 5e-4."""
import sys, site
sys.path.append(site.getusersitepackages())
from mpmath import mp, mpf, log, exp, sqrt, e, quad, inf
mp.dps = 60
ok = True
def chk(name, lhs, rhs, show=True):
    global ok
    good = lhs <= rhs*(1-mpf(10)**-6) if rhs > 0 else lhs < rhs
    ok &= bool(good)
    if show: print(f"{'ok  ' if good else 'FAIL'} {name}: {mp.nstr(lhs,6)} <= {mp.nstr(rhs,6)}")
# --- Lemma 1
d = mpf('0.18')
L = log((1-d/2)/(1-3*d/2)); chk('L<1/4', L, mpf(1)/4)
chk('Gronwall exponent: (8/d)(1-d)/2/(1-d/2) <= 4/d', (8/d)*(1-d)/2/(1-d/2), 4/d)
g = mpf(1)/2*exp(-4/d)*(1-d/2)*log(1/(1-d/2)); print('g_* =', mp.nstr(g,6))
# --- Lemma 3 with (rho_0,kappa_1)=(1e4,1/4)
rho0, k1 = mpf(10)**4, mpf(1)/4
T1 = e*rho0/g; Cst = e/(2*k1*g)*(rho0/(2*k1))**(2*e)
eps3 = min(1/(2*Cst), g*2*k1/(rho0*Cst)/2)
eps4 = min(mpf(1), eps3/(2*T1)); e4 = sqrt(eps4); K0 = 64/eps4
print('T_1, C_*, eps_3, eps_4, K_0 =', *[mp.nstr(x,5) for x in (T1,Cst,eps3,eps4,K0)])
C0 = mpf(10)**4
def conditions(A, show=False):
    global ok; save = ok; ok = True
    R = 2*A; dl = C0*A**mpf(-1.5); eta = 4*C0*A**mpf(-1.5)*log(A); tm = K0*A**2; r2 = sqrt(A); N1 = 601
    c = lambda n,l,rh: chk(n,l,rh,show)
    # Step 1
    c('initial flux 2/(1-2/A) <= 2.1', 2/(1-2/A), mpf('2.1'))
    c('int((R-r)/r)^2 = (3-4log2)A <= 0.23A', 3-4*log(2), mpf('0.23'))
    c('G(u0) <= 3.2', 1+mpf('2.1')+mpf('0.23')*dl**2*A, mpf('3.2'))
    c('(1a) flux 24/(1-24/A)<=25', 24/(1-24/A), mpf(25))
    c('(1a) int((r-A)/r)^2 <= A/8', mpf(3)/2-2*log(2), mpf(1)/8)
    c('(1a) theta(A): 100/A+2dl^2 <= (10/sqrt(A)+1.5dl)^2, coefficient of dl^2', mpf(2), mpf('1.5')**2)
    c('(1b) f>=0.99', 124/A+8*dl**2, mpf('0.01'))
    c('(1b) 1-2mu/f>=0.99', 2*(124/A+8*dl**2)/mpf('0.99'), mpf('0.01'))
    c('(1c) |S|', mpf('1.02')*(10/sqrt(A)+2*dl)*(372/A+24*dl**2), 4000*A**mpf(-1.5))
    c('(1c) absorb: 4000 < 0.99 C_0', mpf(4000), mpf('0.99')*C0)
    c('(1d) e^{25/A} (r/R)^{8 dl^2} <= 2 (r/R)^{1/2}', 8*dl**2, mpf(1)/2)
    c('(1d) R(1+t_max/R)^2 <= A^4', R*(1+tm/R)**2, A**4)
    I = mpf('1.02')*(1240*sqrt(A)/(2*R**2)+248*dl/R+80*dl**2*sqrt(A)/R)
    c('(1e) transport of alpha', I, 200*A**mpf(-1.5))
    c('(1e) |alphabar_R| <= eta', C0*A**mpf(-1.5)*3*log(A)+200*A**mpf(-1.5)+20*dl**3*3*log(A), eta)
    c('(1f) G <= 4', mpf('3.2')+tm*eta**2/2, mpf(4))
    # Step 2
    c('(2a) mu/f <= 8.1/r', 8/(1-8/rho0), mpf('8.1'))
    c('(2a) int 8.1/r^2 <= 0.001', mpf('8.1')/rho0, mpf('0.001'))
    c('(2b) phi_R', sqrt(-mp.log1p(-8/R)*R), mpf('2.9'))
    c('(2b) phi', mpf('2.9')+sqrt(mpf('8.1')), mpf(6))
    c('(2c) alpha', mpf('1.002')*mpf('8.1')*6*2/3, mpf(33))
    c('(2d) theta', 6+33/rho0+2*eta*sqrt(R), mpf('6.1'))
    c('(2e) gamma ratio', 1-exp(-mpf('8.1')/rho0)*(1-8/rho0), mpf('0.002'))
    c('(2f) N', 6*sqrt(rho0)+66/sqrt(rho0)+2*eta*R, mpf(N1))
    c('(2g) S', mpf('1.001')*mpf('6.1')*sqrt(2)*max(mpf('6.1')**2*2,48), mpf(700))
    # Step 3
    c('windows: K0 A/16 <= floor((t_max-5A)/(15A))', K0*A/16, mp.floor((tm-5*A)/(15*A)))
    c('(4.3) int beta^2 : (2/0.9)(eps4+7.5A^2eta^2) <= 5 eps4', (2/mpf('0.9'))*(eps4+mpf('7.5')*A**2*eta**2), 5*eps4)
    c('(4.3) e^{-phi^2}f^2 >= 0.9', -mp.expm1(-mpf('2.9')**2/R+2*mp.log1p(-8/R)), mpf('0.1'))
    c('N_R drift', sqrt(75)*e4+15*A*eta, 10*e4)
    small = 2*eta*R+66/sqrt(r2)
    c('(3a) N(r2)-N_R small', small, e4/10)
    rhs = sqrt(A)*(10*A*(2*eta+10*N1/A)+10*e4)+2*sqrt(8/g)*sqrt(r2**3/3)
    c('(3a) right side of (4.4)', rhs/(mpf('19.9')*A), e4/10)
    c('(3a) 2*0.999*0.998*10 >= 19.9', mpf('19.9'), 2*mpf('0.999')*mpf('0.998')*10)
    small2 = mpf('1.002')*eta*R+10*N1/r2
    c('(3b) recursion remainder', small2, e4/10)
    c('(3b) 5/rho0 <= 1/4', 5/rho0, mpf(1)/4)
    n = mp.ceil(log(A))
    c('(3b) iteration time', 2*n*r2, A)
    c('(3b) result', mpf(4)/3*(22*e4+e4/10)+mpf(4)**(-n)*N1, 30*e4)
    al = mpf('1.002')*eta+5*N1/A+150*e4/rho0**2
    ths = 2*(30*e4/rho0+al)**2+2*(30*e4/rho0+150*e4/rho0**2)**2
    c('(3c) theta^2+zeta^2 without beta_R', ths, eps4/2)
    c('(3c) flux <= eps_3', T1*(eps4/2)+11*eps4/A, eps3)
    c('(3c) T_1 fits', T1/mpf('0.998'), 8*A)
    ia = 3*((mpf('1.002')*eta)**2*R+25*N1**2*(mpf(4)/3)/r2**3+(150*e4)**2/(3*rho0**3))
    c('(3c) mass at rho_0 >= 1/4', N1**2/(2*R)+(900*eps4/rho0+ia), mpf(1)/4)
    res, ok_ = ok, None; ok = save and res if show else save
    return res
for p10 in range(10, 1200):
    A = mpf(10)**p10
    if conditions(A): break
else:
    conditions(A, True); sys.exit('no admissible A up to 1e1200; see FAIL lines')
print('smallest power of ten for which all conditions hold: A = 1e%d' % int(mp.log10(A)))
for k in (0,1,5,50,500): assert conditions(A*mpf(10)**k)
print('--- all conditions at this A'); conditions(A, True)
# --- Lemma 7
a_, b_, d1 = mpf(3)/4, mpf(13)/8, mpf(1)/50
Cq = 2**b_/(1+a_-b_); chk('C_q < 25', Cq, mpf(25))
chk('Z<=delta_1: |S| <= 0.01 delta_1', mpf('1.01')*24*d1**2, mpf('0.01'))
chk('2mu/f <= 0.01', 2*4*d1**2/(1-4*d1**2), mpf('0.01'))
chk('Z<=h: |S| <= 0.07h', mpf('1.01')*2*25*3*d1**2, mpf('0.07'))
chk('barrier closes', mpf('0.07')+a_, mpf('0.99'))
chk('delta <= delta_1', C0*A**mpf(-1.5), d1)
sup = max(quad(lambda x: x**a_*(1+x)**-b_, [0, X/2, X])/X/(X**a_*(1+X)**-b_) for X in [mpf(10)**(mpf(j)/2) for j in range(-8, 40)])
chk('numerical sup of (1/r)int h / h', sup, Cq)
for nm, p in (('TV', (a_-1, -b_)), ('mass', (2*a_, -2*b_)), ('theta^2/r', (2*a_-1, -2*b_)), ('theta^2/r^2', (2*a_-2, -2*b_))):
    s, q = p; assert s > -1 and s+q < -1; print('integral converges', nm, 'decay exponent', mp.nstr(s+q+1, 5))
print('ALL OK' if ok else 'SOME CHECK FAILED'); sys.exit(not ok)
