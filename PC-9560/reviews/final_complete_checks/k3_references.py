#!/usr/bin/env python3
"""k3: do the files, equation numbers and section numbers cited in the documents exist?"""
import re, os
R = ""
docs = {n: open(R+n, encoding="utf-8").read() for n in
        ("solution/solution.md", "README.md", "solution/novelty.md", "status.json")}
bad = 0
for name, txt in docs.items():
    paths = set(re.findall(r"(?:\.\./)?(?:solution/)?(?:reviews|checks|scratch|solution|sources)/[A-Za-z0-9_./\-]+", txt))
    paths |= set(re.findall(r"\breview_[a-z0-9_]+\.md", txt))
    for p in sorted(paths):
        q = p.rstrip(".")
        cand = [R+q, R+"solution/"+q, R+"reviews/"+q, os.path.normpath(R+"solution/"+q)]
        if not any(os.path.exists(c) for c in cand):
            print("MISSING", name, p); bad += 1
    print(f"{name}: {len(paths)} paths tested")
s = docs["solution/solution.md"]
# equation tags: definition = tag at the start of an indented line or at the end of a line; use = any "(n.m)"
tags = set(re.findall(r"\((\d\.\d+[a-z]?)\)", s)) | set(re.findall(r"\((A\.\d+)\)", s))
defs = set(re.findall(r"^\s{3,}\((\d\.\d+|A\.\d+)\)\s", s, re.M)) | set(re.findall(r"\((\d\.\d+)\)\s*$", s, re.M))
print("equation numbers used but not defined:", sorted(tags-defs))
print("equation numbers defined but used only once:", sorted(t for t in defs if len(re.findall(r"\("+re.escape(t)+r"\)", s)) == 1))
heads = set(re.findall(r"^#+ (?:Appendix )?([0-9A]+(?:\.\d+)?)[. ]", s, re.M))
print("sections:", sorted(heads))
uses = set(re.findall(r"Section (\d(?:\.\d)?)", s+docs["README.md"]+docs["solution/novelty.md"]+docs["status.json"]))
print("cited sections without heading:", sorted(u for u in uses if u not in heads))
thms = set(re.findall(r"\*\*(?:Theorem|Proposition|Lemma|Corollary) (\d\.\d)", s))
cited = set(re.findall(r"(?:Theorem|Theorems|Proposition|Prop\.|Lemma|Corollary) (\d\.\d)\b", s))
print("numbered statements:", sorted(thms)); print("cited, not among them (must be external):", sorted(cited-thms))
for t in sorted(cited-thms):
    for m in re.finditer(r"(?:Theorem|Theorems|Proposition|Prop\.|Lemma|Corollary) "+re.escape(t)+r"\b", s):
        ln = s.count("\n", 0, m.start())+1
        print("   l.", ln, "...", s[max(0, m.start()-60):m.end()+10].replace("\n", " "))
print("missing files:", bad)
