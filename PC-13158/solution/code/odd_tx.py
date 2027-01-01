"""job list for the spectra with odd N at the crossing temperature T_x(N) (crossing7.py, control2.py): one further temperature per fugacity and size, so that the odd-N levels are interpolated between two temperatures (values and derivatives) instead of continued linearly.
usage: odd_tx.py Nmax  -> lines 'N xi:T;xi:T;...' on stdout"""
import json,os,sys
from atdata import DATA
NM=int(sys.argv[1]) if len(sys.argv)>1 else 19; J={}; R=os.path.join(DATA,'record7/')
for c in json.load(open(R+'check_crossing.json')):
    if c['xi']>.1:
        for r in c['rows']: J.setdefault(r['N'],{})[c['xi']]=r['T']
for c in json.load(open(R+'control2.json')):
    if c['xi']>3.5:
        for r in c['rows']: J.setdefault(r['N'],{})[c['xi']]=r['T']
for n in sorted(J):
    if n<=NM: print(n,';'.join(f'{x:g}:{t:.7f}' for x,t in sorted(J[n].items())))
