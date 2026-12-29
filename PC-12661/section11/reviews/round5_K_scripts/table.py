# own recomputation of the README table and paragraph from the five csv lists
import sys, math
D = sys.argv[1]
names = ["small","medium","large_000","large_140","large_280"]
rows = {}
for n in names:
    L = open(f"{D}/check_random_surfaces_{n}.csv").read().strip().split("\n")
    H = L[0].split(","); rr = []
    for l in L[1:]:
        c = l.split(","); assert len(c) == len(H), (n, l)
        d = {}
        for h, v in zip(H, c):
            d[h] = v if h == "kind" else float(v)
        d["file"] = n; rr.append(d)
    rows[n] = rr
    print(n, len(rr), "seeds", int(rr[0]["seed"]), "..", int(rr[-1]["seed"]), "distinct", len({int(r["seed"]) for r in rr}))
print(H)
def line(name, rr):
    ok = [r for r in rr if r["change_on_r=R"] < .005]
    o = [sum(1 for r in ok if r["order"] == p) for p in (6, 8, 10)]
    print(f"{name}: n={len(rr)} resolved={len(ok)} ({o[0]}/{o[1]}/{o[2]}) excess={max(r['excess'] for r in rr):.1e} min/max={min(r['min/max'] for r in rr):.1e} "
          f"max/(pi R)={max(r['max/(pi R)'] for r in rr):.3f} zb={max(r['zbar^e/R'] for r in rr):.2f} flux={max(r['flux/R'] for r in rr):.2f} B2.2={max(r['B2.2'] for r in rr):.2f} "
          f"crit={max(abs(r['critical_points_outside']) for r in rr)} rad={max(r['largest_radius/R'] for r in rr)}")
line("q+df2 small", rows["small"]); line("q+df2 medium", rows["medium"])
large = rows["large_000"]+rows["large_140"]+rows["large_280"]
line("q+df2 large", [r for r in large if r["kind"] == "q+df^2"]); line("rough", [r for r in large if r["kind"] == "rough"])
al = rows["small"]+rows["medium"]+large; print("all", len(al))
line("all", al)
un = [r for r in al if r["change_on_r=R"] >= .005]; ok = [r for r in al if r["change_on_r=R"] < .005]
print("unresolved", len(un), "orders", sorted({r["order"] for r in un}), "max change", max((r["change_on_r=R"], r["seed"]) for r in un))
pos = [(r["seed"], r["kind"], r["file"], r["excess"]) for r in al if r["excess"] > 0]; print("excess > 0:", pos, "excess <0:", [r["seed"] for r in al if r["excess"] < 0])
print("min resolved", min((r["min/max"], r["seed"], r["kind"], r["file"]) for r in ok), "min unresolved", min((r["min/max"], r["seed"], r["kind"]) for r in un))
print("max rho_bar / R", math.pi*max(r["max/(pi R)"] for r in al))
print("handles", sorted({r["handles"] for r in al}), "circles", sorted({r["axis_circles"] for r in al}), "sigma comps", sorted({r["sigma_components"] for r in al}))
from collections import Counter
print("topology counts (handles, circles, comps):", sorted(Counter((int(r["handles"]), int(r["axis_circles"]), int(r["sigma_components"])) for r in large).items()))
disc = [r for r in al if r["handles"] == 0 and r["axis_circles"] == 0]; print("disc type", len(disc), "of", len(al))
print("amplitudes:", {n: (min(r["amplitude_or_largest_eigenvalue"] for r in rows[n] if r["kind"] == "q+df^2"), max(r["amplitude_or_largest_eigenvalue"] for r in rows[n] if r["kind"] == "q+df^2")) for n in names})
rough = [r for r in large if r["kind"] == "rough"]; print("rough largest eigenvalue:", min(r["amplitude_or_largest_eigenvalue"] for r in rough), max(r["amplitude_or_largest_eigenvalue"] for r in rough))
print("seconds: by file: ", {n: (sum(r["seconds"] for r in rows[n]), max(r["seconds"] for r in rows[n])) for n in names})
print("number with |min/max|<0:", sum(1 for r in al if r["min/max"] < 0), "zero:", sum(1 for r in al if r["min/max"] == 0))
# parity
print("kind = rough iff seed odd:", all((r["kind"] == "rough") == (int(r["seed"]) % 2 == 1) for r in al))
