# Herbrich's crossing (arXiv:1111.6789, Def. 24 and Sec. 5.2) applied to the ordinary (permutation) form of the
# seven-tile BCDS pair 7_1 (generators as in solution/benchmark.py, 0-based there, 1-based here).
# Checks: the four crossings PxP, PxL, LxL, LxP are transitive 49-point actions of one labeled group on 9 involutions,
# with equal permutation characters, pairwise non-isomorphic as labeled G-sets.
P := [ (1,2)(3,6), (1,3)(5,4), (1,5)(2,7) ];;
L := [ (1,5)(3,4), (1,2)(5,7), (1,3)(2,6) ];;
idx := function(x, y) return (x-1)*7 + y; end;;
cross := function(X, Y)
  local gens, i, j, img, x, y;
  gens := [];
  for i in [1..3] do for j in [1..3] do
    img := [];
    for x in [1..7] do for y in [1..7] do
      img[idx(x,y)] := idx(x^X[i], y^Y[j]);
    od; od;
    Add(gens, PermList(img));
  od; od;
  return gens;
end;;
acts := [ cross(P,P), cross(P,L), cross(L,L), cross(L,P) ];;
G := Group(acts[1]);;
Print("order ", Size(G), " transitive ", List(acts, a -> IsTransitive(Group(a), [1..49])), "\n");
Print("involutions ", ForAll(Concatenation(acts), g -> Order(g) = 2), "\n");
homs := List(acts, a -> GroupHomomorphismByImages(G, Group(a), acts[1], a));;
Print("isomorphisms ", List(homs, h -> h <> fail and IsBijective(h)), "\n");
cls := List(ConjugacyClasses(G), Representative);;
chars := List(homs, h -> List(cls, g -> 49 - NrMovedPoints(Image(h, g))));;
Print("equal characters ", ForAll(chars, c -> c = chars[1]), "\n");
stabs := List(homs, h -> PreImage(h, Stabilizer(Image(h), 1)));;
Print("stabilizer orders ", List(stabs, Size), "\n");
Print("pairwise conjugate stabilizers ", List(Combinations([1..4], 2), p -> IsConjugate(G, stabs[p[1]], stabs[p[2]])), "\n");
QUIT;
