"""Draw of task.md section 12: new submission seeds, the submission seeds they replace, the reference seeds to retrain.
  python3 -I draw.py V H --submission 1 2 3 --reference 1 2 3 [--used ...] [--tries 2]"""
import argparse
import hashlib

P = 2147483647


def x(v, h, what, k):
    return int(hashlib.sha256(f"{v}:{h}:{what}:{k}".encode("utf-8")).hexdigest(), 16)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("v"); ap.add_argument("h")
    ap.add_argument("--submission", type=int, nargs="+", required=True)
    ap.add_argument("--reference", type=int, nargs="+", required=True)
    ap.add_argument("--used", type=int, nargs="*", default=[], help="other seed numbers already used (not submitted)")
    ap.add_argument("--tries", type=int, default=2)
    a = ap.parse_args()
    assert len(a.h) == 64 and all(c in "0123456789abcdef" for c in a.h) and not any(c.isspace() for c in a.v)
    taken = set(a.submission) | set(a.used)
    S, R = sorted(a.submission), sorted(a.reference)
    for k in range(1, a.tries + 1):
        n = 1 + x(a.v, a.h, "new", k) % P
        while n in taken:
            n = 1 if n == P else n + 1
        taken.add(n)
        s = S.pop(x(a.v, a.h, "submission", k) % len(S))
        r = R.pop(x(a.v, a.h, "reference", k) % len(R))
        print(f"draw {k}: new submission seed {n}, replaces submission seed {s}; reference seed to retrain {r}")


if __name__ == "__main__":
    main()
