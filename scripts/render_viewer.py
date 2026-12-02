#!/usr/bin/env python3
"""Render dist/viewer.html (the filterable ID viewer) from dist/standards.json. Run after scripts/build.py."""
import datetime, json
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parents[1]
data = json.loads((ROOT / "dist/standards.json").read_text())
keep = ("id", "title", "section", "owner", "status", "applies_to", "themes", "applies_to_objects",
        "summary", "checks", "context", "recommended", "why", "open_items")
payload = {
    "objects": yaml.safe_load((ROOT / "objects.yaml").read_text()),
    "owners": yaml.safe_load((ROOT / "owners.yaml").read_text()),
    "standards": [{k: s.get(k) for k in keep} for s in data["standards"] if s.get("checks") or s.get("recommended")],
}
js = json.dumps(payload, ensure_ascii=False).replace("</", "<\\/")
html = (ROOT / "scripts/viewer_template.html").read_text()
html = html.replace("__DATA__", js).replace("__BUILT__", datetime.date.today().isoformat())
out = ROOT / "dist/viewer.html"
out.unlink(missing_ok=True)
out.write_text(html)
print(f"Wrote dist/viewer.html: {len(payload['standards'])} standards")
