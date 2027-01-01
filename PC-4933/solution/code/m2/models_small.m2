-- usage: M2 --script models_small.m2 n model
load "safe.m2"
n = value scriptCommandLine#1; which = scriptCommandLine#2;
R = laurent n;
use R;
ex = {1,0,0}; ey = {0,1,0}; ez = {0,0,1};
sq = pl -> apply(pl, v -> 2*v);

if which == "tc" then       -- layers of the 2d toric code in the xy planes
    reportCode("toric layers", n, transpose matrix{{0,0,-(1-Y),(1-X)},{(1-x),(1-y),0,0}}, {{ex,ey}});

if which == "aniso" then    -- arXiv:2412.14320, anisotropic model
    reportCode("anisotropic", n, transpose matrix{{0,0,-(1-z),(1-x)*(1-y)},{-(1-X)*(1-Y),-(1-Z),0,0}}, {{ey,ez},{ex,ez}});

if which == "xcube" then    -- arXiv:2412.14320, X-cube
    reportCode("X-cube", n, transpose matrix{
        {0,0,0, 0,-(1-y),(1-z)},
        {0,0,0, -(1-x),0,(1-z)},
        {-(1-Y)*(1-Z),-(1-Z)*(1-X),-(1-X)*(1-Y), 0,0,0}}, {{ey,ez},{ex,ez},{ex,ey}});

if which == "xcube4" then   -- arXiv:2412.14320, 4-planar X-cube
    reportCode("4-planar X-cube", n, transpose matrix{
        {0,0,0,0,0,0, 0,(1-y),-(1-z),y-z,0,0},
        {0,0,0,0,0,0, -(1-x),0,(1-z),0,z-x,0},
        {0,0,0,0,0,0, (1-x),-(1-y),0,0,0,x-y},
        {-1,-1,-1,-1,-1,-1, 0,0,0,0,0,0},
        {Y+Z,Z+X,X+Y,1+X,1+Y,1+Z, 0,0,0,0,0,0},
        {-Y*Z,-Z*X,-X*Y,-X,-Y,-Z, 0,0,0,0,0,0}}, {{ey,ez},{ex,ez},{ex,ey},{{1,-1,0},{0,1,-1}}});

-- models on the lattice T = <xy, yz, zx>; now x,y,z in the ring stand for the generators xy, yz, zx
xx = {1,-1,1}; yy = {1,1,-1}; zz = {-1,1,1};        -- x^2, y^2, z^2
xy = {1,0,0}; yz = {0,1,0}; zx = {0,0,1};
m = v -> mono(R, v);
if which == "checker" then (
    tau = 1 + m xy + m yz + m zx; tb = 1 + m(-xy) + m(-yz) + m(-zx);
    reportCode("checkerboard", n, transpose matrix{{0,0,tb,tau},{-tb,tau,0,0}}, {{yy,zz},{xx,zz},{xx,yy}}));

if which == "fcc" then (    -- one CSS sector of the four color cube model: R/(sigma_x, sigma_y)
    sx = (1 - m xx)*(1 + m yz)*(1 - m(xy - zx));    -- (1-x^2)(1+yz)(1-y/z)
    sy = (1 - m yy)*(1 + m zx)*(1 - m(yz - xy));    -- (1-y^2)(1+zx)(1-z/x)
    sz = (1 - m zz)*(1 + m xy)*(1 - m(zx - yz));    -- (1-z^2)(1+xy)(1-x/y)
    rel = map(R^1, R^2, {{sx, sy}});
    << "sigma_z in (sigma_x, sigma_y): " << inside(matrix{{sz}}, rel) << endl;
    t0 = cpuTime();
    planes = {{yy,zz},{xx,zz},{xx,yy}, sq {yz-xy, zx-xy}, sq {xy-zx, xx+yz}, sq {yz-xy, yy+zx}, sq {zx-yz, zz+xy}};
    reportRel("FCC sector", n, rel, planes, t0, "-"));

ch = {{xy,yz},{xy,xy-zx},{zx-yz,yz},{zx-yz,xy-zx}};  -- <xy,yz>, <xy,y/z>, <x/y,yz>, <x/y,y/z>
if which == "chamonB" then (  -- Z_n Chamon-type code, one generator (a,b), a = x(x+1/x-y-1/y), b = x(y+1/y-z-1/z)
    a = m xx + 1 - m xy - m(zx-yz); b = m xy + m(zx-yz) - m zx - m(xy-yz);
    reportCode("Chamon (sym)", n, transpose matrix{{a,b}}, ch));
if which == "chamonA" then (  -- a = x(x-1/x+y-1/y), b = x(y-1/y+z-1/z)
    a = m xx - 1 + m xy - m(zx-yz); b = m xy - m(zx-yz) + m zx - m(xy-yz);
    reportCode("Chamon (antisym)", n, transpose matrix{{a,b}}, apply(ch, sq)));
