"""AdS5 black Saturns with common T and Omega: first-law integration on the net of stored paths and comparison with S*.
Seed: along a ray kappa=w*Omega, S=s(1+c_s/Omega^2)/Omega^3 and J=j(1+c_j/Omega^2)/Omega^3 (s,j: exact flat Saturn, hep-th/0701035), so that
Phi=int_Omega^infinity (S w/2pi+J) dOmega = (T S+Omega J)/2-(s c_s w/2pi+j c_j)/(4 Omega^4)+O(Omega^-6)."""
import sys; from phi_net import *; from saturn_flat import flat
def seed_flat(r):
    w=r['kap']/r['O1']; O=r['O1']; z=flat(w,12)[0]; cs=(r['S']*O**3/z['S']-1)*O*O; cj=(r['J1']*O**3/z['J']-1)*O*O
    return (r['kap']/(2*pi)*r['S']+O*r['J1'])/2-(z['S']*cs*w/(2*pi)+z['J']*cj)/(4*O**4),cs,cj
if __name__=='__main__':
    tags=sys.argv[1:] or ['S11','S8','S3','S1','S2','S4','S9','S10']; Q=paths(tags,kmax=2e-3,xmax=5.)
    for t,i in ((tags[0],-1),(tags[0],0),(tags[1],len(Q[tags[1]])//2)): r=Q[t][i]; print('seed at',t,round(r['kap'],3),round(r['O1'],3),'Phi=%.6e c_s=%.3f c_j=%.3f'%seed_flat(r))
    root=tags[0]; f=integrate(Q[root],0.); D,loops=net(Q,root,seed_flat(Q[root][-1])[0]-f[-1])
    for t in tags[1:]:
        r=Q[t][len(Q[t])//2]; print('consistency at',t,'net %.6e  seed %.6e'%(D[t][len(Q[t])//2],seed_flat(r)[0])) if r['O1']>2 else None
    for t in tags:
        if t not in D: print(t,'not attached'); continue
        print(t); R=rows(Q[t],D[t]); show(R)
        print('      hole share S_c/S:',np.round([r['Sc']/r['S'] for r in Q[t]],3))
    for l in loops: print('loop',l[0],l[1],l[2:5],'defect %.1e rel %.1e'%l[5:])
