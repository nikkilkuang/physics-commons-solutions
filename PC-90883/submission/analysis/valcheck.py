"""All section-9 tests of the pinned check.py on the VALIDATION file (no score: the official level needs the test file).

  python valcheck.py --submission A.parquet B.parquet C.parquet --reference R1.parquet R2.parquet R3.parquet [--report out.json]

Files have the columns row and qr, or are .npy files with logits (then the temperature is fitted first, as in the training program).
--truth: the validation file. The matched reference also stands in for the standard reference, because the published files of the standard are predictions for the test events."""
import argparse, json
import numpy as np
import pyarrow.parquet as pq
import torch
import metrics

def read(p):
    if p.endswith('.npy'):
        z = torch.from_numpy(np.load(p)).double(); y = torch.from_numpy(Y).double(); return np.tanh((z * metrics.temperature(z, y)).numpy() / 2)
    t = pq.read_table(p); q = np.empty(t.num_rows); q[t['row'].to_numpy()] = t['qr'].to_numpy(); return q

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--submission', nargs='+', required=True); ap.add_argument('--reference', nargs='+', default=[]); ap.add_argument('--report'); ap.add_argument('--truth', default='/data/TFlaT_validation_samples.parquet'); a = ap.parse_args()
    check = metrics.checker(); Y, content, tracks = check.load_truth(a.truth)
    S, R = [read(p) for p in a.submission], [read(p) for p in a.reference]
    man = {"submission": {"networks_per_seed": 1, "training_events_per_seed": 715040256}, "reference": {"networks_per_seed": 1, "training_events_per_seed": 715040256}}
    rep = check.evaluate(Y, content, tracks, S, R, R if len(R) >= 3 else [], man, published=True)
    e = [rep[f'S{i+1}.eps'] for i in range(len(S))]; print('VALIDATION file, not a score. eps of the submission seeds', [round(x, 5) for x in e], 'mean', round(float(np.mean(e)), 5), 'scatter', round(float(np.std(e, ddof=1)), 5))
    if len(R) >= 3:
        e = [rep[f'R{i+1}.eps'] for i in range(len(R))]; print('matched reference', [round(x, 5) for x in e], 'mean', round(float(np.mean(e)), 5), 'scatter', round(float(np.std(e, ddof=1)), 5))
        print(f"gain {100*rep['G']:.2f}%, one-sided 95% lower bound {100*rep['G.lower']:.2f}% | L3: d {rep['L3.d']:.5f}, t*sigma {rep['L3.t']*rep['L3.sigma']:.5f}, {'PASS' if rep['L3.pass'] else 'fail'}")
        for k in [k for k in rep if k.startswith('cond.') and k.endswith('.pass')]:
            b = k[:-5]; print(f"   {b[5:]:8s} change {rep.get(b+'.d')if rep.get(b+'.d') is None else round(rep[b+'.d'],5)}  tolerance {rep.get(b+'.tolerance') if rep.get(b+'.tolerance') is None else round(rep[b+'.tolerance'],5)}  hard {rep.get(b+'.hard') if rep.get(b+'.hard') is None else round(rep[b+'.hard'],5)}  {'ok' if rep[k] else 'not tested' if rep[k] is None else 'FAIL'}")
        print('all conditions:', rep['conditions.pass'], '| level the numbers would give:', rep['milestone'])
    if a.report: json.dump(rep, open(a.report, 'w'), indent=0)
