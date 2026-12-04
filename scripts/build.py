#!/usr/bin/env python3
"""Check the standards' frontmatter and regenerate the views. Run: python3 scripts/build.py

Writes (never edit by hand):
  INDEX.md               every standard by Notion section
  views/by-object.md     every standard by what it governs (objects.yaml)
  views/as-ids-see-it.md the converted standards, labeled, as an ID reads them
  dist/standards.json    machine-readable: frontmatter + parsed checks for every standard

Check format (step 3): under "## What compliance looks like",
  - **Required.** <Notion text> {auto; tags}     method: auto | review | both ({auto; review}:
                                                 a script checks presence, a reviewer judges quality)
  - **Default.** <Notion text> {review}
  a sub-list under a check is part of that check (no separate notes)
  plain paragraphs after the list = cross-references ("See <standard>.") or a table, optional {tags}
and "## Recommended" bullets, optional {tags}. Check and recommendation text must appear
word for word in sources/notion/<id>.md (or in a ruling in sources/rulings/).
"""
import re, sys
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parents[1]
OBJECTS = yaml.safe_load((ROOT / "objects.yaml").read_text())
OWNERS = yaml.safe_load((ROOT / "owners.yaml").read_text())
TAGS = {"pathways", "pillars", "pillars-project", "pillars-exam", "mba", "14w", "8w",
        "capstone", "100", "200", "300", "400"}
RULINGS = " ".join(f.read_text() for f in (ROOT / "sources/rulings").glob("*.md"))

def load(folder):
    out = []
    for f in sorted(folder.glob("*.md")):
        fm = yaml.safe_load(re.match(r"---\n(.*?)\n---\n", f.read_text(), re.S).group(1))
        out.append((f, fm))
    return out

stds = load(ROOT / "standards")
errors = [f"{f.name}: unknown object {o!r}" for f, fm in stds for o in fm.get("applies_to_objects", []) if o not in OBJECTS]
errors += [f"{f.name}: no applies_to_objects" for f, fm in stds if not fm.get("applies_to_objects")]

def norm(s):
    s = re.sub(r"<[^>]+>", "", s)
    s = re.sub(r"[*_`“”\"‘’']", "", s)
    return re.sub(r"\s+", " ", s).strip().lower()

def tags_of(s):
    m = re.search(r"\s*\{([^{}]*)\}\s*$", s)
    if not m:
        return s.strip(), None, []
    parts = [x.strip() for x in m.group(1).split(";") if x.strip()]
    found = [x for x in ("auto", "review") if x in parts]
    method = "+".join(found) or None  # "auto+review": a script checks part of it (e.g. present), a reviewer judges the rest
    return s[:m.start()].strip(), method, [x for x in parts if x not in ("auto", "review")]

def parse(f, fm):
    body = f.read_text().split("\n---\n", 1)[1]
    secs = dict((m.group(1).strip(), m.group(2)) for m in re.finditer(r"(?ms)^## (.+?)\n(.*?)(?=^## |^---$|\Z)", body))
    comp = secs.get("What compliance looks like", "")
    checks = []
    for m in re.finditer(r"(?m)^- \*\*(Required|Default)\.\*\* (.+)\n((?:  - .+\n)*)", comp):
        text, method, tags = tags_of(m.group(2))
        notes = [re.sub(r"^\s*- (Note: )?", "", n) for n in m.group(3).splitlines()]
        checks.append({"level": m.group(1).lower(), "text": text, "method": method, "tags": tags, "notes": notes})
    if not checks:
        return None
    rest = re.sub(r"(?m)^- .*\n(?:  - .*\n)*", "", comp).strip()
    context = [dict(zip(("text", "method", "tags"), tags_of(b))) for b in re.split(r"\n\n+", rest) if b.strip()]
    recs, group = [], None
    for line in secs.get("Recommended", "").splitlines():
        if line.startswith("- "):
            recs.append({**dict(zip(("text", "method", "tags"), tags_of(line[2:]))), "group": group})
        elif line.strip():
            group = line.strip()
    sm = re.search(r"(?m)^# Standard\n\n((?:>.*\n?)+)", body)
    summary = re.sub(r"(?m)^> ?", "", sm.group(1)).strip() if sm else ""
    why = secs.get("Why", "").strip()
    om = re.search(r"(?ms)^# Open Item\(s\)\n(.*?)(?=^# |\Z)", body)
    open_items = om.group(1).strip() if om else ""
    if open_items in ("None", ""):
        open_items = ""
    return {"summary": summary, "checks": checks, "context": context, "recommended": recs,
            "why": why, "open_items": open_items}

warnings = []
for f, fm in stds:
    fm["_parsed"] = parsed = parse(f, fm)
    if not parsed:
        continue
    owners = fm.get("owner") if isinstance(fm.get("owner"), list) else [fm.get("owner")]
    if not all(o in OWNERS for o in owners):
        errors.append(f"{f.name}: converted standard needs an owner from owners.yaml")
    nsrc = ROOT / "sources/notion" / f.name  # standards born after the port (not in Notion) check against rulings only
    src = (norm(nsrc.read_text()) if nsrc.exists() else "") + " " + norm(RULINGS)
    for kind in ("checks", "context", "recommended"):
        for x in parsed[kind]:
            if kind == "checks" and not x["method"]:
                errors.append(f"{f.name}: check has no auto/review tag: {x['text'][:50]}")
            for tg in x["tags"]:
                if tg not in TAGS:
                    errors.append(f"{f.name}: unknown tag {tg!r}")
            pieces = [s for part in [x["text"]] + x.get("notes", [])
                      for s in re.split(r"(?<=[.?!;”\"])\s+(?=[A-Z“\"])", part) if s.strip()]
            for piece in pieces:  # each sentence must come word for word from Notion or a ruling
                if norm(piece).strip("….;, ") not in src:
                    errors.append(f"{f.name}: not word for word from Notion or a ruling: {piece[:60]}")
    if fm["status"] in ("Under Evaluation", "Interim") and any(c["level"] == "required" for c in parsed["checks"]):
        warnings.append(f"⚑ {fm['title']}: Required check in a standard that is {fm['status']}")
if errors:
    sys.exit("Errors:\n  " + "\n  ".join(errors))
for w in warnings:
    print(w)

def link(f, fm, up=""):
    return f"[{fm['title']}]({up}standards/{f.name})"

HEAD = ["| Standard | Status | Classification | Applies to |", "|---|---|---|---|"]

out = ["# Index", "", f"{len(stds)} active standards, by Notion section. Also: [by object](views/by-object.md). "
       "Generated by `scripts/build.py`; don't edit by hand.", ""]
for sec in sorted({fm["section"] for _, fm in stds}):
    out += ["", f"## {sec}", ""] + HEAD
    out += [f"| {link(f, fm)} | {fm['status'] or '(blank)'} | {fm['classification']} | {', '.join(fm['applies_to'])} |"
            for f, fm in sorted(stds, key=lambda x: x[1]["title"]) if fm["section"] == sec]
arch = load(ROOT / "standards/archive")
if arch:
    out += ["", "## Archive", "", "Retired standards, kept for reference. See CHANGELOG.md.", ""]
    out += [f"- [{fm['title']}](standards/archive/{f.name}) ({fm['status']})" for f, fm in arch]
(ROOT / "INDEX.md").write_text("\n".join(out).strip() + "\n")

out = ["# Standards by object", "", "What applies to the thing you're building. A standard that governs more than one object "
       "is listed under each. Generated by `scripts/build.py`; don't edit by hand. Object names: `objects.yaml`.", ""]
for key, o in OBJECTS.items():
    group = sorted([(f, fm) for f, fm in stds if key in fm["applies_to_objects"]], key=lambda x: x[1]["title"])
    out += ["", f"## {o['name']} ({len(group)})", "", f"*{o['covers']}*", "",
            "| Standard | Section | Status | Applies to |", "|---|---|---|---|"]
    out += [f"| {link(f, fm, '../')} | {fm['section'].split(' ')[0]} | {fm['status'] or '(blank)'} | {', '.join(fm['applies_to'])} |"
            for f, fm in group]
(ROOT / "views").mkdir(exist_ok=True)
(ROOT / "views/by-object.md").write_text("\n".join(out).strip() + "\n")
# views/as-ids-see-it.md
LEVELS = [("required", "Required", "every course does this."),
          ("default", "Default", "do this unless you have a good reason; deviations go through Learning & AI."),
          ("recommended", "Recommended", "good practice, not checked.")]
def scope(x):
    return f" *({', '.join(x['tags'])} only)*" if x["tags"] else ""
conv = [(f, fm) for f, fm in stds if fm["_parsed"]]
out = ["# The standards, as an ID sees them", "",
       f"{len(conv)} of {len(stds)} standards converted so far. Generated by `scripts/build.py`; don't edit by hand.", "",
       "**Required**: every course does this. **Default**: do this unless you have a good reason; deviations go through "
       "Learning & AI. **Recommended**: good practice, not checked. ⚙ = checked automatically. ⚙ + review = a script checks it's there, a reviewer judges whether it's good.", ""]
obj_order = list(OBJECTS)
current = None
for f, fm in sorted(conv, key=lambda x: (obj_order.index(x[1]["applies_to_objects"][0]), x[1]["title"])):
    p = fm["_parsed"]
    first = fm["applies_to_objects"][0]
    if first != current:
        current = first
        out += ["", f"# {OBJECTS[first]['name']}", ""]
    flag = " ⚑" if fm["status"] in ("Under Evaluation", "Interim") else ""
    out += ["", f"## {fm['title']}", "", f"*Owner: {' and '.join(OWNERS[o]['name'] for o in (fm['owner'] if isinstance(fm['owner'], list) else [fm['owner']]))} · Status: {fm['status']}{flag} · "
            f"Applies to: {', '.join(fm['applies_to'])} · Governs: {', '.join(OBJECTS[o]['name'] for o in fm['applies_to_objects'])}"
            + (" · AI-aware" if "ai-aware" in (fm.get("themes") or []) else "") + "*", ""]
    if p["summary"]:
        out += ["\n".join("> " + l if l.strip() else ">" for l in p["summary"].splitlines()), ""]
    for key, name, means in LEVELS:
        if key == "recommended":
            for c in p["context"]:
                out += [c["text"] if c["text"].startswith("|") else f"→ {c['text']}{scope(c)}", ""]
        items = [c for c in p["checks"] if c["level"] == key] if key != "recommended" else p["recommended"]
        if not items:
            continue
        out += [f"**{name}**: {means}", ""]
        group = None
        for c in items:
            if c.get("group") and c["group"] != group:
                group = c["group"]
                out += ["", group, ""]
            out.append(f"- {c['text']}" + ({"auto": " ⚙", "auto+review": " ⚙ + review"}.get(c.get("method"), "")) + scope(c))
            out += [f"  - {n}" for n in c.get("notes", [])]
        out.append("")
(ROOT / "views/as-ids-see-it.md").write_text("\n".join(out).strip() + "\n")

import json
(ROOT / "dist").mkdir(exist_ok=True)
data = [{"id": f.stem, **{k: v for k, v in fm.items() if not k.startswith("_")}, **(fm["_parsed"] or {})} for f, fm in stds]
(ROOT / "dist/standards.json").write_text(json.dumps({"count": len(data), "standards": data}, indent=2, ensure_ascii=False) + "\n")
print(f"OK: {len(stds)} standards ({len(conv)} converted). Wrote INDEX.md, views/by-object.md, views/as-ids-see-it.md, dist/standards.json")

# views/automatable-checks.md + dist/automatable-checks.csv: every check a script can run (fully or in part),
# for engineering (Psyque automation). Generated from dist/standards.json.
import csv, json as _json
_data = _json.loads((ROOT / "dist/standards.json").read_text())
_rows = []
for _s in _data["standards"]:
    for _c in _s.get("checks", []):
        if _c["method"] and "auto" in _c["method"]:
            _rows.append({"object": ", ".join(_s["applies_to_objects"]), "standard_id": _s["id"], "standard": _s["title"],
                          "level": _c["level"].capitalize(),
                          "method": "script" if _c["method"] == "auto" else "script + reviewer",
                          "scope": ", ".join(_c["tags"]) or ", ".join(_s["applies_to"]),
                          "check": _c["text"] + ("".join(" / " + n for n in _c.get("notes", [])))})
_rows.sort(key=lambda r: (r["object"], r["level"] != "Required", r["standard"]))
with open(ROOT / "dist/automatable-checks.csv", "w", newline="") as _f:
    _w = csv.DictWriter(_f, fieldnames=list(_rows[0].keys())); _w.writeheader(); _w.writerows(_rows)
_n_full = sum(r["method"] == "script" for r in _rows)
_out = ["# Automatable checks", "",
        f"{len(_rows)} checks a script can run: {_n_full} fully, {len(_rows) - _n_full} in part (a script checks presence or a count; a reviewer judges the rest). "
        "For engineering, to automate in Psyque. Generated by `scripts/build.py` from `dist/standards.json`; don't edit by hand. Also `dist/automatable-checks.csv`.", ""]
for _obj in sorted({r["object"] for r in _rows}):
    _grp = [r for r in _rows if r["object"] == _obj]
    _out += ["", f"## {_obj} ({len(_grp)})", "", "| Level | Standard | Check | Scope | Method |", "|---|---|---|---|---|"]
    _out += [f"| {r['level']} | [{r['standard']}](../standards/{r['standard_id']}.md) | {r['check'].replace('|', '/')} | {r['scope']} | {r['method']} |" for r in _grp]
(ROOT / "views/automatable-checks.md").write_text("\n".join(_out).strip() + "\n")
print(f"Wrote views/automatable-checks.md and dist/automatable-checks.csv: {len(_rows)} checks")

# dist/templates.json: the course templates (course-templates/), kept apart from the standards.
# Templates are not standards: nothing here is checked, and nothing carries Required or Default.
_tpl = []
for _f in sorted((ROOT / "course-templates").glob("*.md")):
    if _f.name == "README.md":
        continue
    _m = re.match(r"---\n(.*?)\n---\n(.*)", _f.read_text(), re.S)
    _fm = yaml.safe_load(_m.group(1))
    _tpl.append({"id": _f.stem, "path": f"course-templates/{_f.name}", **_fm, "body": _m.group(2).strip()})
(ROOT / "dist/templates.json").write_text(_json.dumps({"count": len(_tpl), "templates": _tpl}, indent=2, ensure_ascii=False, default=str) + "\n")
print(f"Wrote dist/templates.json: {len(_tpl)} templates")
