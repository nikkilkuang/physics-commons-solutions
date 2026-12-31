"""Artefact check: how well does every single input column predict the flavour (AUC, from 1/2 up)? A column that carries the label by accident would stand out.   python single_column.py [row groups]"""
import sys
sys.path.insert(0, '/workspace/final')
import numpy as np, pyarrow.parquet as pq, features
from concurrent.futures import ThreadPoolExecutor
from scipy.stats import rankdata
g = int(sys.argv[1]) if len(sys.argv) > 1 else 3; f = pq.ParquetFile('/data/TFlaT_validation_samples.parquet'); n = features.names(); t = f.read_row_groups(list(range(g)), columns=n + ['qrCombined']); y = t['qrCombined'].to_numpy() == 1; P, N = y.sum(), (~y).sum()
def auc(c): r = rankdata(np.nan_to_num(t[c].to_numpy())); return (r[y].sum() - P * (P + 1) / 2) / (P * N)
with ThreadPoolExecutor(6) as p: A = np.array(list(p.map(auc, n)))
o = np.argsort(-abs(A - .5)); err = np.sqrt((P + N + 1) / (12 * P * N)); print(f'{len(y)} events, {len(n)} columns; statistical error of an AUC {err:.4f}'); [print(f'   {A[i]:.4f}  {n[i]}') for i in o[:max(12, int((abs(A - .5) > 5 * err).sum()))]]
print('columns more than 5 errors from 1/2:', int((abs(A - .5) > 5 * err).sum()))
q = np.stack([t[f'getVariableByRank(pi+:tflat, p, charge, {k})'].to_numpy() for k in range(1, 11)], 1); K = np.stack([t[f'getVariableByRank(pi+:tflat, p, kaonID, {k})'].to_numpy() for k in range(1, 11)], 1)
r = rankdata((q * np.nan_to_num(K)).sum(1)); print(f'for comparison, sum of charge x kaonID over the tracks: {(r[y].sum() - P * (P + 1) / 2) / (P * N):.4f}')
