"""NOT rigorous: proposes mesh and centres for certify_curve.py.   usage: python3 propose_centers.py out.json"""
import json, sys
import numpy as np
from fourier import branch, newton, resize, full

def width(om): return min(0.0032, 0.0032*((om-0.75)/0.45)**1.5)         # heuristic
P = np.pi/2; mesh = [P-0.002]
while mesh[-1] > 0.885:
    h = width(mesh[-1]); mesh.append(mesh[-1]-h if mesh[-1]-h > 0.885+0.3*h else 0.885)
nodes, used = [], []
for om, x in zip(mesh, branch(mesh)):
    tau, s, z = full(x); m = len(x)//2; k = np.arange(1, m+1); n = int(max(k[k*abs(z[m+1:]) > 1e-10]))+1; n = max(4, n+n % 2)
    tau, s, z = full(newton(resize(x, n), om)); used.append(n)
    nodes.append(dict(omega=om.hex(), tau=float(tau.real).hex(), s=float(s.real).hex(), z=[(float(v.real).hex(), float(v.imag).hex()) for v in z[n+1:]]))
nodes.reverse(); used.reverse(); mesh.reverse()
nodes.append(dict(omega='pi/2', tau=(1.0).hex(), s=(0.0).hex(), z=[((1.0).hex(), (0.0).hex()), ((0.4).hex(), (-0.2).hex())])); used.append(2)
N = [max(max(used[i], used[i+1])+2, int(22+140*max(0, P-om)**1.3+60*max(0, 1.0-om))) for i, om in enumerate(mesh)]
json.dump(dict(comment='proposed centres: nodes in increasing omega, hexadecimal doubles', N=N, nodes=nodes), open(sys.argv[1], 'w'))
print('cells', len(N), 'modes', min(used), 'to', max(used), 'N', min(N), 'to', max(N))
