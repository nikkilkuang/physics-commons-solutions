"""Ball checks of the coarse constants used in the cusp and tail proofs."""
from certify import arb, PI, X2, X3, X4, X5, XI2DER, CFP

r=arb(10)**12
L=2**10*r**4
log_error=(512*30*arb(10)**25).log()+25*L.log()-2*PI*r/2**20
slope=100/r-2*PI/2**20
assert log_error<0 and slope<0
assert X5>arb('0.07') and X4>arb('.1') and abs(CFP)<2 and abs(XI2DER)<2
assert 6*X2/(2*X4*X5)<183 and 4/(2*X5)<183
assert arb(5)/2*2**(-15)*r/8>184
assert ((1+arb('.01'))/(1-arb('.01')))**6-1<arb('.30')
# For 0<=q<=.01, convexity places f(q)-f(0) below q/.01 times this endpoint.
assert ((arb(5)/4)**4)*(16*(2*r)**4)**2<arb(10)**102
assert (-PI).exp()*(arb(6)/5)**(arb(7)/2)<arb('.5')
assert (-2*PI).exp()*(arb(5)/4)**(arb(15)/2)<arb('.5')
print('log of derivative error bound at R=10^12:',log_error)
print('residues:',1/(2*X5),X2/(2*X5*X4))
print('4-dimensional plane lower bound:',(-X2*(arb(1)/4+CFP)-XI2DER-arb(2)/3)/(X4*X3))
