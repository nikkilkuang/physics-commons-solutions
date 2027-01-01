"""Section 11.9: the 3-manifolds H_+ and H_- glued from the pieces P^ (eight copies of the rectangle D) and Q^ = P^/iota (four copies).

Model.  The orbit space B consists of N copies g of D = [0,a]x[0,1] with the sides 1: x=0, 2: Y=0, 3: x=a (mirror lines) and 4: Y=1 (axis, the circles are collapsed).
Copy g is glued along the side i to the copy r_i(g), with the identity in the coordinates (x,Y) of D, and psi_(r_i g) = eps*psi_g + c*pi, eps = +1 or -1, c = 0 or 1.
In the piece P^ the copies are the sectors m = 0,...,7 around O; sector m lies between the rays m and m+1 (counter-clockwise); even rays are of type x=0, odd rays of type Y=0.
theta (of the piece) on the sector m is theta_D if t(m)=0 and pi-theta_D if t(m)=1; t changes at the odd rays only.  Edge E_k: ray 2k-1, arc I_k: ray 2k (mod 8).  Q^: sectors mod 4, and psi jumps by pi if one passes from sector 3 to sector 0.

Checked: (A) the table of the edges, arcs and of the two isometries between edges in Section 11.9;
(B) for all numbers p-1 <= 4 of pieces P^ and k <= 4 of pieces Q^ (p+k >= 2), both types and several orders of the pieces:
    r_i are involutions without fixed points; (r1 r2)^4 = 1 with orbits of 8 copies around O on P^ and (r1 r2)^2 = 1 with 4 copies on Q^, where psi is shifted by pi; (r2 r3)^2 = 1 with 4 copies around (a,0) and no shift;
    B is connected, chi(|B|) = 1-p, number of cone points k; theta is globally defined for H_+ and not for H_-; the same for d/dpsi (tested separately, with the signs eps);
    the integral homology of H from a cell complex (circle = 2 vertices + 2 edges): H_0 = Z, H_1 = Z^p + (Z/2)^k, H_2 = Z^p, H_3 = Z (so H is closed, connected and orientable), as for #^p(S1xS2) # k RP3;
(C) the same for the gluing by the group of order 16 of Section 11.1(d): #^3(S1xS2);
(D) controls: wrong gluings are detected."""
import sys, itertools, random
from flint import fmpz_mat

# ---------- pieces ----------
def sector_r1(m): return m-1 if m%2==0 else m+1      # neighbour across the ray of type x=0 (even ray)
def sector_r2(m): return m+1 if m%2==0 else m-1      # neighbour across the ray of type Y=0 (odd ray)
def t_label():
    t={0:0}; m=0
    for _ in range(8):
        n=(m+1)%8; ray=(m+1)%8; v=t[m]^(ray%2)       # passing the ray m+1; theta -> pi-theta at odd rays
        if n in t: assert t[n]==v
        t[n]=v; m=n
    return t
T=t_label()
def edge(k):
    """sectors of the edge E_k in the boundary orientation of the disc P (counter-clockwise): (start, end)"""
    ray=(2*k-1)%8; return ((ray-1)%8,ray)
def edge_map(k,l,sign):
    """the isometry E_k -> E_l with theta -> theta (sign=+1) or pi-theta (sign=-1), as a map of sectors"""
    out={}
    for m in edge(k):
        c=[n for n in edge(l) if (T[n]==T[m])==(sign==1)]; assert len(c)==1; out[m]=c[0]
    return out

class Gluing:
    """copies g with side identifications nb[g][i]=(g',eps,c), i=1,2,3"""
    def __init__(s): s.nb={}
    def join(s,g,i,h,eps=1,c=0):
        for a,b in ((g,h),(h,g)):
            d=s.nb.setdefault(a,{}); assert i not in d or d[i]==(b,eps,c); d[i]=(b,eps,c)     # psi -> eps psi + c pi is an involution mod 2 pi
    def piece(s,name,kind,shift=1):
        n=8 if kind=='P' else 4
        for m in range(n):
            for i,f in ((1,sector_r1),(2,sector_r2)):
                q=f(m); jump=(kind=='Q' and q%n!=q); s.join((name,m),i,(name,q%n),1,shift if jump else 0)
    def glue(s,A,k,B,l,sign,size,eps=None):
        """glue E_k of the piece A to E_l of B by J^sign"""
        if eps is None: eps=sign
        for m,n in edge_map(k,l,sign).items(): s.join((A,m%size[A]),3,(B,n%size[B]),eps,0)

def horizon(kinds,typ,wrong=None):
    """H_+ (typ=+1) or H_- (typ=-1) from the list of pieces, e.g. 'PQQ'"""
    G=Gluing(); size=[8 if q=='P' else 4 for q in kinds]; N=len(kinds)
    for i,q in enumerate(kinds): G.piece(i,q,0 if wrong=='noshift' else 1)
    for i in range(N):
        s=typ if i==N-1 else 1
        G.glue(i,0,(i+1)%N,1,s,size,eps=(1 if wrong=='eps' else None))
        if kinds[i]=='P': G.glue(i,2,i,3,1,size)
    return G

# ---------- tests of the permutations ----------
def orbit(nb,g,sides):
    o=[g]; seen={g}
    for x in o:
        for i in sides:
            y=nb[x][i][0]
            if y not in seen: seen.add(y); o.append(y)
    return seen
def orbits(nb,sides):
    left=sorted(nb); done=set(); out=[]
    for g in left:
        if g not in done: o=orbit(nb,g,sides); done|=o; out.append(o)
    return out
def walk(nb,g,word):
    """follow the sides in word starting in copy g; returns the final copy and the map psi -> eps psi + c pi"""
    e,c=1,0
    for i in word: h,e1,c1=nb[g][i]; g=h; e,c=e1*e,(e1*c+c1)%2
    return g,e,c
def character(nb,chi):
    """is there a sign v(g) with v(r_i g) = chi(i) v(g)?  chi=None: with v(r_i g) = eps v(g), i.e. a global vector field v d/dpsi"""
    s=min(nb); v={s:1}; st=[s]
    while st:
        g=st.pop()
        for i in (1,2,3):
            h=nb[g][i][0]; w=(nb[g][i][1] if chi is None else chi[i])*v[g]
            if h not in v: v[h]=w; st.append(h)
            elif v[h]!=w: return False
    return True
# ---------- cell complex ----------
def homology(nb):
    """cells: face f, sides s1..s4, corners O=(0,0), A=(a,0), C=(0,1), E=(a,1) of every copy; times v0,v1 (psi=0,pi), e0,e1 (psi in (0,pi),(pi,2pi)); on the axis (s4,C,E) the circle is collapsed"""
    axis={'s4','C','E'}; dim={'f':2,'s1':1,'s2':1,'s3':1,'s4':1,'O':0,'A':0,'C':0,'E':0}
    bd={'f':[('s2',1),('s3',1),('s4',-1),('s1',-1)],'s1':[('C',1),('O',-1)],'s2':[('A',1),('O',-1)],'s3':[('E',1),('A',-1)],'s4':[('E',1),('C',-1)],'O':[],'A':[],'C':[],'E':[]}
    on={1:['s1','O','C'],2:['s2','O','A'],3:['s3','A','E'] }
    par={}
    def find(x):
        sg=1
        while par[x][0]!=x: sg*=par[x][1]; x=par[x][0]
        return x,sg
    def cell(g,b,z):
        """cell b x z of copy g; None if degenerate"""
        if b in axis: return None if z[0]=='e' else (g,b,'*')
        return (g,b,z)
    circ=['v0','v1','e0','e1']
    for g in nb:
        for b in dim:
            for z in circ:
                x=cell(g,b,z)
                if x: par.setdefault(x,(x,1))
    def move(z,eps,c):
        j=int(z[1])
        if z[0]=='v': return 'v%d'%((eps*j+c)%2),1
        return ('e%d'%((j+c)%2),1) if eps==1 else ('e%d'%((c-j-1)%2),-1)
    for g in nb:
        for i in (1,2,3):
            h,eps,c=nb[g][i]
            for b in on[i]:
                for z in circ:
                    x=cell(g,b,z)
                    if x is None: continue
                    z2,sg=move(z,eps,c); y=cell(h,b,z2); (X,sx),(Y,sy)=find(x),find(y)
                    if X==Y:
                        if sx*sy*sg!=1: return None                # a cell is folded onto itself
                    else: par[X]=(Y,sx*sy*sg)
    D=lambda x:dim[x[1]]+(1 if x[2][0]=='e' else 0); reps=[[],[],[],[]]
    for x in par:
        if par[x][0]==x: reps[D(x)].append(x)
    ix=[{x:i for i,x in enumerate(q)} for q in reps]; M=[]
    for d in (1,2,3):
        A=[[0]*len(reps[d]) for _ in reps[d-1]]
        for x,j in ix[d].items():
            g,b,z=x; terms=[(cell(g,q,z if z!='*' else 'v0'),s) for q,s in bd[b]]
            if z[0]=='e': n=int(z[1]); s=(-1)**dim[b]; terms+=[(cell(g,b,'v%d'%((n+1)%2)),s),(cell(g,b,'v%d'%n),-s)]
            for y,s in terms:
                if y is None: continue
                Y,sg=find(y); A[ix[d-1][Y]][j]+=s*sg
        M.append(fmpz_mat(A))
    for a,b in ((0,1),(1,2)):
        if any(int(v)!=0 for v in (M[a]*M[b]).entries()): raise ArithmeticError('boundary of boundary')
    out=[]; rk=[0]+[m.rank() for m in M]+[0]
    for d in range(4):
        tors=[]
        if d<3: S=M[d].snf(); tors=[abs(int(S[i,i])) for i in range(min(S.nrows(),S.ncols())) if abs(int(S[i,i]))>1]
        out.append((len(reps[d])-rk[d]-rk[d+1],tors))
    return out,sum((-1)**d*len(reps[d]) for d in range(4))
def analyse(G):
    nb=G.nb; N=len(nb); o={}
    o['involutions']=all(set(nb[g])=={1,2,3} and all(nb[g][i][0]!=g and nb[nb[g][i][0]][i][0]==g for i in (1,2,3)) for g in nb)
    o12=orbits(nb,(1,2)); o23=orbits(nb,(2,3)); o['P']=sum(len(q)==8 for q in o12); o['Q']=sum(len(q)==4 for q in o12); idt=lambda g,w:walk(nb,g,w)==(g,1,0)
    o['O']=len(o12)==o['P']+o['Q'] and all((len(q)==8 and idt(g,(1,2)*4)) or (len(q)==4 and walk(nb,g,(1,2)*2)==(g,1,1)) for q in o12 for g in q)
    o['A']=all(len(q)==4 for q in o23) and all(idt(g,(2,3)*2) for g in nb)
    o['connected']=len(orbit(nb,min(nb),(1,2,3)))==N
    V=len(o12)+len(o23)+N//2+N//2; E=3*N//2+N; o['chi']=V-E+N; o['circles']=sorted(len(q) for q in orbits(nb,(1,3)))
    o['theta']=character(nb,{1:1,2:-1,3:1}); o['K']=character(nb,None); o['B_orientable']=character(nb,{1:-1,2:-1,3:-1})
    h=homology(nb); o['homology'],o['chi_H']=h if h else (None,None); return o

if __name__=='__main__':
    allok=True
    def report(name,good,extra=''):
        global allok
        allok&=bool(good); print('%-78s %s  %s'%(name,extra,'OK' if good else 'FAILED'))
    # (A)
    arcs=[{T[(2*k-1)%8],T[2*k]} for k in range(4)]; report('(A) theta on the arcs I_0..I_3 is 0,pi,0,pi',arcs==[{0},{1},{0},{1}])
    ends=[(T[edge(k)[0]],T[edge(k)[1]]) for k in range(4)]; report('    edges E_0..E_3 lead from pi to 0, 0 to pi, pi to 0, 0 to pi',ends==[(1,0),(0,1),(1,0),(0,1)])
    rot=[lambda m,j=j:(m+2*j)%8 for j in range(4)]; ref=[lambda m,j=j:(2*j+7-m)%8 for j in range(4)]; good=True; tab=set()
    for k in range(4):
        for l in range(4):
            maps={}
            for f in rot+ref:                                                # the dihedral group generated by the reflections in the rays (it maps rays of type x=0 to such rays)
                if {f(m) for m in edge(k)}==set(edge(l)):
                    key=tuple(f(m) for m in edge(k)); th={T[f(m)]==T[m] for m in range(8)}; good&=len(th)==1; maps[key]=(th.pop(),key==edge(l))
            good&=len(maps)==2 and {v[0] for v in maps.values()}=={True,False}
            for key,(th,orient) in maps.items():
                good&=edge_map(k,l,1 if th else -1)==dict(zip(edge(k),key))
                if k!=l: tab.add(((k-l)%2,'theta kept' if th else 'theta -> pi-theta','boundary orientation kept' if orient else 'boundary orientation reversed'))
    good&=tab=={(1,'theta kept','boundary orientation reversed'),(1,'theta -> pi-theta','boundary orientation kept'),(0,'theta kept','boundary orientation kept'),(0,'theta -> pi-theta','boundary orientation reversed')}
    report('    two isometries E_k -> E_l for all k,l; effect on theta and orientation',good)
    s_ok=all(T[(m+4)%8]==T[m] for m in range(8)) and all(tuple((m+4)%8 for m in edge(k))==edge((k+2)%4) for k in range(4)); report('    s (rotation by pi) keeps theta and maps E_k to E_(k+2)',s_ok)
    # (B)
    random.seed(1); n=0; good=True; lines=[]
    for u in range(5):
        for k in range(5):
            if u+k==0: continue
            p=u+1; words={'P'*u+'Q'*k,'Q'*k+'P'*u}
            for _ in range(3): w=list('P'*u+'Q'*k); random.shuffle(w); words.add(''.join(w))
            res=set()
            for w in sorted(words):
                for typ in (1,-1):
                    o=analyse(horizon(w,typ)); g=o['involutions'] and o['O'] and o['A'] and o['connected'] and o['P']==u and o['Q']==k and o['chi']==1-p and o['theta']==(typ==1) and o['K']==(typ==1) and o['B_orientable']==(typ==1)
                    g=g and o['homology']==[(1,[]),(p,[2]*k),(p,[]),(1,[])] and o['chi_H']==0; good&=g; n+=1; res.add((typ,g))
                    if not g: print('FAILED',w,typ,o)
            lines.append('p=%d k=%d: %d gluings %s'%(p,k,2*len(words),'ok' if all(g for _,g in res) else 'FAILED'))
    print('; '.join(lines)); report('(B) %d gluings H_+, H_-, p <= 5, k <= 4: permutations, theta, d/dpsi, homology'%n,good)
    # (C) regular action of the group (r1r2)^4=(r2r3)^2=(r1r3)^2=1 = D_4 x Z_2: element (d,z), d in the dihedral group acting on 8 sectors, z = 0,1
    G=Gluing()
    for z in (0,1):
        for m in range(8): G.join((z,m),1,(z,sector_r1(m)%8)); G.join((z,m),2,(z,sector_r2(m)%8)); G.join((z,m),3,(1-z,m))
    o=analyse(G); report('(C) group of order 16: #^3(S1xS2), orbit space a sphere with 4 holes',o['involutions'] and o['O'] and o['A'] and o['connected'] and o['chi']==-2 and o['circles']==[4,4,4,4] and o['theta'] and o['K'] and o['B_orientable'] and o['homology']==[(1,[]),(3,[]),(3,[]),(1,[])] and o['chi_H']==0,'sides per boundary circle %s'%o['circles'])
    # (D)
    c=[]
    o=analyse(horizon('PQ',1,'noshift')); c.append(not o['O'] and o['homology'][1]!=(2,[2]))                                    # quotient by s without the rotation of the circle
    o=analyse(horizon('PQ',-1,'eps')); c.append(o['homology'][3]!=(1,[]) and o['K'])                                              # J^- without psi -> -psi: d/dpsi global, but H not orientable
    G=Gluing(); G.piece(0,'P'); G.glue(0,0,0,2,1,[8]); G.glue(0,1,0,3,1,[8]); o=analyse(G); c.append(o['homology'][3]!=(1,[]))   # k-l even with J^+: not orientable
    G=Gluing(); G.piece(0,'P'); a,b=edge(0),edge(1); e,f=edge(2),edge(3); G.join((0,a[0]),3,(0,b[1])); G.join((0,a[1]),3,(0,e[1])); G.join((0,b[0]),3,(0,e[0])); G.join((0,f[0]),3,(0,f[1])); c.append(not analyse(G)['A'])   # wrong number of copies around (a,0)
    report('(D) controls (4 wrong gluings) detected',all(c),str(c))
    print('ALL OK' if allok else 'FAILED'); sys.exit(0 if allok else 1)
