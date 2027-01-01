"""Two determinations of the same list of zeros (different windows, strips or parameters), compared one to one: finds zeros that are missing or listed twice, for example at the joints of the
windows of one of them. All zeros of both lists that are closer than T = 4e-3 are joined to clusters; a cluster must contain equally many zeros of both lists. So a lost zero is found
even if another zero lies next to it, and a double entry at any distance below T. Zeros within T of the edges of the strip or of the common intervals are left out (their partner can lie outside).
    usage: compare_lists.py a.npz b.npz [--fix out.npz] [--test]     --fix: writes list a, with doubles removed and lost zeros added from b (only in clusters with unequal numbers)
    --test: removes zeros from a copy of list b and adds double entries to a copy of list a (200 of each at random; from list b also one zero of every pair closer than T), and counts how many of these errors are found"""
import sys, os, numpy as np
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.optimize import linear_sum_assignment
T=4e-3; pts=lambda z:np.c_[z.real,z.imag]; name=lambda f:'/'.join(f.split('/')[-2:])
def ranges(ra,rb): return [(max(a[0],b[0]),min(a[1],b[1])) for a in ra for b in rb if min(a[1],b[1])>max(a[0],b[0])]
def compare(za,zb,R,C):
    """number of compared zeros of a and b, distances of the partners, clusters with unequal numbers [(zeros of a, zeros of b)], number of clusters with several zeros of both lists, zeros of a left out at the edges"""
    def inside(z,e):
        i=np.searchsorted(L,z.real,side='right')-1; return (i>=0)&(z.real>L[i]+e)&(z.real<U[i]-e)&(z.imag>-C+e)
    L=np.array([a for a,b in R]); U=np.array([b for a,b in R]); near=lambda z:inside(z,-T)|inside(z,T)|np.any([abs(z.real-u)<T for u in np.r_[L,U]],axis=0)&(z.imag>-C-T)
    A,B=za[near(za)],zb[near(zb)]; p=np.concatenate([A,B]); isb=np.arange(len(p))>=len(A); q=cKDTree(pts(p)).query_pairs(T,output_type='ndarray')
    n,c=connected_components(coo_matrix((np.ones(len(q)),(q[:,0],q[:,1])),shape=(len(p),)*2),directed=False); edge=np.zeros(n,bool); edge[c[~inside(p,T)]]=True
    na,nb=np.bincount(c[~isb],minlength=n),np.bincount(c[isb],minlength=n); one=~edge&(na==1)&(nb==1); ia=np.full(n,-1); ib=np.full(n,-1); ia[c[~isb]]=np.arange(len(A)); ib[c[isb]]=np.arange(len(B)); D=[abs(A[ia[one]]-B[ib[one]])]; bad=[]
    w=np.where(~edge&~one)[0]; o=np.argsort(c,kind='stable'); s=np.searchsorted(c[o],np.arange(n+1)); multi=0
    for k in w:
        m=o[s[k]:s[k+1]]; x,y=p[m[~isb[m]]],p[m[isb[m]]]; multi+=len(x)==len(y)
        if len(x)==len(y): d=abs(x[:,None]-y[None]); i,j=linear_sum_assignment(d); D.append(d[i,j])
        else: bad.append((x,y))
    return int(na[~edge].sum()),int(nb[~edge].sum()),np.concatenate(D),bad,multi,int(na[edge].sum())
def joint(z,q):
    """distance of z from the nearest joint of list q"""
    h=float(q['half']); a=[r for r in q['runs'] if r[0]<=z.real<=r[1]]; return abs((z.real-a[0][0])/(2*h)-round((z.real-a[0][0])/(2*h)))*2*h if len(a) else np.nan
if __name__=='__main__':
    fa,fb=sys.argv[1:3]; qa,qb=dict(np.load(fa)),dict(np.load(fb)); C=min(float(qa['C']),float(qb['C'])); R=sorted(ranges(qa['runs'],qb['runs'])); za,zb=qa['z'],qb['z']; na,nb,d,bad,multi,ne=compare(za,zb,R,C)
    more=sum(max(len(x)-len(y),0) for x,y in bad); less=sum(max(len(y)-len(x),0) for x,y in bad)
    print(f"{name(fa)} (C={float(qa['C']):g}, half={float(qa['half']):g}) against {name(fb)} (C={float(qb['C']):g}, half={float(qb['half']):g}): {na} zeros of the first list with Im k > {-C:g} compared, {nb} of the second; median distance {np.median(d):.1e}, 99.9 % {np.quantile(d,.999):.1e}, largest {d.max():.1e}; farther apart than 1e-3: {(d>1e-3).sum()}, than 2e-3: {(d>2e-3).sum()}")
    print(f"   one to one in all clusters except {len(bad)}; more zeros in the first list: {more}; more zeros in the second list: {less}; clusters with several zeros of both lists: {multi}; left out at the edges: {ne} zeros")
    for x,y in bad[:12]: print("   unequal: first",', '.join(f'{u:.7f}' for u in x),'| second',', '.join(f'{u:.7f}' for u in y),f"| distance from the nearest joint of the first and the second list {joint((list(x)+list(y))[0],qa):.1e}, {joint((list(x)+list(y))[0],qb):.1e}")
    if '--test' in sys.argv:
        g=np.random.default_rng(1); inn=lambda z:z[np.array([any(a+.01<u.real<b-.01 for a,b in R) and u.imag>-C+.01 for u in z],bool)]; S=inn(g.choice(zb,400)); S=S[:200]; P=pts(zb); pr=cKDTree(P).query_pairs(T,output_type='ndarray'); K=inn(zb[pr[:,0]])
        keep=~np.isin(zb,np.r_[S,K]); r=compare(za,zb[keep],R,C); m=int((~keep).sum()); print(f"   test 1: {m} zeros removed from the second list ({len(K)} of them from pairs closer than {T:g}): found {sum(max(len(x)-len(y),0) for x,y in r[3])}")
        S=inn(g.choice(za,400))[:200]; e=S+g.uniform(0,1.5e-3,len(S))*np.exp(2j*np.pi*g.uniform(size=len(S))); r=compare(np.r_[za,e],zb,R,C); print(f"   test 2: {len(S)} double entries added to the first list at distances up to 1.5e-3: found {sum(max(len(x)-len(y),0) for x,y in r[3])}")
    if '--fix' in sys.argv:
        out=sys.argv[sys.argv.index('--fix')+1]; rem=[]; add=[]
        for x,y in bad:
            k=min(len(x),len(y)); i,j=linear_sum_assignment(abs(x[:,None]-y[None])) if k else ([],[]); rem+=[x[u] for u in range(len(x)) if u not in i]; add+=[y[u] for u in range(len(y)) if u not in j]
        keep=~np.isin(za,rem); runs=qa['runs']; ir=lambda z:int(np.argmax((runs[:,0]<=z.real)&(z.real<=runs[:,1]))); z=np.concatenate([za[keep],np.array(add,complex)]); run=np.concatenate([qa['run'][keep],[ir(x) for x in add]]).astype(int); o=np.argsort(z.real)
        qa['z']=z[o]; qa['run']=run[o]; np.savez(out,**qa); print(f"   written: {name(out)}, {len(za)} -> {len(z)} zeros ({(~keep).sum()} removed, {len(add)} added)")
