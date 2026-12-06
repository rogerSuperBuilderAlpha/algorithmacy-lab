"""Read-only lookup for G2: for each (claim id, citekey, needle) print where the needle occurs
in the card and in the saved source text beside the card's local_path. Whitespace-normalised,
case-insensitive. Output is a locator list for the lead's hand check, not a verdict."""
import glob, os, re, sys

ROOT = os.path.join(os.path.dirname(__file__), '..', '..', '..')
CARD_DIRS = ['literature/cards/**/*.md', 'nadella/run_2026_1*/cards/*.md']


def norm(s):
    s = s.replace('’', "'").replace('‘', "'").replace('“', '"').replace('”', '"')
    return re.sub(r'\s+', ' ', s).lower()


def card_path(key):
    for pat in CARD_DIRS:
        for f in glob.glob(os.path.join(ROOT, pat), recursive=True):
            if os.path.basename(f) == key + '.md':
                return f
    return None


def source_texts(card):
    m = re.search(r'^local_path:\s*(\S+)', open(card, errors='replace').read(), re.M)
    if not m:
        return []
    p = os.path.expanduser(m.group(1))
    d = p if os.path.isdir(p) else os.path.dirname(p)
    return sorted(glob.glob(os.path.join(d, '*.txt')))


def hits(path, needle, width=110):
    t = open(path, errors='replace').read()
    n = norm(t)
    out = []
    for m in re.finditer(re.escape(norm(needle)), n):
        a = max(0, m.start() - 40)
        out.append(n[a:m.end() + 40][:width + 80])
    return out


for line in sys.stdin:
    if not line.strip() or line.startswith('#'):
        continue
    cid, key, needle = line.rstrip('\n').split('|', 2)
    c = card_path(key)
    if not c:
        print(f'{cid}\t{key}\tNO CARD')
        continue
    ch = hits(c, needle)
    srcs = source_texts(c)
    sh = [(os.path.basename(s), h) for s in srcs for h in hits(s, needle)]
    print(f'{cid}\t{key}\t"{needle}"\tcard={len(ch)} src={len(sh)} ({len(srcs)} txt)')
    for h in ch[:1]:
        print('   card:', h)
    for s, h in sh[:1]:
        print(f'   {s}:', h)
