import sys; sys.path.insert(0,'reviews/review3_scripts'); sys.dont_write_bytecode=True
from r3_11_helical import solve, charges
for R1,R2 in ((10,10),(40,40),(100,100),(40,20),(20,40),(100,50),(100,10)):
    for z in [q for q in solve(R1**2,R2**2,1,2) if q[1]>0]:
        e,j1,j2,s=charges(R1**2,R2**2,*z,1,2,1.); print('R1=%g R2=%g Omega=(%.6f,%.6f)  J1/J2=%.5f  R1^2/R2^2=%.5f  n-weighted? | (E-J1-J2)/E=%.4e  times 2R1^2=%.4f'%(R1,R2,z[0],z[1],j1/j2,R1**2/R2**2,(e-j1-j2)/e,(e-j1-j2)/e*2*R1**2))
