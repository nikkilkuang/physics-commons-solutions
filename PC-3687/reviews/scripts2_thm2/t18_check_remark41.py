import sys; sys.path.insert(0,'reviews/scripts2_thm2')
from t15_bp_hp import bp, N, Ns
for (s0,t0) in [(-0.3643,3.7853),(0.0127,9.7402),(0.0561,39.7562),(-0.3852,1.5595)]:
    s,t=bp(s0,t0)
    print("t*=%.10f s*=%.10f  |N|=%.1e |N_s|=%.1e"%(complex(t).real,complex(s).real,abs(complex(N(s,t))),abs(complex(Ns(s,t)))))
