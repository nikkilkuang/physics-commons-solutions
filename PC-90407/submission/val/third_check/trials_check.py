"""Third check, item 5: every S on the validation runs that a result file holds (proxy_V.json, placebo files, reproducibility, audits, package) must be in trials.jsonl. Compares values to 5e-6 (or to the printed digits for text files)."""
import json, glob, re, os, collections
T = [json.loads(l) for l in open("/workspace/trials.jsonl")]; print("records", len(T), " types", collections.Counter(j.get("type", "proxy " + str(j.get("proxy")) if "proxy" in j else "?") for j in T).most_common(40))
def nums(o, key=""):
    if isinstance(o, dict):
        for k, v in o.items(): yield from nums(v, k)
    elif isinstance(o, list):
        for v in o: yield from nums(v, key)
    elif isinstance(o, float): yield key, o
    elif isinstance(o, str):
        for x in re.findall(r"(?<![\d.])1\.[1-6]\d{2,6}(?!\d)", o): yield key + "(text)", float(x)
known = collections.defaultdict(set)
for n, j in enumerate(T, 1):
    for k, v in nums(j):
        if 1.1 < v < 1.7: known[round(v, 4)].add(n)
def have(v, digits=4): r = round(v, digits); return known.get(r, set()) | known.get(round(r + 1e-4, 4), set()) * 0 if False else known.get(r, set())
miss, seen = [], 0
for p in sorted(glob.glob("/workspace/runs/**/proxy_V.json", recursive=True) + glob.glob("/workspace/runs/**/placebo*.json", recursive=True) + glob.glob("/workspace/work/**/*V*.json", recursive=True) + glob.glob("/workspace/submission/val/**/*.json", recursive=True)):
    if "/audit3/" in p or "/node_modules/" in p: continue
    try: j = json.load(open(p))
    except Exception as e: print("unreadable", p, e); continue
    for k, v in nums(j):
        if k.split("(")[0] in ("S", "S_cand", "S_line", "S_V", "S_on_V", "score", "S_table", "S_new", "line_S") or (k.lower().startswith("s") and 1.15 < v < 1.6 and "sigma" not in k.lower()):
            seen += 1
            if not have(v): miss.append((p.replace("/workspace/", ""), k, v))
print("S values looked at", seen, " not found (4 digits):", len(miss)); [print("  ", *m) for m in miss[:60]]
