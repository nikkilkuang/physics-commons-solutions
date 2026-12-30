"""List all quotations in a markdown file with line numbers.
Usage: python -I list_quotes.py <file> [first-line] [last-line]"""
import re
import sys

path = sys.argv[1]
lo = int(sys.argv[2]) if len(sys.argv) > 2 else 1
hi = int(sys.argv[3]) if len(sys.argv) > 3 else 10**9
with open(path, encoding='utf-8') as fh:
    lines = fh.read().split('\n')
for i, line in enumerate(lines, 1):
    if not lo <= i <= hi:
        continue
    for mt in re.finditer(r'"([^"]{3,900})"|“([^”]{3,900})”', line):
        print(f'{i}: {mt.group(1) or mt.group(2)}')
