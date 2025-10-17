"""A tiny smoke test that imports project dependencies and checks dataset file presence."""
import importlib
import sys
from pathlib import Path

required_packages = [
    "transformers",
    "sacrebleu",
    "rouge_score",
    "datasets",
    "torch",
    "pandas",
]

missing = []
for pkg in required_packages:
    try:
        importlib.import_module(pkg)
    except Exception:
        missing.append(pkg)

if missing:
    print("Missing packages:", missing)
    sys.exit(1)

# Check dataset presence
data_file = Path("data/raw/bilingual_text/English-Hindi code-mixed parallel corpus.csv")
if not data_file.exists():
    print(f"Data file not found at {data_file}")
    # Do not fail the test; just warn
    print("WARNING: dataset not found. Add the dataset before running training.")
else:
    print("Dataset found.")

print("Smoke test passed (imports OK).")