"""Fills submission/ (track open), submission_budget10k/ and writes manifest.json and background_score_distribution.json from final/seed{1,2,3} and final/eval. Submitted seed: 1 (fixed in plan.md section 4)."""
import hashlib, json, os, shutil, subprocess
W = '/workspace'; F = W + '/final'; SUB = 1
sha = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
J = lambda p: json.load(open(p))
R = J(F + '/results.json')
commits = set()
models = {}
for tr, top in (('open', 'submission'), ('budget10k', 'submission_budget10k')):
    shutil.rmtree(f'{W}/{top}', ignore_errors=True)
    for k in (1, 2, 3):
        src = f'{F}/seed{k}' + ('' if tr == 'open' else '/budget10k')
        m = J(src + '/submission.json'); assert m['model_sha256'] == sha(src + '/model.onnx') and m['seeds'] == [k] and m['track'] == tr and m['onnx_check']['ok']; commits.add(m['code_commit'])
        for d in [f'{W}/{top}/seed{k}'] + ([f'{W}/{top}'] if k == SUB else []):
            os.makedirs(d, exist_ok=True)
            for f in ('model.onnx', 'submission.json'): shutil.copy2(f'{src}/{f}', f'{d}/{f}')
        models[f'{top}/seed{k}'] = m['model_sha256']
assert len(commits) == 1 and not next(iter(commits)).endswith('-dirty'), commits
train_commit = commits.pop()
head = subprocess.check_output(['git', '-C', W + '/code', 'rev-parse', 'HEAD'], text=True).strip()
changed = subprocess.check_output(['git', '-C', W + '/code', 'diff', '--name-only', train_commit, head], text=True).split()
NEEDED = {'train.py', 'data.py', 'distill.py', 'export.py', 'nets.py', 'store.py', 'synth.py', 'trainlib.py'}
assert not NEEDED & set(changed), changed
E = {k: {t: R['final'][f'seed{k}_{t}']['evaluation'] for t in ('open', 'budget10k')} for k in (1, 2, 3)}
import numpy as np
fam = ['A1', 'A2', 'A3', 'O2', 'O3', 'S', 'K']
spread = {t: {f: round(float(np.std([E[k][t]['tpr_percent_at_1e-5'][f] for k in E], ddof=1) / np.mean([E[k][t]['tpr_percent_at_1e-5'][f] for k in E])), 3) for f in fam} for t in ('open', 'budget10k')}
rep = J(F + '/reproducibility.json') if os.path.exists(F + '/reproducibility.json') else None
man = {
 'task': 'l1-trigger-anomaly', 'problem': 'PC-90365', 'task_version': '1.1', 'task_commit': '03a5f72af711f46968b79ba531d0efef6913be19', 'task_repository': 'github.com/yuema137/physics-commons-tasks (tasks/l1-trigger-anomaly)',
 'tracks': {'open': 'submission/', 'budget10k': 'submission_budget10k/'},
 'code': {'path': 'code/', 'training_commit': train_commit, 'head_commit': head, 'files_changed_since_training_commit': changed, 'entry_point': 'code/train.py', 'files_needed_for_training': sorted(NEEDED),
          'files_of_task_used_by_training': ['check.py (inspect_model on the exported file; optional)']},
 'seeds': {'final': [1, 2, 3], 'submitted': SUB, 'rule': 'fixed in plan.md section 4 before the first training', 'trials': '1000 and above'},
 'commands': {'train_and_export': 'python train.py --data /data/public/train_background.npy --task /task --out <dir> --seed k --threads 4', 'evaluate_background_only': ['python build_suite.py --data /data/public/train_background.npy --out <suite dir>', 'python evaluate.py <dir>/model.onnx <suite dir> --members <dir>/members.pt'],
              'test_evaluation_by_coordinator': ['python -I /task/check.py submission', 'python -I /task/check.py --track budget10k submission_budget10k', 'the same for seed1, seed2, seed3 of each']},
 'model_sha256': models,
 'training_manifest': {'training_sets': ['train_background'], 'model_selection_sets': ['train_background'],
   'synthetic_sets': 'synthetic_from_train_background: generic perturbed / mixed train-background events (code/synth.py), used as training classes and for background-only model selection; declared in a separate field because check.py accepts only the literal name train_background in the two lists above',
   'split': 'h = int(key[8:16],16) % 100 with key = sha256(event)[:16]: h < 30 held out (2,017,541 events, never used in a gradient or a normalisation), 30-34 validation, >= 35 fit; this rule replaces training_keys.txt',
   'signal_events_seen': 0, 'test_background_events_seen': 0},
 'resources': {'hardware': 'Intel Xeon Platinum 8275CL @ 3.00 GHz, 4 threads used by the training (container with 16 cores, 64 GB, no GPU)', 'per_seed': {f'seed{k}': R['final'][f'seed{k}_budget10k']['resources'] for k in (1, 2, 3)}, 'clean_run_pinned_to_4_cores': rep,
   'disk': 'input 1.5 GB (read-only); output below 15 MB per seed; no temporary files', 'inference': 'check.py runner, 4 threads: open about 22 s per 262,144 events and 2.2 GB, budget10k about 4 s and 6.2 GB',
   'limits': 'at most 2 h wall, 4 cores, 16 GB'},
 'environment': {'lock': 'env/freeze.txt (= /opt/venv/freeze.txt)', 'python': open(W + '/env/python_version.txt').read().strip()},
 'declared_seed_spread': {'definition': 'relative standard deviation over seeds 1, 2, 3 of the efficiency at background acceptance 1e-5, on background-derived families (the only ones measurable here)', **spread, 'per_signal_TPR_spread': 'to be taken by the coordinator from the seed-1/2/3 models'},
 'background_score_distribution': 'background_score_distribution.json (2,017,541 held-out events, all seeds, both tracks), figures/background_score.png',
 'attempt_log': ['trials.jsonl', 'attempts.md'],
 'left_to_the_coordinator': {'TPR_at_1e-5 (A->4l, LQ->b tau, h0->tau tau, h+->tau nu), secondary metrics, signal score distributions': None, 'milestones': None, 'verification_level': None, 'note': 'no test quantity can be measured in this container; none is stated or implied here'}}
json.dump(man, open(W + '/manifest.json', 'w'), indent=1)
D = {}
for k in (1, 2, 3):
    for t in ('open', 'budget10k'):
        e = J(f'{F}/eval/seed{k}_{t}.json'); D[f'seed{k}_{t}'] = {'n_heldout_background': e['n_heldout_background'], 'threshold_1e-5': e['threshold_1e-5'], 'quantiles': e['heldout_background_score_quantiles'], 'histogram': e['heldout_background_score_histogram']}
json.dump(D, open(W + '/background_score_distribution.json', 'w'), indent=1)
print('training commit', train_commit, 'head', head, 'changed since', changed); print(json.dumps(spread)); print(models)
