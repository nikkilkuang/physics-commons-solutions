"""Sum over the total angular momentum J in strict D=4: coefficient of (1/xi) M^3 E^2 (B^2) of ln det for scalar, photon (vector - 2 scalars) and graviton (symmetric tensor - 2 vectors), both tides.
Reads ../../data/partial_waves/{s0,v1,g2}_{E,B}_{p,m}.json (pwreg.py, dl = +-1e-8) and low_{E,B}.json (pwlow.py: J <= 5 of the graviton, boundary conditions at r = 0 from gauge invariance).
Large J, nu = J+1/2:  F_J(dl) = (nu/2)^(-6 dl) sum_k [c_k + dl d_k + O(dl^2)] nu^(3-2k) ;  sum_J nu^(-1-6 dl) = 1/(6 dl) + finite, so
  sum_J F_J (dl -> 0) = zeta-regularised sum of F_J(0) + d_2/6.
Files *_r11.json (REGAB=1,1 pwreg.py ...) hold runs with a second regulator, M -> M r^(-2 dl) and T -> T r^(-2 dl): F_J(dl) = (nu/2)^(-2 g dl) sum_k ..., g = 3 al + 2 be, and d_2/(2 g) in place of d_2/6.
The single F_J and the coefficients change (F_J + coefficient of R^(-2 g dl) does not), the sum over J must not.  Files v1_*_rho.json (pwreg.py tide 1 -1 ...): vector with -box - Ric in place of -box + Ric.
usage: pwsum.py [E|B]"""
import sys, os, json
import mpmath as mp
from fractions import Fraction as Fr
mp.mp.dps = 50; DATA = os.environ.get('PWDATA') or os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'data', 'partial_waves')
Q = lambda x: mp.mpf(Fr(x).numerator)/Fr(x).denominator
nu = lambda J: mp.mpf(2*J+1)/2
# leading coefficients c0, c1 (c2 = 0), d0, d1, and d2: rational numbers recognised from the free fits printed below
LEAD = {'s0_E': ('-6/5', '23/30', '23/5', '-533/60', '4747/1200'), 'v1_E': ('-24/5', '2/15', '92/5', '1/15', '-3313/300'), 'g2_E': ('-12', '67/15', '46', '-677/6', '41611/120'),
        's0_B': ('-2/45', '1/90', '-7/15', '-7/180', '-17/3600'), 'v1_B': ('-8/45', '2/9', '-28/15', '-61/45', '101/300'), 'g2_B': ('-4/9', '53/45', '-14/3', '-683/90', '5743/360')}
LEAD2 = {'s0_E_r11': ('23/3', '-13613/900'), 'v1_E_r11': ('92/3', '241/225'), 'g2_E_r11': ('230/3', '-73537/450'), 'v1_E_rho': ('92/5', '-1223/15'),
         's0_B_r11': ('-7/9', '-7/108'), 'v1_B_r11': ('-28/9', '-61/27'), 'g2_B_r11': ('-70/9', '-731/54')}     # rational d0, d1 of the test runs, recognised from free fits
JREG = {'s0': 3, 'v1': 4, 'g2': 6}                       # from this J on nothing depends on r -> 0 (and on its regulator)
def solve(vals, pw):
    A = mp.matrix(len(vals), len(pw)); b = mp.matrix(len(vals), 1)
    for i, (n, y) in enumerate(vals):
        b[i] = y
        for k, p in enumerate(pw): A[i, k] = n**p
    s = mp.lu_solve(A, b); return [s[k] for k in range(len(pw))]
class Reg:
    """data of one operator and tide"""
    def __init__(self, tag, suffix=''):
        r = [json.load(open(os.path.join(DATA, '%s_%s%s.json' % (tag, x, suffix)))) for x in 'pm']; al, be = r[0].get('regulator', (1, 0)); self.g = g = 3*al+2*be; dl = Q(r[0]['args'][3]); assert Q(r[1]['args'][3]) == -dl; F = [{int(J): mp.mpf(v[0]) for J, v in x['tab'].items()} for x in r]
        self.tag, self.J0 = tag, JREG[tag[:2]]; self.cR = {int(J): (mp.mpf(r[0]['tab'][J][2])+mp.mpf(r[1]['tab'][J][2]))/2 for J in r[0]['tab']}
        gp, gm = [{J: x[J]*(nu(J)/2)**(s*2*g*dl) for J in x} for x, s in zip(F, (1, -1))]; self.G0 = {J: (gp[J]+gm[J])/2 for J in gp}; self.G1 = {J: (gp[J]-gm[J])/(2*dl) for J in gp}
        self.F = {J: self.G0[J] if J >= self.J0 else (F[0][J]+F[1][J])/2 for J in gp}       # low J of scalar and photon: poles 1/dl, which cancel in the sum over J
    def free_fit(self, n):
        p = [J for J in sorted(self.G0) if J >= self.J0][-n:]; pw = [3-2*k for k in range(n)]; return solve([(nu(J), self.G0[J]) for J in p], pw)[:3], solve([(nu(J), self.G1[J]) for J in p], pw)[:3]
    def total(self, low=None, n=9, exact=True, d2=None):
        """low: values for J < J0 ; exact: use the rational c0, c1, d0, d1"""
        F = dict(self.F); F.update(low or {}); p = [J for J in sorted(self.G0) if J >= self.J0][-n:]; assert len(p) == n; Jm = max(F)
        if exact:
            c0, c1, d0, d1 = (Q(x) for x in LEAD[self.tag][:4]); c = [c0, c1, mp.mpf(0)]+solve([(nu(J), self.G0[J]-c0*nu(J)**3-c1*nu(J)) for J in p], [-3-2*k for k in range(n)]); d = solve([(nu(J), self.G1[J]-d0*nu(J)**3-d1*nu(J)) for J in p], [-1-2*k for k in range(n)])[0]
        else: pw = [3-2*k for k in range(n)]; c = solve([(nu(J), self.G0[J]) for J in p], pw); c[2] = mp.mpf(0); d = solve([(nu(J), self.G1[J]) for J in p], pw)[2]
        s = sum(F.values())+sum(x*mp.zeta(2*k-3, nu(Jm+1)) for k, x in enumerate(c) if x); return s+(Q(d2) if d2 else d)/(2*self.g)
def second(tag, suffix, S, n=9, J0=None):
    """total and d_2 with the second regulator; S: J -> F_J + (coefficient of R^(-2 g dl)) for J < J0, which does not depend on the regulator"""
    a, b = Reg(tag), Reg(tag, suffix); b.J0 = J0 or b.J0; F = {J: b.G0[J] if J >= b.J0 else S[J]-b.cR[J] for J in b.G0}; Jm = max(F); p = [J for J in sorted(F) if J >= b.J0][-n:]; c0, c1 = Q(LEAD[tag][0]), Q(LEAD[tag][1])+(a.cR[Jm]-b.cR[Jm])/nu(Jm)
    c = [c0, c1, mp.mpf(0)]+solve([(nu(J), b.G0[J]-c0*nu(J)**3-c1*nu(J)) for J in p], [-3-2*k for k in range(n)]); L = LEAD2.get(tag+suffix)
    d = solve([(nu(J), b.G1[J]-Q(L[0])*nu(J)**3-Q(L[1])*nu(J)) for J in p], [-1-2*k for k in range(n)])[0] if L else solve([(nu(J), b.G1[J]) for J in p], [3-2*k for k in range(n)])
    if not L: print('      runs %s: free fit d0,d1,d2 = %s ; c_R/(2J+1) = %s ; largest change of F_J + c_R for J >= %d: %.1e' % (tag+suffix, ', '.join(mp.nstr(x, 11) for x in d[:3]), mp.nstr(b.cR[Jm]/(2*Jm+1), 12), b.J0, max(abs(b.F[J]+b.cR[J]-a.F[J]-a.cR[J]) for J in F if J >= b.J0))); d = d[2]
    return sum(F.values())+sum(x*mp.zeta(2*k-3, nu(Jm+1)) for k, x in enumerate(c) if x)+d/(2*b.g), d
def low_values(tide, sd='None'):
    """J <= 5 of tensor and ghosts: constant S_J minus the coefficient of R^(-6 dl) ; and ln det v"""
    r = json.load(open(os.path.join(DATA, 'low_%s.json' % tide)))['res'][sd]; t, v = REG['g2_'+tide], REG['v1_'+tide]; S = lambda k, J: mp.mpf(r['S']['%d,%d' % (k, J)][0]); return {J: S(2, J)-t.cR[J] for J in range(6)}, {J: S(1, J)-v.cR[J] for J in range(6)}, sum(mp.mpf(x[1]) for x in r['lndetv'].values())
if __name__ == '__main__':
    REG = {}
    for tide in (sys.argv[1:] or ['E', 'B']):
        fac = mp.mpf(2)/3*(1 if tide == 'E' else -1); ex = {'scalar': '1/9', 'photon': '2/15', 'graviton': '50/3'} if tide == 'E' else {'scalar': '0', 'photon': '0', 'graviton': '-8/15'}
        for k in ('s0', 'v1', 'g2'): REG[k+'_'+tide] = Reg(k+'_'+tide)
        print('tide %s: leading coefficients, free fits (11 values of J) and the rational numbers used' % tide)
        for k in ('s0', 'v1', 'g2'):
            t = REG[k+'_'+tide]; c, d = t.free_fit(11); print('   %s  c0,c1,c2 = %s   d0,d1,d2 = %s   | %s' % (k, ', '.join(mp.nstr(x, 9) for x in c), ', '.join(mp.nstr(x, 9) for x in d), LEAD[t.tag]))
        s, v, g = REG['s0_'+tide], REG['v1_'+tide], REG['g2_'+tide]; lows = {sd: low_values(tide, sd) for sd in json.load(open(os.path.join(DATA, 'low_%s.json' % tide)))['res']}; lt, lg, dv = lows['None']
        for J in (6,): S = json.load(open(os.path.join(DATA, 'low_%s.json' % tide)))['res']['None']['S']; print('   J=6, not affected by r -> 0: tensor, exact background minus regulated run: %s ; vector: %s' % (mp.nstr(mp.mpf(S['2,6'][0])-g.cR[6]-g.F[6], 3), mp.nstr(mp.mpf(S['1,6'][0])-v.cR[6]-v.F[6], 3)))
        exact = LEAD['g2_'+tide] is not None
        for n in range(6, 12):
            row = [s.total(n=n)*fac, (v.total(n=n)-2*s.total(n=n))*fac, (g.total(lt, n, exact)-2*v.total(lg, n)+dv)*fac]
            print('   n=%2d  scalar %-16s photon %-16s graviton %-16s' % ((n,)+tuple(mp.nstr(x, 11) for x in row)), end=''); print(' | with rational d2: %s  %s  %s' % tuple(mp.nstr(x, 12) for x in (s.total(n=n, d2=LEAD[s.tag][4])*fac, (v.total(n=n, d2=LEAD[v.tag][4])-2*s.total(n=n, d2=LEAD[s.tag][4]))*fac, (g.total(lt, n, True, LEAD[g.tag][4])-2*v.total(lg, n, True, LEAD[v.tag][4])+dv)*fac)) if exact else '')
        for sd, (a, b, w) in lows.items(): print('   free parameters of the boundary conditions, seed %-5s graviton %s  (without ln det v: %s)' % (sd, mp.nstr((g.total(a, 9, exact)-2*v.total(b, 9)+w)*fac, 11), mp.nstr((g.total(a, 9, exact)-2*v.total(b, 9))*fac, 11)))
        if all(os.path.exists(os.path.join(DATA, '%s_%s_%s_r11.json' % (k, tide, x))) for k in ('s0', 'v1', 'g2') for x in 'pm'):
            SS = {k: {J: REG[k+'_'+tide].F[J]+REG[k+'_'+tide].cR[J] for J in range(6)} for k in ('s0', 'v1')}; St, Sg = ({J: x[J]+REG[k+'_'+tide].cR[J] for J in x} for x, k in ((lt, 'g2'), (lg, 'v1')))
            for n in (7, 8, 9, 10): r = [second(s.tag, '_r11', SS['s0'], n), second(v.tag, '_r11', SS['v1'], n), second(g.tag, '_r11', St, n), second(v.tag, '_r11', Sg, n)]; s2, v2, g2, gh = [x[0] for x in r]; print('   second regulator, n=%2d: scalar %s  photon %s  graviton %s   | d2: %s' % (n, mp.nstr(s2*fac, 11), mp.nstr((v2-2*s2)*fac, 11), mp.nstr((g2-2*gh+dv)*fac, 11), '  '.join(mp.nstr(x[1], 10) for x in r[:3])))
        if os.path.exists(os.path.join(DATA, 'v1_%s_p_rho.json' % tide)):         # J <= 4 is affected by r -> 0 in these runs: exact values used there, as for the graviton
            SS = {J: v.F[J]+v.cR[J] for J in range(5)}; r = [second(v.tag, '_rho', SS, n, 5) for n in (9, 10, 11)]; print('   vector with the operator -box - Ric at large r (n = 9, 10, 11): %s ; with -box + Ric: %s   (times 2/3) ; d2 = %s' % ('  '.join(mp.nstr(x[0]*fac, 11) for x in r), mp.nstr(v.total(n=11)*fac, 11), mp.nstr(r[1][1], 10)))
        print('   C^Killing of Sec. 6: scalar %s, photon %s, graviton %s = %s' % (ex['scalar'], ex['photon'], ex['graviton'], mp.nstr(Q(ex['graviton']), 12)))
