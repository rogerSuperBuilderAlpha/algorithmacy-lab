"""Print the pre-registered scores from a written results/score.json (CI check)."""
import json
from pathlib import Path

p = Path(__file__).parent / "results" / "score.json"
print(p.read_text(), end="")
