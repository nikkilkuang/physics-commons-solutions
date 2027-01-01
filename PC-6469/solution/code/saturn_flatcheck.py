"""AdS5 Saturns at small size against the exact flat Saturn (saturn_flat.py): ratios S_r,S_h,J_r,J_h to the flat values at the same kappa/Omega, and
the same ratios divided by the thin-ring/leading AdS correction; the ratios must tend to 1 as 1/Omega^2 -> 0."""
import sys,json,os
from saturn_flat import *
data=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'data')
for t in sys.argv[1:] or ['S11','SA38f']:
    for l in open(os.path.join(data,t+'.jsonl')):
        r=json.loads(l); w=r['kap']/r['O1']; O=r['O1']; z=flat(w,12)[0]
        print('%-4s k=%.3f O=%.3f w=%.3f 1/O^2=%.4f | ratios S_r %.4f S_h %.4f J_r %.4f J_h %.4f | (ratio-1)*O^2: %.2f %.2f %.2f %.2f'%((t,r['kap'],O,w,1/O**2)+tuple(v for v in (r['Sr']*O**3/z['Sr'],r['Sc']*O**3/z['Sh'],r['J1r']*O**3/z['Jr'],r['J1c']*O**3/z['Jh']))+tuple((v-1)*O*O for v in (r['Sr']*O**3/z['Sr'],r['Sc']*O**3/z['Sh'],r['J1r']*O**3/z['Jr'],r['J1c']*O**3/z['Jh']))))
