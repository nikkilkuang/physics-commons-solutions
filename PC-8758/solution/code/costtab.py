#!/usr/bin/env python3
"""cost table: seconds of the whole 16-thread machine per replica and relaxation unit L^z, from the exclusive benchmarks (data/log/bench_{c,d4,d6}.err)"""
import numpy as np
z={4:1.747,5:1.785,6:1.82}
# ms per replica sweep with all 16 threads busy; e = extrapolated from the ns/site of the nearest measured size
T={(4,1):{64:(.045,''),96:(.256,''),128:(.82,''),192:(4.9,'e'),256:(20.3,'')},(4,0):{64:(.032,''),96:(.14,''),128:(.446,''),192:(2.8,'e'),256:(12.1,'')},
   (5,1):{32:(.12,'e'),48:(1.593,''),64:(9.48,''),96:(98,'')},(5,0):{32:(.08,'e'),48:(.754,''),64:(3.36,''),96:(38,'e')},
   (6,1):{24:(1.81,''),32:(10.45,''),48:(187,'')},(6,0):{24:(.70,''),32:(3.87,''),48:(65.8,'')}}
mult={4:48,5:120,6:240} # half multiplicity of the orbit (2,1,1,0..)
print('| d | model | L | ms/sweep | L^z sweeps | s per unit | GB per replica (heights) | units for 0.3 % on P(2,1,1) | hours for that | units per hour |'); print('|---|---|---|---|---|---|---|---|---|---|')
for (d,m),t in sorted(T.items()):
    for L,(ms,f) in t.items():
        u=L**z[d]; s=ms*1e-3*u; N=(2.5/.003)**2/(mult[d]*6**(z[d]/2)); print(f'| {d} | m={m} | {L} | {ms:g}{f} | {u:.0f} | {s:.3g} | {L**d*(1 if m==0 else 2)/8/1e9:.3g} | {N:.0f} | {N*s/3600:.2f} | {3600/s:.0f} |')
