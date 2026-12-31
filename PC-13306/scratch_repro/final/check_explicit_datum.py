"""Corollary 8.2(c): two unit circles, bumps b_k delta_k^(3/2) phi((x-x_k)/delta_k), b_k=eps2 2^(-k), x_1=2^(-16), x_(k+1)=x_k^2, i.e. x_k=2^(-2^(k+3)), delta_k=g(x_k), g(x)=2-2 sqrt(1-x^2).
(Sequence changed after review D; the version with x_k=2^(-Lk) is drafts/check_explicit_datum_v0.py.)
Tested with enough digits to resolve x_k +- delta_k^(2/3) and delta_k: x_k<=r0/8, x_(k+1)<=x_k/4, (4.2); (Q1) as slope<=delta_k^(1/4); (Q2) as gap>=delta_k/2; (Q3) as omega_k<=3 x_k^(1/2) and no other bump in |x-x_k|<=delta_k^(3/4); Lambda_k=delta_k^(-alpha^2/10); the first k with b_k Lambda_k>=1. ((Q0) is checked by hand in the proof.)
Printed: delta_k^(2/3)/(x_k/4) (must be <=1); min of g/delta_k on |x-x_k|<=delta_k^(2/3) (>=2/3); slopes/delta_k^(1/4) (bounded); min gap/delta_k there (>=1/2); omega_k/x_k^(1/2) (bounded); log2(b_k Lambda_k).
Control: x_k=2^(-180k) for alpha=1/6 is admissible too, but b_k Lambda_k stays at 1/4; there Corollary 8.2(b) does not apply.   Usage: python3 num/check_explicit_datum.py"""
import sys, mpmath as mp
sys.set_int_max_str_digits(1000000)                    # printing of numbers like 2^(-24000)
mp.mp.dps=60
phi=lambda X: (1-X*X)**7*(1+X/2) if abs(X)<1 else mp.mpf(0)
mx=max(abs(phi(mp.mpf(i)/500)) for i in range(-500,501)); ph=lambda X: phi(X)/mx; dph0=mp.diff(phi,0)/mx
g=lambda x: 2*x*x/(1+mp.sqrt(1-x*x)); fp=lambda x: x/mp.sqrt(1-x*x); fpp=lambda x: (1-x*x)**mp.mpf(-1.5)
eps2=mp.mpf(1)/4; r0=mp.mpf(1)/34
def check(k,e,eprev,enext):                                   # x_k=2^(-e)
    mp.mp.dps=int(3*e*0.302)+40                         # delta_k ~ x_k^2, so relative size delta_k/x_k ~ 2^(-e); resolves (x_k + delta_k X)^2 with 40 digits to spare
    x=mp.mpf(2)**(-e); d=g(x); b=eps2*mp.mpf(2)**(-k); h=d**(mp.mpf(2)/3); pts=[mp.mpf(i)/40 for i in range(-40,41)]
    adm=(x<=r0/8) and (eprev is None or x<=mp.mpf(2)**(-eprev)/4)
    r1=h/(x/4); gm=min(g(x+h*t) for t in pts)/d
    gap=min([ (g(x+h*t)+sg*b*d**mp.mpf(1.5)*ph(h*t/d))/d for t in pts for sg in (1,-1)]+[ (g(x+d*t)+sg*b*d**mp.mpf(1.5)*ph(t))/d for t in pts for sg in (1,-1)])      # both signs of the bump
    sl=(fp(x)+b*mp.sqrt(d)*abs(dph0))/d**mp.mpf('.25'); om=2*mp.sqrt(2*x)*fpp(2*x)      # upper bound for ||f1''||+||f2''|| on (0,2x_k)
    q=d**mp.mpf('.75'); free=(eprev is None or x+q<mp.mpf(2)**(-eprev)-g(mp.mpf(2)**(-eprev))) and x-q>mp.mpf(2)**(-enext)+g(mp.mpf(2)**(-enext))      # (Q3): window meets no other bump
    ok=adm and r1<=1 and gm>=mp.mpf(2)/3 and gap>=.5 and x*x<=d<=2*x*x and d<=x*x*(1+x*x) and sl<=1 and om<=3*mp.sqrt(x) and free
    return ok,r1,gm,sl,gap,om/mp.sqrt(x),d,om,b
def first(al,E,kmax):
    for k in range(1,kmax):
        e=E(k); L=lambda n: -2-n+al*al/5*E(n)-al*al/10          # lower bound for log2(b_n Lambda_n), from delta_n<=2x_n^2
        if L(k)>=0: return k,e,L(k+1)>L(k)
    return None
if __name__=='__main__':
    E=lambda k: 2**(k+3); G=lambda k: 180*k
    for name,F,ks in (('x_k=2^(-2^(k+3))',E,range(1,11)),('control x_k=2^(-180k)',G,(1,2,5,10,40))):
        print(name)
        for k in ks:
            ok,r1,gm,sl,gap,o,d,om,b=check(k,F(k),F(k-1) if k>1 else None,F(k+1)); s=''
            for q in (6,10,20):
                al=mp.mpf(1)/q; La=d**(-al**2/10); s+=f'  1/{q}: {mp.nstr(mp.log(b*La,2),5)}'+('' if om**mp.mpf(-.25)>=La else ' (Lambda from omega)')
            print(f'  k={k:3d} log2 x_k={-F(k)}  admissible, (Q1)-(Q3): {bool(ok)}  adm1={mp.nstr(r1,3)}  min g/delta={mp.nstr(gm,5)}  slope/delta^(1/4)={mp.nstr(sl,3)}  min gap/delta={mp.nstr(gap,5)}  omega/x^(1/2)={mp.nstr(o,4)}  log2(b Lambda), alpha ={s}',flush=True)
    for q in (6,10,20,100):
        a=first(mp.mpf(1)/q,E,60); print(f'alpha=1/{q}: b_k Lambda_k>=1 for k>={a[0]} (x_k=2^(-{a[1]})), lower bound increasing from there: {a[2]};  control sequence: {"never for k<5000" if first(mp.mpf(1)/q,G,5000) is None else first(mp.mpf(1)/q,G,5000)[:2]}')
