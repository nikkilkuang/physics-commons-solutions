import sys; sys.path.append('~/.local/lib/python3.12/site-packages')
import pymupdf, numpy as np
from scipy.optimize import brentq
pi=np.pi
p=pymupdf.open('sources/arXiv_1412.5680/src/micro_M_10.pdf')[0]; dr=p.get_drawings()
def pts(i): return np.array([(q.x,q.y) for it in dr[i]['items'] for q in it[1:] if hasattr(q,'x')])
fx=lambda x:5+(x-160.09)/(1965.44-160.09)*5; fy=lambda y:(1312.57-y)/(1312.57-36.0)*40
def ring(R,mu): 
    x=R*R; return 3*pi*mu*R*(1+x)**1.5, pi*mu*x*np.sqrt((1+3*x)*(2+3*x)), 4*8*pi**2*mu**2*R*np.sqrt(2+3*x)   # M,J,A
def lead(M,J):
    f=lambda R: R*np.sqrt((1+3*R*R)*(2+3*R*R))/(3*(1+R*R)**1.5)-J/M
    R=brentq(f,1e-3,1e4); mu=M/(3*pi*R*(1+R*R)**1.5); return R,mu,ring(R,mu)[2]
# independent calibration: the yellow curve is the thin-ring curve at M=10
Y=pts(3); Jy,Ay=fx(Y[:,0]),fy(Y[:,1]); s=(Jy>7)&(Jy<9.9)&(Ay>.5)&(Ay<35)
e=[lead(10,j)[2]-a for j,a in zip(Jy[s],Ay[s])]; print('calibration on their perturbative curve: n=%d max|dA|=%.3f'%(s.sum(),np.max(np.abs(e))))
def Sgg(d):
    k=8*d/pi; a=(-(3+k)+np.sqrt((3+k)**2+4*k))/2; return pi**2*a**1.5/(2*(1-a)),a
# markers
marks=[((w[0]+w[2])/2,(w[1]+w[3])/2,w[2]-w[0]) for w in p.get_text('words') if w[4]=='●']
red,blue=pts(4),pts(5)
print('  J       A_num   | leading: R     r0     eps    A_lead  A_num/A_lead | S_GG   ratio  kappa_lead')
out=[]
for x,y,wd in marks:
    P=red if wd>32 else blue; i=np.argmin((P[:,0]-x)**2+(P[:,1]-y)**2); J,A=fx(P[i,0]),fy(P[i,1])
    R,mu,Al=lead(10,J); S,a=Sgg(10-J); r0=2*mu; kap=np.sqrt((1+R*R)/(2+3*R*R))/(2*r0)
    out.append((J,A,R,r0,r0*np.sqrt(1+R*R)/R,Al,A/Al,S,A/4/S,kap,'thin' if wd>32 else 'fat'))
for o in sorted(out,key=lambda o:(o[-1],o[0])): print('%.4f %7.3f | %.3f %.4f %.3f %7.3f %.3f | %.3f %.4f %.3f %s'%o)
# whole curve: maximum of A/4/S_GG over red and blue curves
for nm,P in (('red',red),('blue',blue)):
    J,A=fx(P[:,0]),fy(P[:,1]); r=A/4/Sgg(10-J)[0]; k=np.argmax(r); print(nm,'curve: max ratio %.4f at J=%.4f A=%.3f; Jmin=%.4f'%(r[k],J[k],A[k],J.min()))
print('yellow curve vs leading order:')
o=np.argsort(Jy)
for j,a in list(zip(Jy[o],Ay[o]))[::12]:
    if 5<j<10 and -1<a<60: print('  J=%.4f A_yellow=%.3f A_lead=%.3f'%(j,a,lead(10,j)[2]))
