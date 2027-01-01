"""Referee: step 1 of the product formula for M_I.  (i) |s^2 (G+1/s)| bounded for |Im(s+t)|>=1 or Re s<=0, complex t, G=N_B/N_A; (ii) large zeros at complex t: s_k-(k-t) -> 0 (much faster than the O(1/k) used in the proof)."""
import mpmath as mp
mp.mp.dps=40; q=mp.mpf(1)/4
NA=lambda s,t: mp.hyp2f1(-s,-t,1-s-t,q)*mp.rgamma(1-s-t)
NB=lambda s,t: 3*q*mp.hyp2f1(1-s,1-t,2-s-t,q)*mp.rgamma(2-s-t)
NI=lambda s,t: ((s+.5)*(t+.5)+1)*NA(s,t)+NB(s,t)
for t in (mp.mpc(-2.1,3),mp.mpc(1.3,-2.4),mp.mpc(-3.7,.4),mp.mpc(-.5,2.2)):
    row=[]
    for R in (40,160,640):
        m=0
        for j in range(1,24):
            s=R*mp.expj(mp.pi*j/12+.01); w=s+t
            if abs(w.imag)>=1 or s.real<=0: m=max(m,abs(s*s*(NB(s,t)/NA(s,t)+1/s)))
        for sg in (1,-1):                       # directly at the edge of the strip |Im w|=1
            s=R-t.real+1j*(sg-t.imag); m=max(m,abs(s*s*(NB(s,t)/NA(s,t)+1/s)))
        row.append(mp.nstr(m,4))
    z=[]
    for k in (8,14,20,26):
        s=k-t+mp.mpf('0.0123'); h=mp.mpf(10)**(-12)
        for _ in range(30):
            d=NI(s,t)*2*h/(NI(s+h,t)-NI(s-h,t)); s-=d
            if abs(d)<1e-25: break
        z.append(mp.nstr(abs(s-k+t),3))
    print("t=%s: max |s^2(G+1/s)| at |s|=40,160,640: %s ; |f_k-(k-t)| at k=8,14,20,26: %s (exponentially small)"%(mp.nstr(t,4),row,z))
