"""branch point of N_II very close to the edge |Im t|=1/4 of D_II (Section 8 lists 'all branch points in D_II, Re t<=40')."""
import os; os.environ["OMP_NUM_THREADS"]="1"
from mylib import *
import t6_misc as T6
setprec(300)
for s0,t0 in ((acb(-0.42,0.3),acb(8.0325,0.2502)),(acb(-0.3,0.4),acb(8.0325,0.2502)),(acb(-0.42,-0.3),acb(8.0325,0.2502)),(acb(-0.5,0.1),acb(8.0325,0.2502)),(acb(-0.5,-0.1),acb(8.0325,0.2502)),(acb(-0.3,0.2),acb(8.0325,0.2502)),(acb(-0.1,-0.35),acb(8.0325,0.2502))):
    r=T6.solve_bp(NII_t,s0,t0,acb(2)**(-90),it=40)
    if r and abs(complex(r[1])-(8.0325+0.2502j))<1e-2:
        print("t* = %s + %s i,  s* = %.6f%+.6fi, N_t/N_ss=%s"%(r[1].real.str(15,radius=False),r[1].imag.str(15,radius=False),complex(r[0]).real,complex(r[0]).imag,r[2])); break
