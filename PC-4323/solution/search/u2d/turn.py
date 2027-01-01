"""turning point of a branch: turn.py n Nr Na lam kap pk file ds name : pseudo-arclength steps from the state in the file through the turning point; parabola through the three points around the minimum of beta; these three states are stored in st/turn_NAME_NrxNa.npz"""
import sys; from br import *
n,Nr,Na=[int(v) for v in sys.argv[1:4]]; lam=float(sys.argv[4]); kap=float(sys.argv[5]) or None; pk=ppk(sys.argv[6]) if sys.argv[6]!='-' else None; d,A=load(sys.argv[7]); ds=float(sys.argv[8]); name=sys.argv[9]; B=U2(n,Nr,Na,lam,n==1,pk,kap)
if n==1: B.setgauge()
U=transfer(A,B,d['U']); b=float(d['b']); wb=.05; w=1/np.sqrt(3*B.N); m=np.append(np.full(B.unk,w*w),wb**2); U,b,nd,k,_,_=newton(B,U,b); J=B.jac(U,b); y=np.linalg.solve(J,-B.db(U,b)); t=np.append(y,1.); t/=np.sqrt(m@t**2); t*=-np.sign(t[-1]); H=[(0.,b,B.info(U),0.,U)]; s=0.
for i in range(40):
    Un,bn,nd,k,lu,sc=newton(B,U+ds*t[:-1],b+ds*t[-1],m*t,(m*t)@np.append(U+ds*t[:-1],b+ds*t[-1]),it=9,tol=1e-9)
    if not nd<1e-6: ds/=2; continue
    e=np.zeros(B.unk+1); e[-1]=1/sc[-1]; tn=sl.lu_solve(lu,e,check_finite=False); tn/=np.sqrt(m@tn**2); s+=ds; U,b,t=Un,bn,tn; I=B.info(U); H.append((s,b,I,U[-1] if n==1 else 0.,U))
    if len(H)>2 and H[-1][1]>H[-2][1]:
        q=H[-3:]; np.savez('st/turn_%s_%dx%d.npz'%(name,Nr,Na),U=np.array([h[4] for h in q]),b=np.array([h[1] for h in q]),n=n,Nr=Nr,Na=Na,lam=lam,mul=B.mul,pk=np.array(pk if pk is not None else []),kap=kap or 0.); break
if len(H)>=3:
    q=H[-3:]; S=np.array([h[0] for h in q]); c=np.polyfit(S-S[1],[h[1] for h in q],2); x=-c[1]/(2*c[0]); g=np.polyfit(S-S[1],[h[2]['Gmin'] for h in q],2); v=np.polyfit(S-S[1],[h[2]['V'] for h in q],2); print('%s, grid %dx%d: turning point beta = %.6f, Gamma_min %.4f, V %.6f, max Gamma %.4f ; last three beta %s ; |Phi| %.0e, mu %.0e'%(name,Nr,Na,np.polyval(c,x),np.polyval(g,x),np.polyval(v,x),q[1][2]['Gmax'],' '.join('%.6f'%h[1] for h in q),q[1][2]['hol'],q[1][3]),flush=True)
else: print('no turning point',[h[1] for h in H])
