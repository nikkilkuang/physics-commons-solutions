# usage: check_lemma53_all.py d [part parts].  Step 1 of Lemma 5.3 on all certified triples: signs of psi' (H') at r_2, r_3 and order of the C-derivatives; uses only lambda, C and r_j from data/cert_final
import re,glob,sys,os
import mpmath as mp
mp.mp.dps=30
d=int(sys.argv[1])
pat=re.compile(r'd=(\d) \((\d+), (\d+), (\d+)\): verified boxes (\d+) \(spread ([\d.e+-]+)\) lambda=([\d.]+) C=([\d.]+) r=\(([^)]*)\)')
b=(lambda n,s: mp.besselj(n,s)) if d==2 else (lambda n,s: mp.sqrt(mp.pi/(2*s))*mp.besselj(n+mp.mpf(1)/2,s))
def d1(s): return s*b(0,s)/b(1,s)-(d-1)
def dd1(s): D=d1(s); return (d-1-s**2-(d-2)*D-D*D)/s
w=lambda s,C: d*s**d/(s**d+C)-(d-1)
wp=lambda s,C: d*d*C*s**(d-1)/(s**d+C)**2
A2=lambda s,l,C: mp.log(s)+(2/(s**2+C)+(l-1)/s**2)/l**2
H=lambda s,l,C: 1/s-(3/(s**3+C)+2*(l-1)/s**3)/l**2
Psi=A2 if d==2 else H
nviol=0;n=0;mingap=9;maxres=0
root=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'); i,k=(int(sys.argv[2]),int(sys.argv[3])) if len(sys.argv)>3 else (0,1)   # part i of k
lines=[l for f in sorted(glob.glob(root+f'/data/cert_final/cert16_d{d}_*.txt')) for l in open(f) if pat.match(l)]
if 1:
    for line in lines[i::k]:
        m=pat.match(line)
        l,C=mp.mpf(m.group(7)),mp.mpf(m.group(8)); r=[mp.mpf(x) for x in m.group(9).split(',')]
        # Newton for (lambda,C) with sigma_j(lambda,C)
        def sig(l,C,g): return mp.findroot(lambda s: b(0,s)*s*l-(l*(d-1)+w(s,C))*b(1,s),g)
        def eq(l,C):
            s=[sig(l,C,g) for g in r]; P=[Psi(x,l,C) for x in s]; return P[0]-P[1],P[1]-P[2]
        sol=mp.findroot(eq,(l,C),tol=1e-20,maxsteps=20); l,C=sol[0],sol[1]; s=[sig(l,C,g) for g in r]
        P=[Psi(x,l,C) for x in s]; maxres=max(maxres,abs(P[0]-P[1]),abs(P[1]-P[2]))
        der=lambda x: mp.diff(lambda y: Psi(y,l,C),x)
        sC=[(-d*x**d/(x**d+C)**2)/(l*dd1(x)-wp(x,C)) for x in s]
        PC=[der(x)*c+mp.diff(lambda c2: Psi(x,l,c2),C) for x,c in zip(s,sC)]
        D=[der(x) for x in s]; n+=1
        if d==2: ok=D[1]<0<D[2] and PC[1]<PC[2] and min(sC)>0
        else: ok=D[0]<0<D[1] and D[2]<0 and PC[1]>PC[2] and min(sC)>0
        nviol+=not ok; mingap=min(mingap,abs(PC[1]-PC[2])/(abs(PC[1])+abs(PC[2])))
print(f'd={d}: triples {n}, violations {nviol}, smallest relative gap of the C-derivatives {mp.nstr(mingap,4)}, largest residual {mp.nstr(maxres,3)}')
