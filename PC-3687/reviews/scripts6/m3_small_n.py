"""residual check of the authors' small-n branch points (n=5,9,17): N_III = dN_III/ds = 0 there, order of the double zero, by the definition of M_III."""
import mpmath as mp
mp.mp.dps=40
h=mp.mpf(1)/2; rg=mp.rgamma; g=mp.gamma
def N(s,t):  # M/(Gamma(1-s)Gamma(1-t)) straight from the definition
    return (s-3*h)**2*(t-3*h)**2*rg(1-s-t)+(s+h)**2*(t+h)**2*(g(1-t/2)*rg(1-t)*rg(1-s-t/2)+g(1-s/2)*rg(1-s)*rg(1-s/2-t))
for n,t0,x0 in ((5,mp.mpc('1.32706204','0.287958977'),mp.mpc('-0.00097851','-0.30675')),(9,mp.mpc('1.38953133','0.251987842'),mp.mpc('-0.008524','-0.25502')),(17,mp.mpc('1.43543007','0.20792056'),mp.mpc('-0.011874','-0.20492'))):
    s,t=n+x0,t0; e=mp.mpf(10)**-12
    for _ in range(12):
        F=N(s,t); Fs=(N(s+e,t)-N(s-e,t))/(2*e); Fss=(N(s+e,t)-2*F+N(s-e,t))/e**2; Ft=(N(s,t+e)-N(s,t-e))/(2*e); Fst=(N(s+e,t+e)-N(s-e,t+e)-N(s+e,t-e)+N(s-e,t-e))/(4*e*e)
        D=Fs*Fst-Ft*Fss; ds=(F*Fst-Ft*Fs)/D; dt=(Fs*Fs-F*Fss)/D; s-=ds; t-=dt
    print("n=%d: t*=%s (shift from the table value %s), s*-n=%s, |N/N_ss|=%s, |N_s/N_ss|=%s, N_t != 0: |N_t/N_ss|=%s"%(n,mp.nstr(t,10),mp.nstr(abs(t-t0),2),mp.nstr(s-n,6),mp.nstr(abs(F/Fss),2),mp.nstr(abs(Fs/Fss),2),mp.nstr(abs(Ft/Fss),4)))
