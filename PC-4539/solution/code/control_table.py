"""table of solution.md 5.10 from data/control_rounded_[abcd].json"""
import json,glob,os
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','data'); R={}
for f in sorted(glob.glob(os.path.join(D,'control_rounded_[abcd].json'))): R.update({(r['w'],r['T'] or 1e9):r for r in json.load(open(f)) if r['s']>1e-3})
print('| w | T | s | e = T(ψ/r₀+1) | T k/r₀, active side | T k/r₀, inactive side | |'); print('|'+'---|'*7)
for (w,T),r in sorted(R.items()): a,b=max(r['kT']),min(r['kT']); j=a/b>1.03; print('| %g | %s | %.4f | %.4f | %s | %s | %s |'%(w,'∞' if T>1e8 else '%g'%T,r['s'],r['e'],'%.3f'%a if j else '%.3f'%a,'%.3f'%b if j else '',('jump' if a/b>1.1 else 'end point within the resolution' if j else 'no jump (steepest point)')))
