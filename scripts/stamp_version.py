"""Write version.json with a build stamp. The site checks it when you reopen the app and reloads if it changed.

Run after any data or site change, before committing: python3 scripts/stamp_version.py
"""
import datetime
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
build = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%d%H%M%S")
(ROOT / "version.json").write_text(json.dumps({"build": build}) + "\n")
print("version.json build", build)
