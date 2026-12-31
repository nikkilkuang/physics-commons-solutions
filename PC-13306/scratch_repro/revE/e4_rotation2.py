# continuation of e3: predicted P in the fixed and in the tangent frame for a constant relative drift error eps, both signs; find eps that reproduces the data
import numpy as np, re, sys
src=open('scratch_revE/e3_rotation.py').read().split("taus=(0.,2.,4.,6.,8.)")[0]; exec(src)
taus=(2.,4.,6.,8.)
def lin(eps,shift):   # eps: constant drift error of curve 2;  shift(tau): X-shift of W_2 in the frame of the pairing: W2_frame(X)=W2(X+shift)
    out=[]
    E=np.zeros((2,2)); E[1,1]=eps
    for t in taus:
        W=np.array([expm(-1j*x*(M+E)*t)@w for x,M,w in zip(xq,A,W0)]); W[:,1]*=np.exp(1j*xq*shift(t))
        out.append(np.sum(xw*np.sum(W*psi_minus(t),1)).real/np.pi/1.3078710146835257)
    return np.array(out)
fixed={1e-5:[1.00553,1.03027,1.01947,.53029],1e-6:[1.00100,1.00708,1.01940,1.01481]}
tang={1e-5:[.98775,.94721,.85763,.69016],1e-6:[.99739,.98971,.97455,.94639]}
ang={1e-5:{2.:.1148,4.:.2278,6.:.3377,8.:.4432},1e-6:{2.:.0534,4.:.1066,6.:.1595,8.:.2119}}
for d in (1e-6,1e-5):
    mu=d**(1/3); be=ang[d][2.]/2      # d beta / d tau
    print(f'd={d:g} mu={mu:.4f} dbeta/dtau={be:.4f}')
    print('  measured fixed  ',np.array(fixed[d]),'\n  measured tangent',np.array(tang[d]))
    for s in (.445,1.0,1.75,2.5):
        eps=s*mu+be
        print(f'  shear {s:5.3f}: tangent',np.round(lin(eps,lambda t:0.),5),' fixed',np.round(lin(eps,lambda t:ang[d][t]),5),' fixed(-)',np.round(lin(eps,lambda t:-ang[d][t]),5))
