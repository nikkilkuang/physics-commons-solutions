"""resolve the '8 of 9' of t17: which t, and is there exactly one zero in (-inf,-1/2) when s=-1/2 is included in the grid?"""
from core import *
ctx.prec=300
HP=[-0.5]+[-0.5-0.0005*1.2**k for k in range(64)]
for t in [-0.499,-0.45,-0.3,-0.1,0.0,0.2,0.5,0.8,0.97]:
    T=acb(t); v=[float(M2(acb(s),T).real.mid()) for s in HP]
    ch=[(HP[i+1],HP[i]) for i in range(len(HP)-1) if (v[i]>0)!=(v[i+1]>0)]
    mono=all(v[i+1]<v[i] for i in range(len(v)-1))
    print(f"t={t}: M_II(-1/2,t)={v[0]:.4f} (delta f(t)={float((DEL*f_(T)).real.mid()):.4f}), sign changes: {[(round(a,4),round(b,4)) for a,b in ch]}, strictly monotone: {mono}, grid down to s={HP[-1]:.1f}")
