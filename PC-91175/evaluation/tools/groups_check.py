"""Container or host with numpy: do the columns of groups.py follow the stated rule (odd popcount, 1..63) and give a resolution-IV two-level design?"""
import itertools, sys
sys.path.insert(0, '/sub/training')
import numpy as np
from groups import OPTIONS, GROUPS
cols = [c for *_, c in OPTIONS]; odd = [c for c in range(1, 64) if bin(c).count('1') % 2]
print('options', len(OPTIONS), 'distinct columns', len(set(cols)), 'all odd popcount', all(c in odd for c in cols), 'unused odd column(s)', sorted(set(odd) - set(cols)))
X = np.array([[1 if bin(r & c).count('1') % 2 else -1 for c in sorted(set(cols))] for r in range(64)])
print('balanced', bool((X.sum(0) == 0).all()), 'two-factor orthogonal', bool((X.T @ X == 64 * np.eye(X.shape[1])).all()),
      'three-factor orthogonal (no main effect aliased with a two-factor interaction)', all(int((X[:, i] * X[:, j] * X[:, k]).sum()) == 0 for i, j, k in itertools.combinations(range(X.shape[1]), 3)))
print('groups', len(GROUPS), 'distinct settings', len({repr(g) for g in GROUPS}))
