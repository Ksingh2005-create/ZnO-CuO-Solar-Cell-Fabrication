"""Check plot provenance and reproduce the availability counts with Python 3."""
from pathlib import Path
from collections import defaultdict, Counter
from hashlib import sha256
import csv

base = Path(__file__).resolve().parents[1]
with (base / "data/plots.csv").open() as f:
    rows = list(csv.DictReader(f))
groups = defaultdict(list)
for row in rows:
    digest = sha256((base / row['file']).read_bytes()).hexdigest()
    groups[digest].append(row)
print(f"{len(rows)} plot positions, {len(groups)} distinct files by content")
counts = Counter()
for group in groups.values():
    if len(group) > 1 or any(r["status"] == "verify" for r in group):
        print("Check source labels:", ", ".join(r["file"] for r in group))
        continue
    r = group[0]
    counts[r["configuration"]] += 1
for c in sorted(counts):
    print(f"Configuration {c}: {counts[c]} plots after exclusions")
