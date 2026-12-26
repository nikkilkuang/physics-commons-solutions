# Written by the drafting agent (Claude), not by the solver or the review agent.
# check_identities.py prints its results and asserts nothing. This script reads that output and fails unless every
# printed identity holds: the symbolic lines are True/ok, the collar residual is below 1e-20, the two sides of each
# gamma identity agree to 1e-10 relatively, and the (R56) constants satisfy the bounds used in the text.
# Usage: python check_identities_expect.py output.txt
import re, sys

s = open(sys.argv[1]).read()
bad = []
need = ["k''' = k' : ok"] + ['%s, s=%d: True' % (a, v) for v in (1, -1)
                             for a in ('R2 conversion', "J' = variation", '4kJ = |v|^2 - C|u|^2')]
for n in need:
    if n.replace('R2 conversion, ', 'R2 conversion ') not in s:
        bad.append('missing or false: ' + n)
if 'False' in s:
    bad.append('a symbolic identity printed False')
m = re.search(r'collar formula: (\S+)', s)
if not m or abs(float(m.group(1).replace('0.e', '0e'))) > 1e-20:
    bad.append('collar formula')
g = re.findall(r'gamma ratio .*?: (\S+) vs (\S+)', s)
if len(g) != 8 or any(abs(float(a) - float(b)) > 1e-10 * abs(float(b)) for a, b in g):
    bad.append('gamma ratio')
g = re.findall(r'gamma modulus: (\S+) (\S+) (\S+)', s)
if len(g) != 2 or any(abs(float(a) - float(c)) > 1e-10 * float(c) or abs(float(b) - float(c)) > 1e-10 * float(c) for a, b, c in g):
    bad.append('gamma modulus')
m = re.search(r'min kappa (\S+) .*?max 4\|p\'\|/kappa\^2 (\S+) .*?max p/kappa (\S+) .*?max\|Omega\'\| (\S+)', s)
if not m or not (float(m.group(1)) > 4 and float(m.group(2)) <= 1 and float(m.group(3)) < 21 / 20 and float(m.group(4)) <= 1 / 4):
    bad.append('(R56) constants')
m = re.search(r'int p\^-2 dy = (\S+)', s)
if not m or not float(m.group(1)) <= 1 / 4:
    bad.append('(R56) integral')
print('independent identity checks: ' + ('all printed identities hold' if not bad else 'FAILED: ' + '; '.join(bad)))
sys.exit(1 if bad else 0)
