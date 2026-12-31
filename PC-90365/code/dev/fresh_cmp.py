import os,sys;os.environ['L1AD_SUITE']='/workspace/scratch/fresh'
import cmp2
for spec in sys.argv[1:]:
    L=cmp2.load(spec)
    for a in (.5,1):
        r=cmp2.logo(*L,a,'class',(0.5e-5,1e-5,2e-5));r4=cmp2.logo(*L,a,'class',(1e-4,));f=cmp2.full(*L,a,'class',(0.5e-5,1e-5,2e-5))
        print(f"rotated split {spec} a={a}: J_LOGO {r['J']:.3f} +- {r['J_sigma']:.3f}, at 1e-4 {r4['J']:.3f} +- {r4['J_sigma']:.3f}, J_all {f['J']:.3f}",{k:round(v,2) for k,v in f['tpr_1e-5_percent'].items()},flush=True)
