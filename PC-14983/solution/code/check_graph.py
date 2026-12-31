#!/usr/bin/env python3
"""Exact check of the combinatorial data used in sections 3.2, 3.4 and 4 of the solution.

(1) From explicit fields with three invariant parabolas (rational data; signs and orders decided with 30 digits) the cyclic order of the separatrices at the six
    saddles is computed and compared with the table at the beginning of section 4; the faces of the plane graph are traced, with their orientations.
(2) Purely combinatorial statements about the graph (common arrows, triangles without common vertex, lines, exponents).
(3) Proof of Proposition 4: for each admissible set of winding numbers all closed walks with the given multiplicities are enumerated.
(4) Proof of Proposition 6 (1): the corners named there are corners of the table and lie in the outer face.
(5) Proof of Proposition 5 (4): the time-reversal symmetry.   (runs in a few seconds)"""
import itertools
import sympy as sp
x=sp.symbols('x'); R=sp.Rational
TRI={'f1':['I','S1','M'],'f12':["I'",'I','S1'],'f23':['I','S2',"I'"],'f2':["I'","M'",'S2']}
tri_arrows={f:[(t[k],t[(k+1)%3]) for k in range(3)] for f,t in TRI.items()}
G=set(a for v in tri_arrows.values() for a in v); assert len(G)==9
# table of section 4: cyclic orders (up to orientation); 'from A' = incoming separatrix from A, 'to B' = outgoing separatrix to B
TABLE={'S1':['from I','to M','free in',"to I'"],'S2':['from I',"to I'","from M'",'free out'],'M':['from S1','to I','free in','free out'],
       "M'":["from I'",'to S2','free in','free out'],'I':["from I'",'to S1','from M','to S2'],"I'":['from S2','to I','from S1',"to M'"]}
CORNERS={'S1':{('from I','to M'):'f1',("to I'",'from I'):'f12',('to M','free in'):'out',('free in',"to I'"):'out'},
 'S2':{('from I',"to I'"):'f23',("to I'","from M'"):'f2',("from M'",'free out'):'out',('free out','from I'):'out'},
 'M':{('from S1','to I'):'f1',('to I','free in'):'out',('free in','free out'):'out',('free out','from S1'):'out'},
 "M'":{("from I'",'to S2'):'f2',('to S2','free in'):'out',('free in','free out'):'out',('free out',"from I'"):'out'},
 'I':{("from I'",'to S1'):'f12',('to S1','from M'):'f1',('from M','to S2'):'out',('to S2',"from I'"):'f23'},
 "I'":{('from S2','to I'):'f23',('to I','from S1'):'f12',('from S1',"to M'"):'out',("to M'",'from S2'):'f2'}}
LINE={('S1','M'):1,('S1',"I'"):1,('S2',"I'"):1,('M','I'):2,("I'",'I'):2,("I'","M'"):2,('I','S1'):3,('I','S2'):3,("M'",'S2'):3}   # 'Levels'
def cyc(s): return [tuple(s[k:]+s[:k]) for k in range(len(s))]
def same_cyclic(s,t): return tuple(s) in cyc(list(t)) or tuple(s) in cyc(list(reversed(t)))
# ---------- (1) geometry
def geometry(c,l,r12,r23):
    g=[c[0]*x**2]; g.append(sp.expand(g[0]+(c[1]-c[0])*(x-r12[0])*(x-r12[1]))); g.append(sp.expand(g[1]+(c[2]-c[1])*(x-r23[0])*(x-r23[1])))
    r13=sorted(sp.roots(sp.Poly(g[0]-g[2],x),multiple=True)); typ='X' if min(r12)<min(r23) else 'X*'
    nm={(1,2,0):'M',(1,3,0):'S1',(2,3,0):'I',(1,2,1):"I'",(1,3,1):'S2',(2,3,1):"M'"}
    if typ=='X*': nm={(4-j,4-i,s):v for (i,j,s),v in nm.items()}
    pts={nm[(i,j,s)]:(i,j,rr[s]) for (i,j),rr in (((1,2),r12),((1,3),r13),((2,3),r23)) for s in (0,1)}
    sg=lambda e:(1 if sp.simplify(e)>0 else -1)
    xdot=lambda i,X:l[i-1]*sp.prod([g[i-1]-g[j] for j in range(3) if j!=i-1]).subs(x,X)          # x-component of the field on y=g_i
    half={}                                                                                      # vertex -> list (ccw) of (label,parabola,side)
    for v,(i,j,X0) in pts.items():
        L=[]
        for side in (1,-1):
            for i0 in sorted((i,j),key=lambda k:sp.N(sp.diff(g[k-1],x).subs(x,X0),30)):            # ccw: right side by increasing slope, then left side
                nb=[(w,p[2]) for w,p in pts.items() if i0 in p[:2] and sg(side*(p[2]-X0))>0 and w!=v]
                nb=min(nb,key=lambda t:abs(sp.N(t[1]-X0,30))) if nb else None
                X1=X0+side if nb is None else (X0+nb[1])/2
                out=sg(xdot(i0,X1))==side
                L.append((('free out' if out else 'free in') if nb is None else ('to ' if out else 'from ')+nb[0],i0,side))
        half[v]=L
    for v in TABLE: assert same_cyclic([h[0] for h in half[v]],TABLE[v]),(typ,v,half[v])
    for v in half:
        for lab,i0,side in half[v]:                                                              # lines of the arrows (type X: line=parabola)
            if lab.startswith('to '): assert LINE[(v,lab[3:])]==(i0 if typ=='X' else 4-i0)
    if typ=='X':                                                                                 # free separatrices as listed in 3.4 (parabola, side)
        assert {(v,lab,i0,side) for v in half for lab,i0,side in half[v] if lab.startswith('free')}=={('M','free in',1,-1),('M','free out',2,-1),
            ('S1','free in',3,-1),('S2','free out',1,1),("M'",'free in',2,1),("M'",'free out',3,1)}
    # faces: from vertex v along half-edge k to the next vertex w, then turn to the clockwise neighbour of the edge of arrival (face on the left)
    def arrive(v,k):
        lab,i0,side=half[v][k]
        if lab.startswith('free'): return None
        w=lab.split(' ')[1]; return w,next(m for m,h in enumerate(half[w]) if h[1]==i0 and h[2]==-side)
    faces=[]; seen=set()
    for v in half:
        for k in range(4):
            if half[v][k][0].startswith('free') or (v,k) in seen: continue
            cur=(v,k); face=[]
            while cur not in seen:
                seen.add(cur); w,m=arrive(*cur); face.append((cur[0],half[cur[0]][cur[1]][0],w))
                n=(m-1)%4                                                                        # clockwise neighbour
                while half[w][n][0].startswith('free'): n=(n-1)%4
                cur=(w,n)
            faces.append(face)
    assert len(faces)==5
    tri=[]; outer=[]; ori={}                                                                     # ori: +1 if the flow runs counterclockwise around the triangle
    for F in faces:
        ar=[(a,b) if lab.startswith('to') else (b,a) for a,lab,b in F]; coherent=len(set(lab.startswith('to') for a,lab,b in F))==1
        if len(F)==3: assert coherent; tri.append(frozenset(ar)); ori[frozenset(ar)]=1 if F[0][1].startswith('to') else -1
        else: outer.append((F,coherent))
    assert set(tri)==set(frozenset(v) for v in tri_arrows.values()) and len(tri)==4
    o={f:ori[frozenset(v)] for f,v in tri_arrows.items()}; assert o['f1']==o['f23']==-o['f12']==-o['f2']            # orientations used in Proposition 4
    assert len(outer)==1 and not outer[0][1]
    assert set((a,b) if lab.startswith('to') else (b,a) for a,lab,b in outer[0][0])=={('S1','M'),('M','I'),('I','S2'),('S1',"I'"),("I'","M'"),("M'",'S2')}
    # corners: two cyclically neighbouring separatrices belong to the triangle f iff both are arrows of f
    for v in half:
        for k in range(4):
            a,b=half[v][k][0],half[v][(k+1)%4][0]; arr=[None if h.startswith('free') else (v,h[3:]) if h.startswith('to ') else (h[5:],v) for h in (a,b)]
            fs=[f for f in TRI if arr[0] in tri_arrows[f] and arr[1] in tri_arrows[f]]
            name=fs[0] if fs else 'out'
            assert CORNERS[v].get((a,b),CORNERS[v].get((b,a)))==name,(v,a,b,name)
    return typ
n=0
for l in ((3,1,4),(R(3,2),1,R(17,10)),(4,1,3)):
    for r12,r23 in (((R(-1),R(1)),(R(-9,10),R(11,10))),((R(-1),R(1)),(R(-1,2),R(2))),((R(-9,10),R(11,10)),(R(-1),R(1))),((R(-1,2),R(2)),(R(-1),R(1)))):
        geometry((R(0),R(1),R(3)),l,r12,r23); n+=1
print('PASS (1) cyclic orders, corners, faces, orientations and lines agree with section 4 for %d explicit fields of types X and X*'%n)
# ---------- (2) graph
common={(f,g):[a for a in tri_arrows[f] if a in tri_arrows[g]] for f,g in itertools.combinations(TRI,2)}
assert common[('f1','f12')]==[('I','S1')] and common[('f12','f23')]==[("I'",'I')] and common[('f23','f2')]==[('S2',"I'")]
assert all(not common[k] for k in common if k not in (('f1','f12'),('f12','f23'),('f23','f2')))
assert [k for k in itertools.combinations(TRI,2) if not set(TRI[k[0]])&set(TRI[k[1]])]==[('f1','f2')]
grp1,grp2=set(TRI['f1']),set(TRI['f2'])
assert set(a for a in G if (a[0] in grp1)!=(a[1] in grp1))=={("I'",'I'),('S1',"I'"),('I','S2')} and grp1|grp2==set(TABLE)
exp={v:(LINE[next(a for a in tri_arrows['f1' if v in grp1 else 'f2'] if a[1]==v)],LINE[next(a for a in tri_arrows['f1' if v in grp1 else 'f2'] if a[0]==v)]) for v in TABLE}
assert exp=={'I':(2,3),'S1':(3,1),'M':(1,2),"I'":(1,2),'S2':(3,1),"M'":(2,3)}                     # exponents l_i/l_j of (3.2)
for v in CORNERS:                                                                                # every (incoming,outgoing) pair of connections has the same exponent l_i/l_j
    ins=[a for a in G if a[1]==v]; outs=[a for a in G if a[0]==v]
    assert all((LINE[a],LINE[b])==exp[v] for a in ins for b in outs)
print('PASS (2) common arrows, disjoint triangles, arrows between the two groups, exponents (3.2)')
# ---------- (3) closed walks of Proposition 4
def circuits(mult):
    tot=sum(mult.values()); res=set(); start=next(a for a in mult if mult[a])
    def rec(path,left):
        if len(path)==tot:
            if path[-1][1]==path[0][0]: res.add(min(cyc([a[0] for a in path])))
            return
        for a in left:
            if left[a] and a[0]==path[-1][1]:
                left[a]-=1; rec(path+[a],left); left[a]+=1
    m=dict(mult); m[start]-=1; rec([start],m); return res
walk42=min(cyc(['I','S1','M','I','S2',"I'"])); walk43=min(cyc(["I'",'I','S1',"I'","M'",'S2']))
for sup,w in ((('f1','f23'),walk42),(('f12','f2'),walk43)):
    mult={a:sum(1 for f in sup if a in tri_arrows[f]) for a in G}; assert max(mult.values())==1
    assert circuits(mult)=={w}
cnt=lambda w:{v:w.count(v) for v in TABLE}
assert cnt(walk42)=={'I':2,'S1':1,'M':1,'S2':1,"I'":1,"M'":0} and cnt(walk43)=={"I'":2,'I':1,'S1':1,"M'":1,'S2':1,'M':0}
assert (set(walk42)&set(walk43))-{'I',"I'"}=={'S1','S2'}
def sub(w,a,b):
    w=list(w); k=w.index(a); w=w[k:]+w[:k]; return w[:w.index(b)+1]
assert sub(walk42,'S1','S2')==['S1','M','I','S2'] and sub(walk43,'S1','S2')==['S1',"I'","M'",'S2'] and sub(walk42,'S2','S1')==sub(walk43,'S2','S1')==['S2',"I'",'I','S1']
# corners in which the two walks pass I and I'
def passes(w,v):
    w=list(w); k=len(w); return [CORNERS[v].get(('from '+w[i-1],'to '+w[(i+1)%k]),CORNERS[v].get(('to '+w[(i+1)%k],'from '+w[i-1]))) for i in range(k) if w[i]==v]
assert sorted(passes(walk42,'I'))==['f12','out'] and passes(walk42,"I'")==['f23'] and sorted(passes(walk43,"I'"))==['f23','out'] and passes(walk43,'I')==['f12']
print('PASS (3) the walks (4.2), (4.3) are the only ones; common vertices, common part S_2->I\'->I->S_1, corners at I and I\'')
# ---------- (4) corners used in Proposition 6 (1)
for v,a,b in (('S1','to M','free in'),('M','from S1','free out'),('S1','free in',"to I'"),("M'","from I'",'free out'),('S2','free out','from I'),('M','to I','free in'),
              ('S2',"from M'",'free out'),("M'",'to S2','free in')):
    assert CORNERS[v].get((a,b),CORNERS[v].get((b,a)))=='out'
inn={v:sum(1 for h in TABLE[v] if h.startswith('from') or h=='free in') for v in TABLE}; assert all(k==2 for k in inn.values())
assert sum(1 for v in TABLE for h in TABLE[v] if h.startswith('free'))==6
isin=lambda h:h.startswith('from') or h=='free in'
assert all(isin(TABLE[v][k])!=isin(TABLE[v][(k+1)%4]) for v in TABLE for k in range(4))
print('PASS (4) corners of Proposition 6 (1) are outer corners; separatrices alternate; six free separatrices')
# ---------- (5) time reversal
s={'I':"I'","I'":'I','S1':'S2','S2':'S1','M':"M'","M'":'M'}
assert set((s[b],s[a]) for a,b in G)==G and all(LINE[(s[b],s[a])]==4-LINE[(a,b)] for a,b in G)
rev=lambda h:{'free in':'free out','free out':'free in'}.get(h) or (('to '+s[h[5:]]) if h.startswith('from') else ('from '+s[h[3:]]))
fm={'f1':'f2','f2':'f1','f12':'f23','f23':'f12','out':'out'}
for v in CORNERS:
    for (a,b),f in CORNERS[v].items():
        assert CORNERS[s[v]].get((rev(a),rev(b)),CORNERS[s[v]].get((rev(b),rev(a))))==fm[f]
assert min(cyc([s[v] for v in reversed(walk42)]))==walk43
print('PASS (5) time-reversal symmetry: arrows, lines 1<->3, corners f1<->f2, f12<->f23, outer<->outer, walks (4.2)<->(4.3)')
print('ALL CHECKS PASSED')
