"""Count the test cases per category."""
import json, collections
from pathlib import Path

cases = json.loads((Path(__file__).parent.parent / "fixtures" / "testset.json").read_text(encoding="utf-8"))
for name, n in collections.Counter(c["category"] for c in cases).items():
    print(f"{name:<14}{n}")
print("total", len(cases))
