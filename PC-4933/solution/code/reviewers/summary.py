# summary.py DIR : totals over the outputs of run.sh
import sys, re, os
d = sys.argv[1]; names = [l.split('|')[0] for l in open(os.path.join(d, 'jobs.txt'))]; txt = {n: open(os.path.join(d, n + '.txt')).read() for n in names}
bad = [n for n in names if not txt[n].rstrip().endswith('exit 0') or re.search(r'FAIL|Traceback|AssertionError', txt[n])]
num = lambda pat, pre: sum(int(x) for n in names if n.startswith(pre) for x in re.findall(pat, txt[n]))
print('jobs', len(names), ', with an error, a failed test or a time limit:', bad)
print('R8: abstract p-theories, Lemma 11 and Theorem B(1),(2):', num(r'^cases (\d+)', 'r8_abs_'), '; formula (8.3) and Theorem B(3):', num(r'^cases (\d+)', 'r8_phi_'))
one = [t for n, t in txt.items() if n.startswith('r8_onegen_')]
print('R8: W_1 = W_1^perp and C = W_1 for random one-generator codes:', num(r'^codes (\d+)', 'r8_onegen_'), 'codes, exceptions', sum(int(re.search(r'EXCEPTIONS (\d+)', t).group(1)) for t in one))
c = {k: sum(len(re.findall('(?m)^' + k, txt[n])) for n in names if n.startswith('r8_prop12_')) for k in ('PASS', 'FAIL', 'SLOW')}
print('R8: construction of Proposition 12 for random one-generator codes: passed', c['PASS'], ', failed', c['FAIL'], ', abandoned after 25 s', c['SLOW'])
phi = [n for n in names if n.startswith('r9_phi_')]; good = [n for n in phi if re.search(r'(?m)(^|\s)True\s*$', txt[n].replace('exit 0', '').rstrip()) and 'Phi(x)(gp) = (6.1) True' in txt[n]]
print('R9: Proposition 12:', len(phi), 'cases, passed', len(good), '; nonzero values of (6.1) compared', num(r'\((\d+) nonzero', 'r9_phi_'))
dl = [n for n in names if n.startswith('r9_delta_')]; print('R9: W_1 = W_1^perp from (6.1) and (8.2):', sum(txt[n].count('delta_a alternating True') for n in dl), 'codes, all tests true in', sum(bool(re.search(r'(?m)^True$', txt[n])) for n in dl), 'of', len(dl), 'files')
print('R9: negative controls (the word False = error detected):'); print('\n'.join('   ' + l[:230] for l in txt['r9_controls'].splitlines() if not l.startswith('exit')))
