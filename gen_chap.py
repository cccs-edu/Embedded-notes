"""Generate chap.tex from the numbered chapters in src/ (e.g. src/0_Regards.tex)."""
import re
import sys
from pathlib import Path

chapters = []
for path in Path("src").glob("*.tex"):
    match = re.match(r"(\d+)_", path.name)
    if match:
        chapters.append((int(match.group(1)), path.stem))
    else:
        print(f"warning: skipping {path}: no number at the front", file=sys.stderr)

lines = ["%-*-latex-*-"]
lines += [f"\\input{{src/{stem}}}" for _, stem in sorted(chapters)]
Path("chap.tex").write_text("\n".join(lines) + "\n")
