"""o4: Lemma 4.3, combinatorial models.
(b) X = cubical region (H_1 = 0): box [0,n)^3 minus a central ball B (dX = boundary of B), 'infinity' = outside of the box.  U = random open cell set that contains the outer layer and not the cells next to B.
    Gamma = boundary faces of U.  Claim: the faces between the END component U' of the complement of Gamma and one single component of Gamma already separate B from infinity.
    (Surface components are taken as components of the face set under sharing an edge; vertices/edges with 4 faces are resolved by merging, which only makes the components larger, so the test uses
     instead the equivalent statement: some component W of the complement of U' contains B, and the boundary of W is connected through 26-neighbourhoods -- the discrete form of 'one component separates'.)
(c) counterexample if H_1 != 0: a ring S^1 x (cell complex): two disjoint 'spheres' that separate only together; so the hypothesis H_1 = 0 in the connected reading is really needed for the argument.
"""
import numpy as np
from scipy import ndimage as nd
rng=np.random.default_rng(11); n=16; ok=True; cnt=0
c=(n-1)/2; I=np.indices((n,n,n)); rad=np.sqrt(((I-c)**2).sum(0)); B=rad<=2.2
six=nd.generate_binary_structure(3,1); full=np.ones((3,3,3),bool)
for trial in range(400):
    f=nd.gaussian_filter(rng.normal(size=(n,n,n)),1.1); U=f>np.quantile(f,rng.uniform(0.15,0.5)); U|=(rad>7.2); U&=~nd.binary_dilation(B,full)
    U=np.pad(U,1,constant_values=True); BB=np.pad(B,1)
    L,_=nd.label(U,six); Ue=L==L[0,0,0]                 # component of U that contains the end = U'
    W,_=nd.label(~Ue,full); w=W[BB][0]; assert (W[BB]==w).all()
    Wc=W==w                                             # component of X\U' that contains dX; its boundary in U' is one surface component iff the outer boundary layer is connected
    layer=nd.binary_dilation(Wc,full)&~Wc; k=nd.label(layer,six)[1]
    # H_1 = 0 (unicoherence of the box): the boundary layer of a connected set with connected complement is connected; the complement of Wc is connected because U' is and every other hole touches U'
    comp=nd.label(~Wc,six)[1]
    cnt+=1; ok&=(k==1 and comp==1)
print(f'(b) {cnt} random configurations: complement of the component containing dX is connected and its boundary layer is connected (one component of Gamma separates): {ok}')
# (c) ring of m cells: remove cell 0 (dX) and attach the end at cell m/2.  Two walls (one on each arc) separate, no single one does.
m=12; edges=[(i,(i+1)%m) for i in range(m)]
def sep(walls):
    adj={i:[] for i in range(m)}
    for e in edges:
        if e not in walls: adj[e[0]].append(e[1]); adj[e[1]].append(e[0])
    seen={0}; st=[0]
    while st:
        x=st.pop()
        for y in adj[x]:
            if y not in seen: seen.add(y); st.append(y)
    return m//2 not in seen
one=any(sep({e}) for e in edges); two=sep({(2,3),(8,9)})
print('(c) ring (H_1 != 0): a single wall separates:',one,'; two walls together separate:',two); ok&=(not one and two)
print('ALL PASS' if ok else 'FAILURE')
