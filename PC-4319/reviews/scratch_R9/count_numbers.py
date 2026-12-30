"""Count printed section / theorem numbers from LaTeX (no PDF available).
Usage: python -I count_numbers.py <file.tex> <env,env,...> <label-regex> [reset-by-section=1] [reset-by-subsection=0]
Assumes that all listed environments share one counter."""
import re
import sys

path, envs, labre = sys.argv[1], sys.argv[2].split(','), re.compile(sys.argv[3])
by_section = (sys.argv[4] if len(sys.argv) > 4 else '1') == '1'
by_sub = (sys.argv[5] if len(sys.argv) > 5 else '0') == '1'
with open(path, encoding='utf-8', errors='replace') as fh:
    lines = fh.read().split('\n')
sec = sub = thm = 0
appendix = False
body = False
last = None
titles = []
for i, raw in enumerate(lines, 1):
    line = re.sub(r'(?<!\\)%.*', '', raw)
    if '\\begin{document}' in line:
        body = True
    if not body:
        continue
    if re.search(r'\\appendix\b', line):
        appendix, sec = True, 0
    for mt in re.finditer(r'\\(section|subsection)\s*(\*?)\s*(?:\[[^\]]*\])?\{|\\begin\{(\w+\*?)\}|\\label\{([^}]*)\}', line):
        if mt.group(1):
            if mt.group(2):
                continue
            if mt.group(1) == 'section':
                sec += 1
                sub = 0
                if by_section:
                    thm = 0
                titles.append((i, sec, 0, line[mt.start():][:110]))
            else:
                sub += 1
                if by_sub:
                    thm = 0
                titles.append((i, sec, sub, line[mt.start():][:110]))
        elif mt.group(3):
            if mt.group(3) in envs:
                thm += 1
                last = (mt.group(3), thm)
        elif mt.group(4) and labre.search(mt.group(4)):
            s = chr(64 + sec) if appendix else str(sec)
            num = (f'{s}.' if by_section else '') + (f'{sub}.' if by_sub else '') + str(last[1] if last else '?')
            print(f'l.{i} label={mt.group(4)} env={last[0] if last else None} number={num} (section {s}, subsection {sub})')
if len(sys.argv) > 6:
    for t in titles:
        print(t)
