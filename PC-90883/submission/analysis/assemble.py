"""Builds /workspace/submission from the trained networks. Every step checks what it copies; nothing is left out silently.

  python assemble.py [--seeds ...] [--reference-seeds ...] [--no-id-run /workspace/runs/final_no_id/seed1] [--cost cost.json] [--val FILE] [--out FOLDER] [--rehearsal]

It stops if a seed that was started with the final settings is missing, if the working copy of the code is not exactly a commit, if the training files of that commit differ from those that trained a seed, if a reference network
has seen fewer training events than a network of the submission, or if the statement still holds placeholders. --rehearsal: with stand-in networks; these four conditions are only reported."""
import argparse, glob, hashlib, json, os, re, shutil, subprocess, sys, time
import numpy as np
import pyarrow as pa
import pyarrow.parquet as pq

ap = argparse.ArgumentParser()
ap.add_argument('--final', default='/workspace/runs/final'); ap.add_argument('--seeds', type=int, nargs='+', default=[1, 2, 3, 1301, 1302, 1303])
ap.add_argument('--no-id-run', default=''); ap.add_argument('--val', default='/data/TFlaT_validation_samples.parquet'); ap.add_argument('--out', default='/workspace/submission')
ap.add_argument('--reference', default='/workspace/runs/reference_out'); ap.add_argument('--reference-work', default='/workspace/runs/reference'); ap.add_argument('--reference-seeds', type=int, nargs='*', default=[1, 2, 3, 4, 5, 6, 7])
ap.add_argument('--code', default='/workspace/final')
ap.add_argument('--cost', default='', help='output of cost.py for the first seed')
ap.add_argument('--statement', default='/workspace/statement_draft.md'); ap.add_argument('--rehearsal', action='store_true')
a = ap.parse_args()
STARTED, REFERENCES = {1, 2, 3, 1301, 1302, 1303}, {1, 2, 3, 4, 5, 6, 7}          # every seed that was ever started with the final settings, and every reference seed (log.md, 2026-12-28 21:59 and 22:05)
O = a.out; J = os.path.join
sys.path.insert(0, '/workspace/code'); import metrics
check = metrics.checker()
sha = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
def put(src, dst):
    os.makedirs(os.path.dirname(dst), exist_ok=True); shutil.copy2(src, dst); assert sha(src) == sha(dst)
def run(*c, **k):
    print('+', ' '.join(map(str, c)), flush=True); subprocess.run([str(x) for x in c], check=True, **k)

def need(ok, text):
    print(('ok: ' if ok else 'PROBLEM: ') + text, flush=True)
    if not ok and not a.rehearsal: sys.exit('stopped: ' + text)
need(set(a.seeds) == STARTED, f'submission seeds {sorted(a.seeds)}, started with the final settings: {sorted(STARTED)}'); need(set(a.reference_seeds) == REFERENCES, f'reference seeds {sorted(a.reference_seeds)}, started: {sorted(REFERENCES)}')
git = lambda *c: subprocess.run(['git', '-C', a.code, *c], check=True, capture_output=True, text=True).stdout.strip()
need(not git('status', '--porcelain'), f'{a.code} is exactly its commit'); HEAD = git('rev-parse', 'HEAD'); commits = {}
for s in a.seeds:                                        # the program that trained this seed: the job file names the snapshot, whose commit was checked file by file (COMMIT.txt)
    jobs = [open(f).read().split() for f in glob.glob('/workspace/runs/queue/*/*.job')]; words = [w for w in jobs if re.search(rf'seed{s}\b|seed.* {s} ', ' '.join(w)) and ('--no-id' not in w) and ('fit_seed.py' in w[0] or 'isolated_training.sh' in ' '.join(w))]
    snap = [next(x for x in w if 'final_code/' in x) for w in words]; snap = {x if os.path.isdir(x) else os.path.dirname(x) for x in snap}; need(len(snap) == 1, f'seed {s} was trained by {sorted(snap)}')
    commits[s] = open(J(min(snap), 'COMMIT.txt')).read().strip() if len(snap) == 1 else None
    if commits[s]:
        d = git('diff', '--stat', commits[s], HEAD, '--', 'features.py', 'data.py', 'model.py', 'muon.py', 'train.py', 'metrics.py', 'config.json'); need(not d, f'seed {s}: features, data, model, optimiser, training loop and settings of {commits[s][:7]} = those of {HEAD[:7]} {d}')
        d = git('diff', '-U0', commits[s], HEAD, '--', 'fit_seed.py').splitlines(); d = [l for l in d if l[:1] in '+-' and l[:3] not in ('+++', '---')]; print(f'   fit_seed.py of seed {s}: {len(d)} changed lines', *d, sep='\n      ')
        need(all('PYTORCH_CUDA_ALLOC_CONF' in l or not l[1:].strip() or 'noqa: E402' in l or l[0] == '-' for l in d), f'seed {s}: only the memory setting differs in fit_seed.py')
# 1 code
for f in ('features.py', 'data.py', 'model.py', 'muon.py', 'train.py', 'metrics.py', 'fit_seed.py', 'predict.py', 'tests.py', 'cost.py', 'config.json'):
    put(J(a.code, f), J(O, 'code', f))
put('/workspace/reference_tflat/predict_reference.py', J(O, 'reference', 'predict_reference.py'))
for f in ('run_tflat.py', 'run_tflat_original.py', 'resume.py', 'gpu.py', 'check_pinned.py'):
    if os.path.exists(J('/workspace/reference_tflat', f)): put(J('/workspace/reference_tflat', f), J(O, 'reference', 'code', f))
put('/opt/venv/freeze.txt', J(O, 'environment_lock.txt'))
put('/workspace/code/derivation/constants.py', J(O, 'derivation', 'constants.py'))          # how the detector constants were measured on the training file
for f in ('valcheck.py', 'm2.py', 'figures.py', 'make_tables.py', 'build_readme.py', 'groups.py', 'averages.py', 'robust.py', 'votes.py', 'mass_peaks.py', 'single_column.py', 'eop_check.py', 'fingerprint_final.py', 'cpu_check.py', 'duplicates.py', 'near_duplicates.py', 'candidates_cpu_gpu.py', 'subset_fit.py', 'raw_id_fit.py', 'learning_final.py', 'verification_sim.py', 'relative_xy_fit.py', 'other_columns_check.py', 'strip_hits_check.py',
          *(J('explore', x) for x in ('stack.py', 'fourbody.py', 'recoil.py', 'exclusive.py', 'fingerprint.py', 'vertex3.py', 'where.py', 'unused3.py', 'ens2.py', 'prec3.py'))): put(J('/workspace/code', f), J(O, 'analysis', f))
open(J(O, 'analysis', 'README.txt'), 'w').write('Programs behind the figures, tables and checks in README.md, as they were used in the working folder: their paths point to it, and they are here to be read. Nothing in this folder is needed for training or prediction.\n')
run('git', '-C', a.code, 'bundle', 'create', J(O, 'final_code.bundle'), '--all'); run('git', '-C', a.code, 'bundle', 'verify', '-q', J(O, 'final_code.bundle'))          # the repository with the commits that COMMIT.txt names
open(J(O, 'COMMIT.txt'), 'w').write(f'Code of the submission: commit {HEAD}\n' + ''.join(f'seed {s} was trained by commit {c}\n' for s, c in commits.items()))
with open(J(O, 'predict.py'), 'w') as f:
    f.write('"""Predictions of the submission: python predict.py --data <file.parquet> --seed <k> --out <file> (see code/predict.py)."""\nimport os\nimport runpy\nimport sys\n\n'
            'code = os.path.join(os.path.dirname(os.path.abspath(__file__)), "code")\nsys.path.insert(0, code)\nrunpy.run_path(os.path.join(code, "predict.py"), run_name="__main__")\n')

# 2 networks, curves, predictions on the validation file, all metrics
Y, content, tracks = check.load_truth(a.val)
def report(qr, path):
    m = metrics.full(qr, Y, content, tracks); json.dump(m, open(path, 'w'), indent=1); return m
rows = {}
for s in a.seeds:
    d = J(a.final, f'seed{s}')
    for f in ('net.pt', 'curves.csv', 'summary.json', 'training.log'): put(J(d, f), J(O, 'networks', f'seed{s}', f))
    p = J(O, 'validation', f'predictions_seed{s}.parquet'); os.makedirs(os.path.dirname(p), exist_ok=True)
    run(sys.executable, '-W', 'ignore', J(O, 'predict.py'), '--data', a.val, '--seed', s, '--out', p)
    t = pq.read_table(p); q = np.empty(t.num_rows); q[t['row'].to_numpy()] = t['qr'].to_numpy()
    summ = json.load(open(J(d, 'summary.json'))); z = np.load(J(d, 'validation_logit.npy'))
    print('   against the values of the training program: rms', np.sqrt(np.mean((np.tanh(z * summ['k'] / 2) - q) ** 2)), 'largest', abs(np.tanh(z * summ['k'] / 2) - q).max())
    raw = metrics.full(np.tanh(z / 2), Y, content, tracks)          # without the scale k, for the remark in the README
    rows[f'submission seed {s}'] = {**report(q, J(O, 'validation', f'metrics_seed{s}.json')), 'eps_without_k': raw['eps'], 'loss_without_k': raw['loss'], 'C_without_k': raw['C'], 'events': summ['training_events_processed'], 'parameters': summ['parameters'], 'seconds': summ['wall_seconds'], 'k': summ['k']}
if a.no_id_run:
    s = json.load(open(J(a.no_id_run, 'summary.json'))); assert s['without_identification_columns']
    for f in ('net.pt', 'curves.csv', 'summary.json', 'training.log'): put(J(a.no_id_run, f), J(O, 'networks_without_identification', f'seed{s["seed"]}', f))
    z = np.load(J(a.no_id_run, 'validation_logit.npy')); rows[f'without the 160 identification columns, seed {s["seed"]}'] = {**report(np.tanh(z * s['k'] / 2), J(O, 'validation', f'metrics_no_id_seed{s["seed"]}.json')), 'events': s['training_events_processed'], 'parameters': s['parameters'], 'seconds': s['wall_seconds'], 'k': s['k']}
T = '/workspace/runs/tflat_no_id'
if os.path.exists(J(T, 'result.json')):          # TFlaT without the identification columns, for comparison (a trial)
    for f in ('result.json', *(J('net1601', x) for x in ('config.yaml', 'curves.csv', 'summary.json', J('ckpt', 'checkpoint.model.keras')))): put(J(T, f), J(O, 'reference', 'without_identification', f))
    put('/workspace/reference_tflat/no_id.py', J(O, 'reference', 'code', 'no_id.py'))
# 3 matched reference
notes = json.load(open(J(a.reference, 'predictions_training.json')))
for s in a.reference_seeds:
    p = J(a.reference, f'predictions_seed{s}.parquet'); put(p, J(O, 'reference', 'validation', f'predictions_seed{s}.parquet'))
    t = pq.read_table(p); q = np.empty(t.num_rows); q[t['row'].to_numpy()] = t['qr'].to_numpy(); r = max(notes[f'seed{s}_net1']['runs'], key=lambda x: x['epochs'])
    times = [int(x) for x in re.findall(r'19131/19131 - (\d+)s', open(f'/workspace/runs/logs/reference_seed{s}.log', errors='replace').read())] if not a.rehearsal else [540] * r['epochs']          # the public code does not record its training time; the log has the time of every epoch
    need(len(times) >= r['epochs'], f'reference seed {s}: time of {len(times)} epochs in the log, {r["epochs"]} trained')
    rows[f'reference seed {s}'] = {**report(q, J(O, 'reference', 'validation', f'metrics_seed{s}.json')), 'events': notes[f'seed{s}_training_events'], 'seconds': sum(times), 'epochs': r['epochs'], 'best_epoch': r['best_epoch'], 'best_step': r['best_step'], 'best_validation_loss': r['best_validation_loss'], 'stopped_early': r['stopped_early']}
for f in glob.glob(J(a.reference, '*')):
    if os.path.isfile(f) and not f.endswith('.parquet'): put(f, J(O, 'reference', os.path.basename(f)))
for s in a.reference_seeds:                              # the reference networks, in the form that predict_reference.py reads
    d, e = J(a.reference_work, notes[f'seed{s}_net1']['chosen']), J(O, 'reference', 'networks', f'seed{s}')          # chosen: the longer training, if one was needed and is better
    for f in ('config.yaml', 'model.py', 'utils.py', 'trainer.py', 'fitter.py', 'LICENSE', 'curves.csv', 'identity.json', 'summary.json', os.path.join('ckpt', 'checkpoint.model.keras')): put(J(d, f), J(e, f))
    p = f'/tmp/reference_check_{s}.parquet'
    run(sys.executable, J(O, 'reference', 'predict_reference.py'), '--data', a.val, '--seed', s, '--out', p)
    x, y = (np.asarray(pq.read_table(f)['qr']) for f in (p, J(O, 'reference', 'validation', f'predictions_seed{s}.parquet')))
    print('   against the predictions written at the end of the training: rms', np.sqrt(np.mean((x - y) ** 2)), 'largest', abs(x - y).max()); assert np.sqrt(np.mean((x - y) ** 2)) < 1e-3 and abs(x - y).max() < 0.02          # the limits of the task for a rerun; TFlaT's prediction is not exactly repeatable (the task authors saw 0.0004 and 0.012)
json.dump(rows, open(J(O, 'validation', 'all_metrics.json'), 'w'), indent=1)
# 4 manifest (the hashes of the test predictions are added by check.py --write-hashes), statement, script for the coordinator
summ = [json.load(open(J(a.final, f'seed{s}', 'summary.json'))) for s in a.seeds]
refs = [notes[f'seed{s}_training_events'] for s in a.reference_seeds]
man = {"fit_files": ["TFlaT_training_samples.parquet"], "choose_files": ["TFlaT_validation_samples.parquet"], "outside_information": [], "recipe_only": False,
       "submission": {"networks_per_seed": 1, "training_events_per_seed": max(x['training_events_processed'] for x in summ)},
       "reference": {"networks_per_seed": 1, "training_events_per_seed": min(refs)} if refs else None, "test_evaluations": 0, "code_commit": HEAD, "training_commits": {str(s): c for s, c in commits.items()},
       "eps_without_id_columns": next((round(m['eps'], 6) for k, m in rows.items() if k.startswith('without the 160')), None), "cost": json.load(open(a.cost)) if a.cost else None, "sha256": {}}
json.dump(man, open(J(O, 'manifest.json'), 'w'), indent=1)
need(bool(refs) and man['reference']['training_events_per_seed'] >= man['submission']['training_events_per_seed'], f"training events per seed: submission at most {man['submission']['training_events_per_seed']:,}, reference at least {min(refs, default=0):,}")
put('/workspace/code/run_on_test.sh', J(O, 'run_on_test.sh'))
text = [l for l in open(a.statement).read().splitlines() if l.strip() and not l.startswith('<!--')]          # the four answers (each may have further lines) and the open signature
assert [l[:2] for l in text if l[:2] in ('1.', '2.', '3.', '4.')] == ['1.', '2.', '3.', '4.'] and text[0].startswith('1.') and sum(l.startswith('Signed:') for l in text) == 1 and text[-1].startswith('Signed:'); need(not any('[' in l for l in text), 'the statement holds no [placeholder]'); need(text[-1] == 'Signed: <name of the submitter>', 'the signature is left open in the form that check.py refuses'); open(J(O, 'statement.txt'), 'w').write('\n'.join(text) + '\n')
print('   budget: submission', man['submission'], 'reference', man['reference'])
for k, m in rows.items(): print(f"{k:55s} eps {m['eps']:.5f} loss {m['loss']:.5f} auc {m['auc']:.5f} C {m['C']:.4f}")
print('done', time.strftime('%H:%M:%SZ', time.gmtime()))
