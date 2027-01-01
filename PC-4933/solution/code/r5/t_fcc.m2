load "r5_lib.m2"
n = value scriptCommandLine#1;
-- four color cube model of arXiv:2412.14320 (sigma_mu = (1-mu^2)(1+nu rho)(1-nu/rho)); lattice T = <xy, yz, zx> = <g1,g2,g3>
xx = {1,-1,1}; yy = {1,1,-1}; zz = {-1,1,1}; xy = {1,0,0}; yz = {0,1,0}; zx = {0,0,1};
sx = (1 - mon xx)*(1 + mon yz)*(1 - mon(xy - zx)); sy = (1 - mon yy)*(1 + mon zx)*(1 - mon(yz - xy));
sig = transpose matrix{{sx, sy, 0, 0}, {0, 0, -(bar sy), bar sx}};
two = L -> apply(L, v -> 2*v);
pl = {{yy,zz},{xx,zz},{xx,yy}, two{zx-yz, xy-zx}, two{xy, zx}, two{xy, yz}, two{yz, zx}};
analyze("FCC, both sectors", n, sig, pl, "fcc_n" | toString n);
