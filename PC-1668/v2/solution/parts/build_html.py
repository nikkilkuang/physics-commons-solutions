"""Typeset copy of ../solution.md as one HTML file with MathML (opens in any browser, no network needed).
Needs pandoc: pip install --user pypandoc_binary.  The Markdown file is the master copy."""
import os, re, subprocess, sys
import pypandoc

here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, '..', 'solution.md'), encoding='utf-8').read()
out = os.path.join(here, '..', 'solution.html')

title = re.match(r'# (.+)', src).group(1)
src = src.split('\n', 1)[1]
# texmath has no \tag: print the number at the end of the display
src = re.sub(r'\\tag\{([^}]*)\}', lambda m: r'\qquad\text{(' + m.group(1).replace('$', '') + ')}', src)

css = """<style>
body{max-width:62em;margin:2em auto;padding:0 1.2em;font-family:Georgia,serif;line-height:1.5;color:#111;background:#fff}
table{border-collapse:collapse;margin:1em 0;font-size:.92em}td,th{border:1px solid #999;padding:.3em .5em;vertical-align:top}
blockquote{border-left:3px solid #999;margin-left:0;padding-left:1em}code{font-size:.9em}
math[display=block]{margin:.6em 0;overflow-x:auto}nav{font-size:.92em}
</style>
"""
head = os.path.join(here, 'head.tmp.html')
open(head, 'w').write(css)
args = [pypandoc.get_pandoc_path(), '--from', 'markdown+tex_math_dollars+pipe_tables-yaml_metadata_block',
        '--to', 'html5', '--standalone', '--mathml', '--toc', '--toc-depth=2', '--metadata', 'title=' + title,
        '--metadata', 'lang=en', '--include-in-header', head, '--output', out]
r = subprocess.run(args, input=src, text=True, capture_output=True)
os.remove(head)
warn = [l for l in r.stderr.splitlines() if l.strip()]
print('pandoc exit', r.returncode, '| warnings', sum('WARNING' in l for l in warn))
for l in warn[:20]:
    print('  ', l[:200])
sys.exit(r.returncode)
