"""Area exponents s_A for the seven sphere distances in the table of the posing paper (arXiv:1008.0718v1) against the values printed there as "d_H" (digits are cut there, not rounded),
and the bounds s_2 <= dim_H <= s_1 for the same distances: how far is the printed number from half of the dimension?"""
import numpy as np
from classical import Classical, brentq
ok=0
for d,p in ((2.5,.4774),(3,.3818),(4,.2992),(5,.2596),(6,.2354),(8,.2063),(10,.1888)):
    o=[brentq(lambda s:c.lead(c.J**(-s))-1,0.05,1.0,xtol=1e-12) for c in (Classical(float(d),m,4,16) for m in (2,3,4))]; ok+=abs(np.floor(o[-1]*1e4)/1e4-p)<1e-9
    s=[[brentq(lambda x:c.lead_dir(x,w)-1,0.1,0.99 if w==2 else 2.0,xtol=1e-11) for w in (1,2)] for c in (Classical(float(d),2,4,24),Classical(float(d),3,4,24))]; (a1,a2),(b1,b2)=s
    print(f"d/R={d}: area exponent, memory m=2,3,4: "+', '.join('%.6f'%x for x in o)+f"   printed: {p:.4f};   s_1 = {a1:.6f}, {b1:.6f}, s_2 = {a2:.6f}, {b2:.6f} (m=2,3);  s_1/(2 s_A)-1 = {100*(b1/(2*o[-1])-1):+.2f} %, s_2/(2 s_A)-1 = {100*(b2/(2*o[-1])-1):+.2f} %",flush=True)
print(ok,"of 7 entries equal after cutting to four digits")
