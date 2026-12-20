#!/bin/sh
# Builds the Spring 2027 take-homes from source/take_homes_sp2027.md:
# one combined file, and one two-sided sheet per take-home for Canvas.
# Run from anywhere:  sh algorithms-data-structures/build/build_sp2027_take_homes.sh
# Needs pandoc 3, python3 with python-docx, and LibreOffice (soffice).
set -eu
HERE=$(cd "$(dirname "$0")" && pwd)
ROOT=$(cd "$HERE/.." && pwd)
SRC="$ROOT/source/take_homes_sp2027.md"
OUT="$ROOT/take_homes_sp2027"
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT
mkdir -p "$OUT/sheets"
SOFFICE=$(command -v soffice || echo /Applications/LibreOffice.app/Contents/MacOS/soffice)
BASE="Algorithms & Data Structures  |  Professor Roger Hunt  |  Spring 2027"
python3 "$HERE/make_reference.py" "$BASE" "$TMP/ref.docx"

pandoc "$SRC" -o "$OUT/ADS_Take_Homes_Spring_2027.docx" --reference-doc "$TMP/ref.docx" \
  --syntax-highlighting=none --lua-filter "$HERE/filters/take_homes.lua" --lua-filter "$HERE/filters/common.lua"

# Split: each sheet gets the shared plan block and one level-1 section.
python3 - "$SRC" "$TMP" <<'PY'
import re, sys
src, tmp = sys.argv[1], sys.argv[2]
text = open(src).read()
plan = re.search(r'^::: \{#standard-plan\}\n.*?^:::\n', text, re.M | re.S).group(0)
parts = re.split(r'^(?=# )', text, flags=re.M)[1:]
for p in parts:
    h = p.splitlines()[0]
    m = re.match(r'# Take-Home (\d+):', h)
    name = f'Take-Home_{int(m.group(1)):02d}' if m else 'Final_Exam_Review'
    open(f'{tmp}/{name}.md', 'w').write(plan + '\n' + p)
PY
for md in "$TMP"/Take-Home_*.md "$TMP"/Final_Exam_Review.md; do
  n=$(basename "$md" .md)
  pandoc "$md" -o "$OUT/sheets/$n.docx" --reference-doc "$TMP/ref.docx" --syntax-highlighting=none \
    --lua-filter "$HERE/filters/take_homes.lua" --lua-filter "$HERE/filters/drop_leading_break.lua" \
    --lua-filter "$HERE/filters/common.lua"
done
"$SOFFICE" --headless --convert-to pdf --outdir "$OUT" "$OUT/ADS_Take_Homes_Spring_2027.docx" >/dev/null 2>&1
"$SOFFICE" --headless --convert-to pdf --outdir "$OUT/sheets" "$OUT"/sheets/*.docx >/dev/null 2>&1
for f in "$OUT"/*.pdf "$OUT"/sheets/*.pdf; do
  printf '%s: %s pages\n' "$(basename "$f")" "$(pdfinfo "$f" | awk '/^Pages/ {print $2}')"
done
