"""T8 (context only, Sec. 6 is not under review): author's numerical rings vs leading order at the same (kappa,Omega1): is the correction bounded as R grows at fixed kappa (fixed r0)?
leading order: Omega^2-1=(1+2u)/(u(2+3u)), |K|^2=(1+u)/(2+3u), r0=|K|/(2 kappa)"""
import json,glob,os,numpy as np
from scipy.optimize import brentq
for f in sorted(glob.glob('solution/data/L*.jsonl')+glob.glob('solution/data/C*.jsonl')):
    L=[json.loads(l) for l in open(f)]; out=[]
    for r in L:
        if abs(r['O2'])>1e-12: continue
        O=r['O1']; 
        try: u=brentq(lambda u:(1+2*u)/(u*(2+3*u))-(O*O-1),1e-8,1e8)
        except Exception: continue
        R=np.sqrt(u); k=np.sqrt((1+u)/(2+3*u)); r0=k/(2*r['kap']); mu=r0/2; S=8*np.pi**2*mu*mu*R*np.sqrt(2+3*u); J=np.pi*mu*u*np.sqrt((1+3*u)*(2+3*u)); eps=r0*np.sqrt(1+u)/R
        out.append((r['kap'],O,R,eps,r['S']/S,r['J1']/J,r['kerr'],r['xi2']))
    if not out: continue
    out.sort(key=lambda z:z[2]); sel=[out[i] for i in sorted(set(np.linspace(0,len(out)-1,5).astype(int)))]
    print(os.path.basename(f),' '.join('[k=%.2f O=%.3f R=%.2f eps=%.3f S/S0=%.3f J/J0=%.3f xi2=%.0e]'%(z[0],z[1],z[2],z[3],z[4],z[5],z[7]) for z in sel))
