"""Compare each output in <out> with the stored output of the same name in <expected>, with printed run times masked.

  python3 compare.py out expected

Prints one line per file: 'identical', 'identical up to run times', or the number of differing lines and the first
ones. Exit status 0 always: the comparison is informational (see run.sh).
"""
import os, re, sys

TIME = re.compile(r'\(\d+(\.\d+)?\s?s\)|\b\d+(\.\d+)?\s?s\b(?=\)|$|,)|\b\d+(\.\d+)?\s?(sec|seconds)\b')


def mask(s):
    return [TIME.sub('<t>', l) for l in s.splitlines()]


out, exp = sys.argv[1], sys.argv[2]
same = 0
names = sorted(os.listdir(exp))
for f in names:
    a = open(os.path.join(out, f), encoding='utf-8', errors='replace').read() if os.path.exists(os.path.join(out, f)) else None
    b = open(os.path.join(exp, f), encoding='utf-8', errors='replace').read()
    if a is None:
        print(f'{f}: missing in {out}/')
        continue
    if a == b:
        print(f'{f}: identical'); same += 1
        continue
    A, B = mask(a), mask(b)
    if A == B:
        print(f'{f}: identical up to run times'); same += 1
        continue
    diff = [(i + 1, x, y) for i, (x, y) in enumerate(zip(A, B)) if x != y]
    if len(A) != len(B):
        diff.append((min(len(A), len(B)) + 1, f'<{len(A)} lines>', f'<{len(B)} lines>'))
    print(f'{f}: {len(diff)} line(s) differ')
    for i, x, y in diff[:3]:
        print(f'    line {i}: now      {x[:150]}')
        print(f'    line {i}: stored   {y[:150]}')
print(f'{same} of {len(names)} outputs agree with the stored ones (up to run times)')
