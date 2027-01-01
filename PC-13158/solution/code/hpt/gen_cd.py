"""generates pmcd{n}.c : chiral correlator (no power factors) of n vertex operators with spin-2 insertions for all 2^n insertion patterns, SIMD double-double.  usage: gen_dd.py n"""
import sys
n=int(sys.argv[1]); code=[]; memo={}; cnt=[0]
def new(e): v=f't{cnt[0]}'; cnt[0]+=1; code.append(f'dd {v}={e};'); return v
def lin(T):
    e=None
    for c,v in T:
        t=v if c is None else (c if v=='ONE' else f'mul({c},{v})')
        if t=='ONE': t='one'
        e=t if e is None else f'add({e},{t})'
    return new(e)
def ct(i,v,k,w): return f'{v}{w}_{i}_{k}' if i<k else f'{w}{v}_{k}_{i}'
def dst(t,k,w):
    z={'X':{'A':'X','X':'W'},'Y':{'A':'Y'}}[w].get(t[k]); return None if z is None else t[:k]+(z,)+t[k+1:]
def one(v,i,t):
    L=[]
    for k in range(n):
        if t[k]=='.': continue
        for w in 'XY':
            t2=dst(t,k,w)
            if t2 is not None: L.append((ct(i,v,k,w),E(t2)))
    return L
def E(t):
    act=[i for i,s in enumerate(t) if s!='.']
    if not act: return 'ONE'
    if t in memo: return memo[t]
    i=act[0]; s=t[i]; r=t[:i]+('.',)+t[i+1:]; T=[]
    if s=='A':
        T.append((f'al_{i}',E(r))); L=one('X',i,r)
        if L: T.append((f'be_{i}',lin(L)))
        L=[]
        for k in range(n):
            if r[k]=='.': continue
            for w in 'XY':
                t2=dst(r,k,w)
                if t2 is None: continue
                L2=one('X',i,t2)
                if L2: L.append((ct(i,'X',k,w),lin(L2)))
        if L: T.append((f'c2_{i}',lin(L)))
        L=one('Y',i,r)
        if L: T.append((f'c11_{i}',lin(L)))
    elif s=='X':
        T.append((f'be_{i}',E(r))); L=one('X',i,r)
        if L: T.append((f'c22_{i}',lin(L)))
    elif s=='W': T.append((f'c22_{i}',E(r)))
    else: T.append((f'c11_{i}',E(r)))
    memo[t]=lin(T); return memo[t]
res=[E(tuple('A' if M>>i&1 else '.' for i in range(n))) for M in range(2**n)]
npair=n*(n-1)//2; pid={}; 
for i in range(n):
    for k in range(i+1,n): pid[(i,k)]=len(pid)
f=open(f'pmcd{n}.c','w'); w=f.write
w('''#include <string.h>
typedef double v8 __attribute__((vector_size(64),aligned(8))); typedef struct {v8 h,l;} dd;   // h=real, l=imaginary part
static inline dd add(dd a,dd b){ return (dd){a.h+b.h,a.l+b.l}; }
static inline dd mul(dd a,dd b){ return (dd){a.h*b.h-a.l*b.l,a.h*b.l+a.l*b.h}; }
static inline dd neg(dd a){ return (dd){-a.h,-a.l}; }
static inline dd sc(dd a,double s){ return (dd){a.h*s,a.l*s}; }
static inline dd set(double h,double l){ v8 z={0}; return (dd){z+h,z+l}; }
static inline dd inv(dd a){ v8 d=1.0/(a.h*a.h+a.l*a.l); return (dd){a.h*d,-a.l*d}; }
static inline v8 LD(const double *p){v8 r; memcpy(&r,p,64); return r;}
''')
w(f'''// om: [{npair}][2][npts] = 1-z_k/z_i for the pairs i<k (radial order, outermost first); par: [2*(1+5*{n})] : p, then per site q,c2,c11,cb,(unused) as (h,l); out [{2**n}][2][npts]
void pmcd{n}(long np,const double *om,const double *par,double *out){{ dd one=set(1,0),p=set(par[0],par[1]);
''')
for i in range(n): w(f' dd q_{i}=set(par[{2+10*i}],par[{3+10*i}]),c2_{i}=set(par[{4+10*i}],par[{5+10*i}]),c11_{i}=set(par[{6+10*i}],par[{7+10*i}]),cb_{i}=set(par[{8+10*i}],par[{9+10*i}]),c22_{i}=sc(c2_{i},2);\n')
w(' for(long t=0;t<np;t+=8){\n'); 
for i in range(n): w(f'  dd j_{i}=p,jp_{i}=neg(p);\n')
for (i,k),m in pid.items():
    w(f'''  dd XX_{i}_{k},XY_{i}_{k},YX_{i}_{k},YY_{i}_{k};{{ dd o; o.h=LD(om+{2*m}*np+t); o.l=LD(om+{2*m+1}*np+t); dd f=inv(o),uf=add(f,neg(one)),f2=mul(f,f),ff=mul(uf,f);
   j_{i}=add(j_{i},mul(q_{k},f)); jp_{i}=add(jp_{i},neg(mul(q_{k},f2))); j_{k}=add(j_{k},neg(mul(q_{i},uf))); jp_{k}=add(jp_{k},neg(mul(q_{i},mul(uf,uf))));
   XX_{i}_{k}=ff; YX_{i}_{k}=sc(mul(ff,f),-2); XY_{i}_{k}=sc(mul(ff,uf),2); dd g=mul(ff,ff); YY_{i}_{k}=neg(add(sc(g,4),sc(g,2))); }}
''')
for i in range(n): w(f'  dd be_{i}=mul(c22_{i},j_{i}),al_{i}=add(add(mul(c2_{i},mul(j_{i},j_{i})),mul(c11_{i},jp_{i})),cb_{i});\n')
for c in code: w('  '+c+'\n')
for M,r in enumerate(res): w(f'  {{dd r={"one" if r=="ONE" else r}; memcpy(out+{2*M}*np+t,&r.h,64); memcpy(out+{2*M+1}*np+t,&r.l,64);}}\n')
w(''' }}
// sum over points of F_M * E * W0[i]W1[j]W2[k] (n^3 points, last index fastest), dd.  F [2][npts], E [2][npts], W [2][n] each
''')
f.close(); print(n,'temps',cnt[0])
