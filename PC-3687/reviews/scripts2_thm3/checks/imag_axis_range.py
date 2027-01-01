"""Referee, exploratory: arg(-s_m) -> -Re c(iy)/y on the imaginary axis, c(t)=log(-beta(t)/(4 Gamma(1-t))); infinitely many zeros s_m exist at t=iy iff |Re c(iy)|/y < pi."""
import mpmath as mp
beta=lambda s:(mp.digamma(1-s/2)-mp.digamma((1-s)/2))/2
r=lambda y: mp.re(mp.log(-beta(1j*y)/(4*mp.gamma(1-1j*y))))/y
print("Re c(iy)/y:",[(y,mp.nstr(r(mp.mpf(y)),5)) for y in (.3,.4,.5,.6,.8,1,2,5,20,100)])
print("y_0 with |Re c(iy_0)|/y_0=pi:",mp.nstr(mp.findroot(lambda y: r(y)+mp.pi,(0.4,0.8),solver='anderson'),8))
