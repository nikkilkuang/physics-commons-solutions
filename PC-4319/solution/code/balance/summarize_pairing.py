"""Worst deviation between the computed pairing J/(mD) and the prediction, over all configurations and s != 1.
Reads out_pairing_*.txt. For s = 1 the prediction is 0, so the absolute value is reported separately."""
import glob, re
from collections import defaultdict
rel = defaultdict(lambda: (0.0, "")); ab = defaultdict(lambda: (0.0, ""))
num = r'[-+]\d+\.\d+'
for f in sorted(glob.glob('out_pairing_*.txt')):
    name = f[len('out_pairing_'):-4]
    for line in open(f):
        if not line.startswith('m='):
            continue
        m = line.split()[0][2:]
        pairs = re.findall(rf'({num})/\s*({num})', line)
        assert len(pairs) == 5, line
        for (a, b), s in zip(pairs, (0.5, 0.8, 1.0, 1.25, 2.0)):
            a, b = float(a), float(b)
            if s == 1.0:
                ab[m] = max(ab[m], (abs(a - b), name))
            else:
                rel[m] = max(rel[m], (abs(a - b) / abs(b), f'{name} s={s}'))
for m in rel:
    print(f'm={m}: worst relative deviation {rel[m][0]:.1e} ({rel[m][1]}); at s=1 worst |J/(mD)| = {ab[m][0]:.3f} ({ab[m][1]})')
