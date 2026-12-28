"""Bundle briefings/*.md into data/briefings.json (newest first) so the site can show them.

Run after writing each weekly briefing: python3 scripts/build_briefings.py
"""
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
items = []
for p in sorted((ROOT / "briefings").glob("*.md"), reverse=True):
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", p.stem):
        items.append({"date": p.stem, "md": p.read_text(encoding="utf-8")})
out = ROOT / "data" / "briefings.json"
out.write_text(json.dumps({"note": "Built from briefings/*.md by scripts/build_briefings.py. Do not hand-edit.", "items": items}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"briefings.json: {len(items)} briefings, newest {items[0]['date'] if items else 'none'}")
