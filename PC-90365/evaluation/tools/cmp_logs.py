"""Compare the loss lines of two train_log.txt files (time stamps removed). Usage: python3 -I cmp_logs.py mine agent"""
import re
import sys

strip = lambda l: re.sub(r" \(\d+s\)", "", l.rstrip("\n"))
a = [strip(l) for l in open(sys.argv[1]) if l.startswith(("  step", "member", "student", "  teacher"))]
b = [strip(l) for l in open(sys.argv[2]) if l.startswith(("  step", "member", "student", "  teacher"))]
n = len(a)
same = sum(x == y for x, y in zip(a, b[:n]))
print(f"{n} loss/progress lines in mine, {len(b)} in the agent's; identical: {same}/{n}")
for x, y in zip(a, b[:n]):
    if x != y:
        print("first difference:\n  mine : " + x + "\n  agent: " + y)
        break
