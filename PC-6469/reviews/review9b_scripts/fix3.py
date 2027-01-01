p='reviews/review9b_analysis.md'; t=open(p).read()
i=t.index('Do not extend the sentence "M_r > |J_r|"'); j=t.index('**S3.')
t=t[:i]+'(For |Omega_c1|>1 I did not prove that q_r lies in C; M_r-|J_r| < 0 appeared in my double-precision sample at 35 points next to extremality, and the 6 of them that I recomputed with 40 digits (5 different ones) gave M_r-|J_r| > 0, so these were rounding errors. The present argument for this case does not need it.)\n\n'+t[j:]
t=t.replace('224238 sampled equilibria (co- and counter-rotating) all have |Omega_ring|>1.','224238 sampled equilibria (co- and counter-rotating, double precision) all have |Omega_ring|>1.')
t=t.replace('no sampled case at eps = 1e-3 with S_c+S_r >= S*_K.','no sampled case at eps = 1e-3 with S_c+S_r >= S*_K beyond rounding (1e-9 relative).')
t=t.replace('is 1.891 (a=0, r -> 0)','is 1.892 (found at a=0, r -> 0), in agreement with ">= 1.89"')
open(p,'w').write(t)
