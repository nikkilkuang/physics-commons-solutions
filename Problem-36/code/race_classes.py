"""best exact end design of every combination of coil types in runs/race_b (long descents with the exact polisher), with the functions of check.py: admissible or not, J on the fine grid   -> analysis/race_b_classes.json"""
import os, sys, json, glob, collections, importlib.util
os.environ['JAX_PLATFORMS'] = 'cpu'; sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); os.chdir('/workspace')
import numpy as np, gather
sp = importlib.util.spec_from_file_location('check', '/task/check.py'); ck = importlib.util.module_from_spec(sp); sp.loader.exec_module(ck); modes = ck.load_target(); C = collections.defaultdict(list); out = {}
for f in glob.glob('runs/race_b/d_*.npz'):
    z = np.load(f)
    if 'xe' in z.files: x = np.asarray(z['xe']).reshape(-1); C[str(gather.label(x[None])[0])].append((float(np.asarray(z['Je']).reshape(-1)[-1]), os.path.basename(f), x))
for a in C:
    for J, f, x in sorted(C[a], key=lambda c: c[0]):
        cs = [np.array(c) for c in x[:396].reshape(4, 3, 33)]
        try: ck.geometry(cs, modes); out[a] = dict(J=float(ck.resolution(cs, np.r_[1.0, x[396:]], modes, True)['J']), file=f, exact_designs=len(C[a])); break
        except ck.Bad: continue
json.dump(out, open('analysis/race_b_classes.json', 'w'), indent=1); [print(a, out[a]) for a in sorted(out, key=lambda a: out[a]['J'])]
