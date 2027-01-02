"""Part A/C: exact final inequality chain and a separate re-derivation of the
moment-size loss for every band record.

Chain claimed per record:  L = B_lo + e + (R_0 - sum_{a!=0}|R_a| b_a) + d
  B_lo : lower end of the Arb enclosure of the scalar offset  (scalar record 'base'[0])
  e    : scalar shell residual total                          (scalar record 'lower')
  R_a  : rational coefficient residuals                        (moment record 'residuals')
  b_a  : upper bounds on |orbit moment a| on the band          (re-derived here)
  d    : spectral lower bound                                  (spectrum record 'lower')
"""
import json
import sys
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement, permutations

from flint import arb, ctx

sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parent))
from common import OUT, VPLUS, ins, load, records  # noqa: E402

ctx.prec = 200


def A(q):
    q = Q(q)
    return arb(q.numerator) / arb(q.denominator)


# ---- separate orbit-moment enumeration (same indexing convention as the record) ----
COORD = list(combinations_with_replacement(range(5), 2))          # 15 slots per matrix
MASK = [(1 << a) ^ (1 << b) for a, b in COORD] * 2                  # sign character per slot
PERMS = []
for p in permutations(range(5)):
    m = [COORD.index(tuple(sorted((p[a], p[b])))) for a, b in COORD]
    PERMS.append(m + [x + 15 for x in m])


def orbit_keys():
    keys = []
    for k in range(5):
        pool = set()
        for key in combinations_with_replacement(range(30), k):
            x = 0
            for i in key:
                x ^= MASK[i]
            if x == 0:
                pool.add(key)
        while pool:
            key = min(pool)
            orb = {tuple(sorted(P[i] for i in key)) for P in PERMS}
            keys.append(key)
            pool -= orb
    return keys


KEYS = orbit_keys()


def moment_bounds(s1):
    """Rigorous (Arb) upper bounds on |orbit mean| for every key on s <= s1."""
    s = A(s1)
    H = (4 * s / 5).sqrt().exp()                    # max eigenvalue of X and X^{-1}
    cap = {'axis': H - 1, 'edge': (H - 1 / H) / 2}  # sup |entry|
    rms = {'axis': (H * s / 5).sqrt(), 'edge': (H * s / 20).sqrt()}  # sqrt(orbit mean of square)
    out = []
    for key in KEYS:
        if not key:
            out.append(arb(1)); continue
        kinds = ['axis' if COORD[i % 15][0] == COORD[i % 15][1] else 'edge' for i in key]
        if len(key) == 1:
            assert kinds == ['axis']
            out.append(s / 5); continue
        best = None
        cand = [arb(1)]
        for t in kinds:
            cand[0] *= cap[t]
        for i, j in combinations(range(len(kinds)), 2):
            v = rms[kinds[i]] * rms[kinds[j]]
            for l, t in enumerate(kinds):
                if l not in (i, j):
                    v *= cap[t]
            cand.append(v)
        for v in cand:
            if best is None or v.upper() < best.upper():
                best = v
        out.append(best)
    return out


def main():
    assert len(KEYS) == 166, len(KEYS)
    res = []
    for obj, rev, lo, hi, k in records():
        z, C, M, R, S = load(k)
        assert [Q(str(v)) for v in z['shape']] == [Q(lo), Q(hi)]
        assert z['objective'] == obj and z['reverse'] == rev and z['center_mode'] == 'just_d'
        closed = [t for t in S if not t['open'] and Q(t['lower']) == Q(C['spectral_lower'])]
        assert len(closed) >= 1
        sp = closed[0]
        d = Q(sp['lower'])
        base_lo, base_hi = Q(R['base'][0]), Q(R['base'][1])  # exact binary value of the float, as the census uses
        e = Q(R['lower'])
        shell_sum = sum(Q(t['lower']) for t in R['shells'])
        res_ = [Q(r) for r in M['residuals']]
        assert len(res_) == 166 and Q(M['constant']) == res_[0]
        their_loss = Q(M['loss'])
        # separate loss (upper bound, Arb)
        b = moment_bounds(Q(hi))
        loss = arb(0)
        for j in range(1, 166):
            loss += abs(A(res_[j])) * b[j]
        loss_up = Q(int((loss.upper() * 2**80).ceil().unique_fmpz()), 2**80)
        mom_mine = res_[0] - loss_up
        mom_theirs = Q(M['lower'])
        V_theirs = base_lo + e + mom_theirs + d
        V_mine = base_lo + e + mom_mine + d
        rec = dict(objective=obj, orientation=rev, band=[lo, hi], key=k,
                   base=[float(base_lo), float(base_hi)], base_width=float(base_hi - base_lo),
                   scalar_e=float(e), scalar_e_le_shell_sum=bool(e <= shell_sum),
                   moment_constant=float(res_[0]), loss_theirs=float(their_loss),
                   loss_mine_upper=float(loss_up), loss_diff=float(loss_up - their_loss),
                   spectral_d=str(d), spectral_nodes=sp['nodes'], spectral_open=sp['open'],
                   L_record=float(Q(C['lower'])), L_record_equals_sum=bool(Q(C['lower']) == V_theirs),
                   L_mine=float(V_mine), margin_record=float(Q(C['lower']) - VPLUS[obj]),
                   margin_mine=float(V_mine - VPLUS[obj]))
        assert Q(C['lower']) == V_theirs, k
        assert Q(M['lower']) == Q(M['constant']) - their_loss
        res.append(rec)
        print(f"{obj:6s} {rev} [{lo},{hi}]  L-v+ rec={rec['margin_record']:.6e} mine={rec['margin_mine']:.6e}"
              f"  loss diff={rec['loss_diff']:.3e} base width={rec['base_width']:.1e} e<=sum:{rec['scalar_e_le_shell_sum']}",
              flush=True)
    (OUT / 'chain.json').write_text(json.dumps(res, indent=1) + '\n')


if __name__ == '__main__':
    main()
