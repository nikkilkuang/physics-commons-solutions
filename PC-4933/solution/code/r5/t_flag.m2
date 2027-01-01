load "r5_lib.m2"
-- Four of the 49 cases called "not planon-modular": the CSS code with one X-type and one Z-type generator per cell on two qudits, S_X = R_n/(a,b), S_Z = R_n/(abar,bbar).
-- The planon planes and T_a were worked out by hand from the factors; T_a is the subgroup that really fixes the planons (smaller than the one used by gen_random.py).
which' = scriptCommandLine#1;
m = v -> mon v;
data = hashTable {
  "A_4_1_48" => (4, (1-m{1,0,1})*(1-m{1,0,0})*(1-m{0,1,0}), 1-m{1,1,1}, {{{0,4,0},{1,1,1}}, {{1,0,0},{0,1,1}}}),
  "A_6_1_33" => (6, (1-m{0,1,0})*(1-m{1,1,1})*(1-m{0,2,0}), 1-m{1,2,0}, {{{0,12,0},{1,2,0}}, {{1,1,1},{1,2,0}}}),
  "A_9_1_37" => (9, (1-m{1,2,0})*(1-m{1,-2,0})*(1-m{0,0,1}), 1-m{1,-1,0}, {{{0,27,0},{1,-1,0}}, {{0,0,1},{1,-1,0}}}),
  "A_4_1_16" => (4, (1-m{1,-1,0})*(1-m{2,-2,0})*(1-m{1,-2,0}), 1-m{0,0,1}, {{{8,-8,0},{0,0,1}}, {{1,-2,0},{0,0,1}}})};
(n, a, b, planes) = data#which';
sig = matrix{{bar a, 0}, {bar b, 0}, {0, -b}, {0, a}};
analyze(which' | " as a CSS code", n, sig, planes, "flag_" | which');
