load "r5_lib.m2"
-- Chamon-type Z_n codes, written from the geometry: qudits on the odd sites of the cubic lattice, one generator on every even site, acting on the 6 neighbours +-x, +-y, +-z.
-- X-exponents (x,-x,y,-y) and Z-exponents (y,-y,z,-z):  sym: a = x+1/x-y-1/y, b = y+1/y-z-1/z ;  antisym: a = x-1/x+y-1/y, b = y-1/y+z-1/z
n = value scriptCommandLine#1; kind = scriptCommandLine#2;
fcc = w -> {(w#0+w#1-w#2)//2, (w#1+w#2-w#0)//2, (w#0+w#2-w#1)//2};
nb = w -> mon fcc {w#0-1, w#1, w#2};
s = if kind == "sym" then 1 else -1; t = if kind == "sym" then -1 else 1;
a = nb{1,0,0} + s*nb{-1,0,0} + t*(nb{0,1,0} + s*nb{0,-1,0});
b = nb{0,1,0} + s*nb{0,-1,0} + t*(nb{0,0,1} + s*nb{0,0,-1});
sig = matrix{{a},{b}}; c = if kind == "sym" then 1 else 2;
v = w -> c * fcc w;
pl = {{v{1,-1,0}, v{0,1,-1}}, {v{1,-1,0}, v{0,1,1}}, {v{1,1,0}, v{0,1,-1}}, {v{1,1,0}, v{0,1,1}}};
analyze("Chamon-type (" | kind | ")", n, sig, pl, "chamon_" | kind | "_n" | toString n);
