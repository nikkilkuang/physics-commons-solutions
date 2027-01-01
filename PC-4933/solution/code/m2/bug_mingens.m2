-- Macaulay2 1.26.11: mingens and trim over rings built as ZZ[..]/(n, ..) (both examples found by reviewer R2).
print toString version#"VERSION";
-- 1. n = 4: im A must be contained in im(mingens A)
R = ZZ[x,X,y,Y,z,Z, MonomialOrder=>GRevLex]/(4, x*X-1, y*Y-1, z*Z-1);
A = matrix {{X, -X*Y, X*Y, 2*x*z+2*X*z}, {X*Y, 0, 2*X*Y-X-1, 0}}; A = map(R^2, , entries A);
B = map(R^2, , entries mingens image A);
print("n=4: im(mingens) in im A: " | toString(B % A == 0) | ",  im A in im(mingens): " | toString(A % B == 0));
-- 2. prime n: I = (x z + 1/x, x z + x) contains x - 1/x and has codimension 2, but trim returns one generator
for n in {2, 3, 5, 9} do (
    R = ZZ[x,X,y,Y,z,Z, MonomialOrder=>GRevLex]/(n, x*X-1, y*Y-1, z*Z-1);
    I = ideal(x*z + X, x*z + x); J = ideal gens trim I;
    print("n=" | n | ": generators of trim I: " | numgens J | ",  I in trim I: " | toString((gens I) % J == 0)));
-- 3. the same over a genuine field ring (ZZ/3)[..]: correct
R = (ZZ/3)[x,X,y,Y,z,Z]/(x*X-1, y*Y-1, z*Z-1); I = ideal(x*z + X, x*z + x); J = ideal gens trim I;
print("(ZZ/3)[..]: generators of trim I: " | numgens J | ",  I in trim I: " | toString((gens I) % J == 0));
