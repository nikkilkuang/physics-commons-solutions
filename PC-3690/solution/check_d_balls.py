"""Independent directional third derivatives from the floating Ewald gradient."""
import json

import numpy as np
from flint import arb

from certify import lattices
from lines import DATA
from optimize import FRAME,normal_eval


def check():
    saved=json.loads((DATA/'d_balls.json').read_text())
    rng=np.random.default_rng(3690);out=[]
    for case in saved['results']:
        physical=np.array(lattices()[case['lattice']],float)
        physical/=abs(np.linalg.det(physical))**.2
        for o,name in enumerate(['E3','Wilson']):
            coeff=np.array([float(arb(v).mid()) for v in case['cubics'][o]])
            for trial in range(4):
                t=rng.normal(size=14);t/=np.linalg.norm(t)
                s=np.einsum('k,kij->ij',t,FRAME);d=np.diag(np.diag(s));z=s-d
                prediction=coeff@[np.trace(d@d@d),np.trace(d@z@z),np.trace(z@z@z)]
                def gradient(u):
                    return t@normal_eval(u*t,physical,name,6.2,16)[1]
                mid=gradient(0);second=[]
                for h in [.0015,.00075]:
                    second.append((gradient(h)+gradient(-h)-2*mid)/h**2)
                actual=(4*second[1]-second[0])/3
                assert abs(actual-prediction)<.002
                out.append(dict(lattice=case['lattice'],objective=name,trial=trial,
                                predicted=prediction,numerical=actual))
    return out


if __name__=='__main__':
    rows=check();(DATA/'d_balls_check.json').write_text(json.dumps(rows,indent=2)+'\n')
    print(len(rows),max(abs(r['predicted']-r['numerical']) for r in rows))
