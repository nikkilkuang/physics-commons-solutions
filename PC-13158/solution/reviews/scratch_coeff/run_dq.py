# usage: run_dq.py name n1,n2,n3 "01|2" n ne emax ratio
import sys, time, pickle, ctypes, itertools
from disc import *
mp.mp.dps=50
lib=ctypes.CDLL(os.path.join(os.path.dirname(os.path.abspath(__file__)),"dq.so"))
dp=np.ctypeslib.ndpointer(dtype=np.float64,flags="C"); ip=np.ctypeslib.ndpointer(dtype=np.int32,flags="C")
lib.qinit.argtypes=[ctypes.c_long,ctypes.c_long]; lib.qarr.argtypes=[ctypes.c_int,ctypes.c_int,ip,dp,dp]
lib.qacc.argtypes=[ctypes.c_int,ctypes.c_int,dp,dp,dp]; lib.qsum.argtypes=[ctypes.c_int,dp,dp,dp]
for f in (lib.qinit,lib.qarr,lib.qacc,lib.qsum): f.restype=None
def s3(v):
    v=mp.mpf(v); a=float(v); v-=a; b=float(v); v-=b; return [a,b,float(v)]
def s2(v): a=float(v); return [a,float(v-a)]
name=sys.argv[1]; charges=tuple(int(v) for v in sys.argv[2].split(',')); p=lambda s: tuple(int(c) for c in s)
assign=(p(sys.argv[3].split('|')[0]),p(sys.argv[3].split('|')[1])); n=int(sys.argv[4]); ne=int(sys.argv[5]); emax=mp.mpf(sys.argv[6]); ratio=mp.mpf(sys.argv[7])
xs=sys.argv[8] if len(sys.argv)>8 else '0.14'
x=mp.mpf(xs); t0=time.time(); lib.qinit(n,n)
sw=lambda sites: tuple(sorted({0:1,1:0,2:2}[k] for k in sites)); ex=(sw(assign[0]),sw(assign[1]))
sym=charges[0]==charges[1] and (ex==assign or ex==assign[::-1])   # one region counts twice only if the assignment is mapped to itself (or its left-right mirror)
j=[k-JO for k in range(n)]; l=[k-LO for k in range(n)]
for perm in (((0,1),) if sym else ((0,1),(1,0))):
    for s1,sg2 in itertools.product((1,-1),repeat=2):
        chl=[charges[perm[0]]*s1,charges[perm[1]]*sg2,charges[2]]
        mp_=lambda sites: tuple(sorted({perm[0]:0,perm[1]:1,2:2}[q_] for q_ in sites))
        for cl,sg in CL:
            C=Chiral(x,chl,cl); same=lambda i,k: 1 if cl[i]==cl[k] else 0
            a12=x*chl[0]*chl[1]*same(0,1); a13=x*chl[0]*chl[2]*same(0,2); a23=x*chl[1]*chl[2]*same(1,2); e1=a12+a13+a23; e2=a23
            dj=np.array([s2(1/(e1+v+2)) if abs(e1+v+2)>mp.mpf(10)**-20 else [0.,0.] for v in j]).ravel(); dl=np.array([s2(1/(e2+v+1)) if abs(e2+v+1)>mp.mpf(10)**-20 else [0.,0.] for v in l]).ravel()
            for slot,sites in enumerate((mp_(assign[0]),mp_(assign[1]))):
                P=[(k,v) for k,v in C.corr(sites).items() if v!=0]
                lib.qarr(slot,len(P),np.array([k for k,v in P],dtype=np.int32).ravel(),np.array([s3(v) for k,v in P]).ravel(),np.array(s3(a12)))
            lib.qacc(0,1,np.array(s3(16*sg*(2 if sym else 1))),dj,dl)
    print(name,'exchange-symmetric' if sym else 'both regions',"perm done",round(time.time()-t0),flush=True)
emin=mp.mpf(3)/(n-12)*max(1,1/ratio); eps=[emin*(emax/emin)**(mp.mpf(i)/(ne-1)) for i in range(ne)]
pj=np.array([s2(mp.exp(-(e*ratio*(v+2))**4)) for e in eps for v in j]).ravel(); pl=np.array([s2(mp.exp(-(e*(v+1))**4)) for e in eps for v in l]).ravel()
# second set with another cut-off ratio
r2=ratio*mp.mpf('1.7'); pj2=np.array([s2(mp.exp(-(e*r2*(v+2))**4)) for e in eps for v in j]).ravel()
res={}
for r,pp in ((ratio,pj),(r2,pj2)):
    o=np.zeros(3*ne); lib.qsum(ne,pp,pl,o); res[float(r)]=[mp.mpf(o[3*i])+mp.mpf(o[3*i+1])+mp.mpf(o[3*i+2]) for i in range(ne)]
pickle.dump(dict(eps=eps,res=res,assign=assign,charges=charges,n=n,x=xs),open("dq_%s.pkl"%name,"wb")); print(name,"time",round(time.time()-t0))
