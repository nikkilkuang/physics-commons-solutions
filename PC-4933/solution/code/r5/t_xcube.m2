load "r5_lib.m2"
n = value scriptCommandLine#1;
-- Z_n X-cube on links (x,y,z) of the cubic lattice, own sign convention: vertex terms in the planes perpendicular to x, y, z and the cube term
dx = 1-X; dy = 1-Y; dz = 1-Z;
sig = transpose matrix{{0,0,0, 0,dy,-dz}, {0,0,0, -dx,0,dz}, {0,0,0, dx,-dy,0}, {(1-y)*(1-z),(1-x)*(1-z),(1-x)*(1-y), 0,0,0}};
analyze("X-cube (own signs, all three vertex terms)", n, sig, {{{0,1,0},{0,0,1}},{{1,0,0},{0,0,1}},{{1,0,0},{0,1,0}}}, "xcube_n" | toString n);
