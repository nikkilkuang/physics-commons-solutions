load "r5_lib.m2"
n = value scriptCommandLine#1;
-- Z_n checkerboard: one qudit on every site of the cubic lattice; for every cube of one colour the product of X over its 8 corners and the product of
-- Z^{(-1)^(i+j+k)} over its corners (i,j,k).  (Two neighbouring cubes of the same colour share an edge, whose ends have opposite parity.)
-- translations: fcc lattice with basis g1 = (1,1,0), g2 = (0,1,1), g3 = (1,0,1), written x, y, z in the ring.  Sites: 0 = even, 1 = odd = even + (1,0,0).
-- (a,b,c) with a+b+c even = p g1 + q g2 + r g3:  p = (a+b-c)/2, q = (b+c-a)/2, r = (a+c-b)/2
fcc = w -> {(w#0+w#1-w#2)//2, (w#1+w#2-w#0)//2, (w#0+w#2-w#1)//2};
corner = flatten flatten apply(2, i -> apply(2, j -> apply(2, k -> {i,j,k})));
par = w -> (sum w) % 2;
col = sgn -> (  -- polynomial entries on the two sites
    ev := sum(select(corner, w -> par w == 0), w -> sgn(w) * mon fcc w);
    od := sum(select(corner, w -> par w == 1), w -> sgn(w) * mon fcc {w#0-1, w#1, w#2});
    {ev, od});
cx = col(w -> 1); cz = col(w -> (-1)^(sum w));
sig = transpose matrix{cx | {0,0}, {0,0} | cz};
-- planes perpendicular to x, y, z: translations inside the plane
X2 = fcc {2,0,0}; Y2 = fcc {0,2,0}; Z2 = fcc {0,0,2};
pl = {{Y2,Z2},{X2,Z2},{X2,Y2}};
analyze("checkerboard (own signs)", n, sig, pl, "checker_n" | toString n);
