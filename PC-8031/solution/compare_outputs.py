"""Added for this submission. Compare an archived output file with a re-run.

  python compare_outputs.py ARCHIVED NEW [--ignore KEY ...]

Exit code 0 if the two files are identical, or if they differ only in numbers that agree to 1e-6 relative to
max(1, |x|); it prints which. With --ignore KEY, a JSON field "KEY": <number> (a run time) is not compared.
The tolerance only absorbs last-digit rounding differences between machines; every reported value has at least
three more significant digits than it allows to change.
"""
import re
import sys

NUM = re.compile(r'[-+]?(?:\d+\.\d*|\.\d+|\d+)(?:[eE][-+]?\d+)?')


def main(argv):
    old_path, new_path = argv[0], argv[1]
    ignore = [argv[i + 1] for i in range(2, len(argv) - 1) if argv[i] == '--ignore']
    old, new = (open(p, encoding='utf-8').read() for p in (old_path, new_path))
    if old == new:
        print('identical')
        return 0
    for key in ignore:
        pat = re.compile(r'"%s": [-+0-9.eE]+' % re.escape(key))
        old, new = pat.sub('"%s": _' % key, old), pat.sub('"%s": _' % key, new)
    if old == new:
        print('identical apart from the field(s) ' + ', '.join(ignore))
        return 0
    if NUM.split(old) != NUM.split(new):
        print('DIFFERENT: the files differ in text, not only in numbers')
        return 1
    worst = max(abs(float(a) - float(b)) / max(1.0, abs(float(a)))
                for a, b in zip(NUM.findall(old), NUM.findall(new)))
    ok = worst <= 1e-6
    print('numbers differ by at most %.2g relative to max(1, |x|): %s' % (worst, 'agree' if ok else 'DIFFERENT'))
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
