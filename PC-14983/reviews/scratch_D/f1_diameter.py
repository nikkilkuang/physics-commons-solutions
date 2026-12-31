# Prop. 3 (2): is the diameter of the limit triangle a smooth function of alpha?
# In the coordinates (x,y) of the text the three lines at p have slopes -c_i d (1+O(d)).
# Sides of the triangle: which one is the longest, and by what factor?
import random, math
random.seed(5)
def sides(m,h):
    # lines y = m_i x + h_i ; vertices i^j ; side on line k joins the two vertices on line k
    V={}
    for i in range(3):
        for j in range(i+1,3):
            x=(h[j]-h[i])/(m[i]-m[j]); V[(i,j)]=(x,m[i]*x+h[i])
    def d(a,b): return math.dist(V[a],V[b])
    return [d((0,1),(0,2)), d((0,1),(1,2)), d((0,2),(1,2))]
for dd in (1.0,0.1,0.01):
    cnt=[0,0,0]; worst=9e9
    for _ in range(20000):
        c=sorted(random.uniform(-3,3) for _ in range(3))
        if min(c[1]-c[0],c[2]-c[1])<0.05: continue
        s=sides([-ci*dd for ci in c],[random.uniform(-1,1) for _ in range(3)])
        k=max(range(3),key=lambda i:s[i]); cnt[k]+=1
        o=sorted(s); worst=min(worst,o[2]/o[1])
    print("d=",dd,"longest side on line 1/2/3:",cnt,"min ratio longest/second:",round(worst,5))
