import json
from pathlib import Path

chunks = json.loads(Path("data/processed/chunks.json").read_text(encoding="utf-8"))

for c in chunks:
    if c["article"] == "43" and c["law"].startswith("UAE Labour"):
        print(f'--- {c["lang"]} | article {c["article"]} | page {c["page"]} ---')
        print(c["text"][:600])
        print()