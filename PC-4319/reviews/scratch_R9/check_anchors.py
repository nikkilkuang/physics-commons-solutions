"""The phrases which the report asks to replace or to extend must occur exactly once in the line it names."""
import re
F={k:open(''+k,encoding='utf-8').read().split('\n') for k in ('solution/solution.md','README.md','solution/novelty.md')}
A=[('solution/novelty.md',93,93,'**Possible conflicts with nonexistence or rigidity theorems (none).**'),
('solution/novelty.md',95,95,'- Huang-Li-Li-Zhu'),
('solution/novelty.md',108,110,'they assume nonnegative Ricci or sectional curvature'),
('solution/solution.md',519,519,r'do not apply to static solutions with $\Lambda>0$.'),
('solution/solution.md',642,642,'Not opened'),
('README.md',56,56,'No conflict.'),
('solution/solution.md',503,503,'The odd modes are part of'),
('solution/solution.md',503,503,'that are needed here.'),
('solution/solution.md',515,515,'the proof of Proposition 4.6 without axial symmetry'),
('README.md',39,41,'the facts behind it are known in physics, see Section 12, the complete proof in the gauge used here is added'),
('README.md',47,47,'without axial symmetry'),
('README.md',139,141,'Read after the proof was written; not used in it.'),
('solution/novelty.md',61,65,'- Kernel on Schwarzschild (Proposition 4.6)'),
('solution/novelty.md',73,73,'and Chen-Teo spaces.'),
('solution/solution.md',513,513,'as in Section 9.'),
('solution/solution.md',496,496,'same splitting into $J_1,J_2,J_3$'),
('solution/solution.md',188,188,'proof of Proposition 5.10(b)]'),
('solution/solution.md',488,488,'the even cases follow the computation there'),
('solution/solution.md',378,378,'and [LR2, Proposition 7.10], where a reflection leaves one parameter and the intermediate value theorem is used as here'),
('solution/solution.md',513,513,'A reflection leaves one unknown there, and its zero is found by the intermediate value theorem, as in Section 9.'),
('solution/solution.md',513,513,'[LR1, Proposition 3.5].'),
('solution/solution.md',519,519,'and mention $N>2$ as a possible extension'),
('solution/solution.md',507,507,'it does not speak about the Platonic solids or about Killing fields'),
('README.md',41,41,'the Platonic solids'),
('README.md',167,168,'Dias et al. mention central configurations of more than two black holes'),
('README.md',167,167,'McCormick remarks that regular polygons should work'),
('solution/novelty.md',80,80,'do not lie on a regular polyhedron'),
('solution/solution.md',507,507,'The case of polygons was suggested in [McC, Remark 5.18]:'),
('solution/solution.md',5,5,'remarks, without proof, that polygons should work too'),
('README.md',34,35,'and remarks, without proof, that equal holes at the vertices of a regular polygon of suitable size should work'),
('solution/novelty.md',46,46,'says: "placing'),
('solution/solution.md',312,312,'three translations per hole'),
('solution/solution.md',502,502,'the intermediate value theorem is enough to find its zero'),
('solution/novelty.md',104,105,'area of the cosmological horizon tends to 4 pi.'),
('solution/solution.md',511,511,'[LR2] uses a Green tensor.'),
('solution/solution.md',204,204,'are as in [McC, Section 5.2], where other coordinates are used'),
('solution/solution.md',511,511,'is explicit too, and in the same coordinates:'),
('solution/solution.md',5,5,'for two small holes on a line with axial symmetry'),
('solution/solution.md',509,509,'(citation marks omitted)'),
('README.md',44,44,'used the same scheme before'),
('solution/solution.md',509,509,'all tensors there are invariant under the rotations about the axis'),
('solution/solution.md',472,472,'The even ones are those of [McC, Appendix C]'),
('README.md',51,51,'Known solutions with three or more horizons'),
('solution/solution.md',36,36,'black-hole horizons in the usual sense')]
bad=0
for f,a,b,s in A:
    t=re.sub(r'\s+',' ',' '.join(F[f][a-1:b])); whole=re.sub(r'\s+',' ',' '.join(F[f]))
    n,m=t.count(s),whole.count(s)
    if n!=1: bad+=1
    print('ok ' if n==1 else 'BAD',f'{f}:{a}-{b}',f'in range {n}, in file {m}','|',s[:90])
print('bad:',bad)
