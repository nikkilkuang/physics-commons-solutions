Random starts at a fixed exponent (search.py; numerical, not used in a proof). The number of starts depends on the speed of the machine, because the time is limited (TLIM in seconds). Commands, run in ../ :
NT=2 TLIM=600  python3 search.py 1 4.02 100000 31 14 22   > searches/s1_4.02_seed31.log
NT=2 TLIM=3000 python3 search.py 1 4.02 100000 41 14 22   > searches/s1_4.02_seed41.log
NT=2 TLIM=3000 python3 search.py 2 4.02 100000 42 16 14   > searches/s2_4.02_seed42.log
NT=2 TLIM=1700 python3 search.py 3 4.02 100000 53 16 14   > searches/s3_4.02_seed53.log
NT=2 TLIM=1500 python3 search.py 4 4.02 100000 54 16 14   > searches/s4_4.02_seed54.log
Tests of the search (solutions known from the branches must be found):
NT=2 TLIM=600  python3 search.py 1 5.45 100000 1 14 22    > searches/s1_5.45_seed1.log      (n = 1: Gamma_min 0.882; n = 2: 0.419)
NT=2 TLIM=300  python3 search.py 3 3.9 100000 1 16 14     > searches/s3_3.9_seed1.log       (m = 3, 6, 9)
NT=2 TLIM=300  python3 search.py 3 6.1 100000 1 16 14     > searches/s3_6.1_seed1.log       (n = 3: Gamma_min 0.407)
"round" = constant solution, "div" = no convergence, "new" = other solution (first occurrence printed), "bad" = converged on the coarse grid only (printed), "radial" = depends on |w| only (printed; in the logs made before 31 Dec 23:07 UTC only counted).
refine.log: output of ../run_refine.sh for the 11 states "bad" and "radial" of the runs at beta = 4.02 (stored by search.py as st/bad*.npz, st/rad*.npz of the working directory; not delivered): each is lost or goes over to the constant solution (ratio 1.0000) when the grid is refined.
Warnings of numpy ("invalid value encountered in log") come from Newton steps with V < 0, which are rejected.
