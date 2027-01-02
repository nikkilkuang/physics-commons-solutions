"""Exact plane realization and noncongruence of the benchmark propellers."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from benchmark import POINT, LINE, involutions

TRI = ((F(0),F(0)), (F(1),F(0)), (F(12,25),F(43,50)))

def sub(a,b):return a[0]-b[0],a[1]-b[1]
def dot(a,b):return a[0]*b[0]+a[1]*b[1]
def cross(a,b,c):
    u,v=sub(b,a),sub(c,a)
    return u[0]*v[1]-u[1]*v[0]
def reflect(p,a,b):
    u=sub(b,a);d=sub(p,a)
    t=2*dot(d,u)/dot(u,u)
    return a[0]+t*u[0]-d[0],a[1]+t*u[1]-d[1]

def triangles(perms, tri=TRI):
    out={0:tri};q=[0]
    for i in q:
        t=out[i]
        for c,gen in enumerate(perms):
            j=gen[i]
            if i==j:continue
            s=tuple(reflect(p,t[(c+1)%3],t[(c+2)%3]) for p in t)
            if j in out:assert s==out[j]
            else:out[j]=s;q.append(j)
    return [out[i] for i in range(len(q))]

def segment_hit(a,b,c,d):
    if any(max(a[j],b[j])<min(c[j],d[j]) or max(c[j],d[j])<min(a[j],b[j]) for j in range(2)):
        return False
    return cross(a,b,c)*cross(a,b,d)<=0 and cross(c,d,a)*cross(c,d,b)<=0

def check(perms,reflex_count=3,tri=TRI):
    tris=triangles(perms,tri); sides=Counter()
    boundary_edges=len(tris)+2
    edges={}
    for i,t in enumerate(tris):
        orientation=1 if cross(*t)>0 else -1
        for c,g in enumerate(perms):
            a,b=t[(c+orientation)%3],t[(c-orientation)%3]
            sides[tuple(sorted([a,b]))]+=1
            if g[i]==i:
                assert a not in edges
                edges[a]=b
    for t,u in combinations(tris,2):
        def separates(t,u):
            for i in range(3):
                a,b=t[i],t[(i+1)%3]
                sign=cross(a,b,t[(i+2)%3])
                if all(cross(a,b,z)*sign<=0 for z in u):return True
            return False
        assert separates(t,u) or separates(u,t)
    assert Counter(sides.values())=={1:boundary_edges,2:len(tris)-1}
    assert all(sides[tuple(sorted([a,b]))]==1 for a,b in edges.items())
    x=next(iter(edges));ring=[x]
    while edges[x]!=ring[0]:
        x=edges[x]
        assert x not in ring
        ring.append(x)
    assert len(ring)==len(edges)==boundary_edges
    n=len(ring)
    for i,j in combinations(range(n),2):
        if (i-j)%n not in (1,n-1):
            assert not segment_hit(ring[i],ring[(i+1)%n],ring[j],ring[(j+1)%n])
    turns=[cross(ring[i-1],ring[i],ring[(i+1)%n]) for i in range(n)]
    assert all(turns)
    if reflex_count is not None:
        assert sum(v<0 for v in turns)==reflex_count
    # A bounded polygon has the same diameter as its finite vertex set.
    distances=sorted(dot(sub(a,b),sub(a,b)) for a,b in combinations(ring,2))
    return distances
def matrix_vertices(perms,tri=TRI):
    """Independently transport reference reflection matrices in homogeneous coordinates."""
    import sympy as sp
    vertices = [sp.Matrix([sp.Rational(x), sp.Rational(y)]) for x, y in tri]
    reflections = []
    for c in range(3):
        point = vertices[(c+1)%3]
        edge = vertices[(c+2)%3] - point
        normal = sp.Matrix([-edge[1], edge[0]])
        linear = sp.eye(2) - 2*normal*normal.T/normal.dot(normal)
        affine = linear.row_join(point-linear*point)
        reflections.append(affine.col_join(sp.Matrix([[0,0,1]])))
    charts = {0: sp.eye(3)}
    queue = [0]
    for i in queue:
        for c, perm in enumerate(perms):
            j = perm[i]
            if j == i:
                continue
            chart = charts[i] * reflections[c]
            if j in charts:
                assert chart == charts[j]
            else:
                charts[j] = chart
                queue.append(j)
    points = [chart * v.col_join(sp.Matrix([1])) for chart in charts.values() for v in vertices]
    return {tuple(p[:2]) for p in points}


def matrix_diameter(perms):
    return max((x-u)**2 + (y-v)**2
               for (x,y),(u,v) in combinations(matrix_vertices(perms),2))


if __name__=='__main__':
    p,q = [involutions(7,d) for d in (POINT,LINE)]
    x,y = check(p),check(q)
    assert x[-1] != y[-1]
    assert matrix_diameter(p) == x[-1] and matrix_diameter(q) == y[-1]
    print('squared diameters',x[-1],y[-1])
    j=next(i for i,(a,b) in enumerate(zip(x,y)) if a!=b)
    print('first unequal sorted squared corner distance (one-based)',j+1,x[j],y[j])
