# F(x,y)=(x+c(x),y), c = Cantor function: homeomorphism (0,1)^2 -> (0,2)x(0,1), DF = I a.e.
# => conformal a.e. for the flat metric, but int Jac F = 1 and area(F(Omega)) = 2 (F is not in W^{1,2}_loc).
from fractions import Fraction as Q
def c(x, n=40):
    # Cantor function, exact on ternary rationals up to depth n
    s, f = Q(0), Q(1,2)
    for _ in range(n):
        x *= 3
        d = int(x); d = min(d,2); x -= d
        if d == 1: return s+f
        s += f*(d//2); f /= 2
        if x == 0 and d != 2: return s
    return s
# length of the removed (open) middle thirds up to depth m and of their images under x -> x+c(x)
m = 12; iv=[(Q(0),Q(1))]; rem=0; img=0
for k in range(m):
    new=[]
    for a,b in iv:
        l=(b-a)/3
        rem+=l
        u,v=a+l,a+2*l
        mid=(u+v)/2
        img+=v-u   # c is constant on the gap, so the image has the same length
        new+=[(a,a+l),(b-l,b)]
    iv=new
tot=sum(b-a for a,b in iv)
# image of what remains: total image length 2 minus img
print('length of gaps', float(rem), 'image of gaps', float(img), 'remaining set', float(tot), 'its image has length', float(2-img))
print('c(0), c(1/3), c(1/2), c(2/3), c(1-):', [float(c(t)) for t in (Q(0),Q(1,3),Q(1,2),Q(2,3),1-Q(1,3**30))])
