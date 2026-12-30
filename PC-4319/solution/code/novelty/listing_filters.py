"""Local filters for the complete arXiv listings made by arxiv_listing.py. Prints the number of papers, the titles selected by any
filter and those that are in the listing given after --all (all titles of that listing are printed).
Usage: python3 -I listing_filters.py listing0.tsv [listing1.tsv ...] [--all listingN.tsv] [--titles]"""
import re, sys
args = [a for a in sys.argv[1:] if a.endswith('.tsv')]; full = sys.argv[sys.argv.index('--all') + 1] if '--all' in sys.argv else None
A = lambda p: re.compile(p, re.I)
def both(*ps):
    c = [A(p) for p in ps]
    return lambda t: all(x.search(t) for x in c)
F = {
 'static, Lambda > 0': both(r'\bstatic', r'de sitter|cosmological constant|\\?lambda\s*>\s*0|positive scalar', r'vacuum|einstein metric|triple|potential|uniqueness|existence|classif|construct|binar|multi|several|many'),
 'several holes': both(r'multi-?\s?(ple)?[- ]?black|multiple (black hole|horizon)|several (black hole|horizon)|many (small )?black|black binar|n black holes|two black holes|three black holes|multi-?horizon|multi-?center|multi-?centre|central configuration|disconnected horizon|horizon components|array of black|black hole latt', r'static|stationary|equilibrium|balanc|vacuum'),
 'gluing of Einstein metrics': both(r'einstein', r'gluing|glue|desingulari|bubbl|perturbation method|lyapunov|collapsing', r'metric'),
 'discrete symmetry': both(r'polygon|platonic|polyhedr|dihedral|icosahedr|tetrahedr|non-?axisymmetr|without (axial|rotational|any) symm|no axial|no killing|finite isometry|discrete symmetr', r'black hole|einstein|static|horizon'),
 'static spaces': both(r'\bstatic (vacuum|space|manifold|metric|triple|potential|system|solution|einstein|black)|vacuum static|static, vacuum|electrostatic (system|space|manifold)|substatic|sub-static'),
 'Einstein manifolds': both(r'einstein (metric|manifold|4-|four)', r'four|s\^4|s\^\{4\}|4-|sphere|positive|compact|closed|instanton'),
 'instantons, Killing fields': both(r'gravitational instanton|ricci-flat|killing (horizon|field|vector)|warped product einstein|quasi-einstein|besse|critical point equation|miao-?tam|v-static'),
 'cosmological horizon': both(r'cosmological horizon|kottler|nariai|schwarzschild[-\s\\]*(anti[-\s]*)?de[-\s~]*sitter'),
 'equilibrium': both(r'equilibri|configuration|balance|balancing', r'black holes|horizons', r'exact|vacuum|existence|construct|solution'),
 'gluing, obstruction': both(r'lyapunov[-\s]*schmidt|gluing|glueing|obstruction', r'black hole|static|einstein|horizon|initial data'),
 'isometry group': both(r'isometry group|symmetry group', r'black hole|static|einstein metric|horizon')}
rows, last = {}, set()
for a in dict.fromkeys(args):
    for l in open(a, encoding='utf-8'):
        v = l.rstrip('\n').split('\t'); rows[v[0].split('v')[0]] = v
        if a == full: last.add(v[0].split('v')[0])
hit = {}
for k, f in F.items():
    h = [i for i, v in rows.items() if f(v[2] + ' ' + v[4])]; print(f'{k:28s}{len(h):5d}')
    for i in h: hit.setdefault(i, k)
print('papers', len(rows), '| dates', min(v[1] for v in rows.values()), 'to', max(v[1] for v in rows.values()), '| selected by a filter', len(hit), '| selected or in the full-title listing', len(set(hit) | last))
if '--titles' in sys.argv:
    for i in sorted(set(hit) | last): print(i, '|', rows[i][2][:150], '|', rows[i][3][:40])
