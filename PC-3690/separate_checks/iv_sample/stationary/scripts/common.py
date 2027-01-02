"""Shared helpers for the separate stationary-centre re-check (reviewer code)."""
import json
from fractions import Fraction as Q
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]  # edited for this submission (was an absolute path)
DATA = ROOT / 'data' / 'center_matrix'
CERT = DATA / 'certified'
OUT = ROOT / 'out'

BANDS = [('.039', '.14'), ('.14', '.28'), ('.28', '.44'), ('.44', '.56'), ('.56', '.65'),
         ('.65', '.70'), ('.70', '.74'), ('.74', '.76')]
# Rational ceilings of the comparison values used by the proof (given to us).
VPLUS = {'E3': Q('68.831070127'), 'Wilson': Q('26.231529092')}


def ins(v):
    """Exact rational the run's verifier uses for a JSON float: Fraction(str(float))."""
    return Q(str(float(v)))


def key_for(obj, rev, lo, hi):
    mid = '97' if float(hi) <= 0.65 else '145'
    return f'just_d_{obj}_{rev}_{float(lo):g}_{float(hi):g}_{mid}_7_1.0039_tight_conditioned_mesh_area1.00195'


def records():
    for lo, hi in BANDS:
        for obj in ('Wilson', 'E3'):
            for rev in (0, 1):
                k = key_for(obj, rev, lo, hi)
                f = DATA / (k + '_dual.json')
                assert f.exists(), f
                yield obj, rev, lo, hi, k


def load(k):
    z = json.loads((DATA / (k + '_dual.json')).read_text())
    g = lambda s: json.loads((CERT / (k + '_dual_' + s + '.json')).read_text())
    C, M, R = g('all'), g('moment'), g('scalar')
    S = [json.loads(w.read_text()) for w in sorted(CERT.glob(k + '_dual_spectrum_*.json'))]
    return z, C, M, R, S


def spectral_terms(z):
    """h = sum coeff * prod traces[i]; traces[0..3]=tr T^1..T^4, traces[4..7]=tr U^1..U^4."""
    return [(tuple(int(i) for i in keys), ins(c)) for keys, c in z['spectral']]
