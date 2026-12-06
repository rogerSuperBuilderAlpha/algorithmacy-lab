"""Read-only: print text around a needle in the saved source files of a card.
usage: python3 -I context.py <citekey> <needle> [before] [after]"""
import glob, os, re, sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..')
key, needle = sys.argv[1], sys.argv[2]
before = int(sys.argv[3]) if len(sys.argv) > 3 else 300
after = int(sys.argv[4]) if len(sys.argv) > 4 else 200
card = None
for pat in ['literature/cards/**/*.md', 'nadella/run_2026_1*/cards/*.md']:
    for f in glob.glob(os.path.join(ROOT, pat), recursive=True):
        if os.path.basename(f) == key + '.md':
            card = f
m = re.search(r'^local_path:\s*(.+)$', open(card).read(), re.M)
p = os.path.expanduser(m.group(1).strip())
d = p if os.path.isdir(p) else os.path.dirname(p)
for f in sorted(glob.glob(os.path.join(d, '*.txt'))):
    t = open(f, errors='replace').read()
    for mm in list(re.finditer(re.escape(needle), t, re.I))[:3]:
        s = t[max(0, mm.start() - before):mm.end() + after]
        print(f'== {os.path.basename(f)} @{mm.start()}\n' + re.sub(r'\s+', ' ', s) + '\n')
