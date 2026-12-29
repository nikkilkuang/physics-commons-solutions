"""Destructive tests of the verifier (cap_verify.verify): the original candidate is accepted, every manipulated input has to be rejected.   usage: python3 cap_destroy.py   (about 1 min)"""
import os, json
from fractions import Fraction as Fr
from cap_cand import *
from cap_verify import *
q = (8, 5); fin = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'cap_q1.6_finite.json'))); tab = np.array([[z['X'][2], z['X'][0], np.log(z['X'][1]), float(Fr(z['a'][0])+Fr(z['a'][1]))/2] for z in fin]); set_degrees(40, 15, 20, 8)
z = fin[3]; lo_, hi_ = Fr(z['a'][0]), Fr(z['a'][1]); ac, ah = float((lo_+hi_)/2), float((hi_-lo_)/2); cd, X, err = candidate(ac, ah, q, guess_from(tab), 1e-12, prec=SB); print("original:", verify(ac, ah, q, cd, 1e-12))
def clone(x): return {k: clone(v) for k, v in x.items()} if isinstance(x, dict) else ([clone(v) for v in x] if isinstance(x, list) else (x.copy() if isinstance(x, np.ndarray) else x))
def t(name, f, args=(ac, ah, q)):
    c = clone(cd); f(c)
    try: r = verify(*args, c, 1e-12)
    except AssertionError as e: r = (False, "assertion")
    except Exception as e: r = (False, repr(e)[:60])
    print("%-40s %s" % (name, "ACCEPTED !!!" if r[0] else "rejected: %s" % (str(r[1])[:90])))
def drop_last(c): c['parts'].pop()
def drop_step(c): c['parts'].pop(3)
def double(c): c['parts'].insert(3, c['parts'][3])
def grid(c): c['ys'][3] = (c['ys'][3]+c['ys'][4])/2
def coef(c): c['parts'][2][5][0][4, 0] += arb(1e-9)
def coef2(c): c['A'][3][0][2, 0] += arb(1e-9)
def negu(c):                                              # W -> -W gives u_c<0
    for P in [c['A']]+c['parts']:
        for i in ((4, 5, 7, 8) if P is c['A'] else (2, 4, 5, 6)): P[i] = [-x for x in P[i]]
def zerou(c): c['A'][8] = [x*0 for x in c['A'][8]]
def deriv(c): c['parts'][-1][5][1] = c['parts'][-1][5][1]*0
def comp(c): c['parts'][0] = c['parts'][0][:9]
for n, f in (("last step missing", drop_last), ("one step missing", drop_step), ("one step doubled", double), ("grid point moved", grid), ("coefficient changed by 1e-9", coef), ("axis coefficient changed by 1e-9", coef2), ("u -> -u", negu), ("u_c=0", zerou), ("xi-derivative removed", deriv), ("component missing", comp)): t(n, f)
t("other charge (1.6001)", lambda c: None, (ac, ah, (16001, 10000))); t("other amplitude (+1e-6)", lambda c: None, (ac+2**-20, ah, q)); t("interval 1.5 times wider", lambda c: None, (ac, ah*1.5, q))
