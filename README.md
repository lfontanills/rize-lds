# rize-lds

Rize's Learning Design Standards. This repo is the source of truth; Notion will become external, partner-facing documentation.

## What's here (step 1: the port)

`standards/` holds the 64 pages of the Notion **Standards Catalog** (Learning Design Standards Hub), one Markdown file per page, unchanged:

- **Frontmatter** = the Catalog's database properties: `title`, `section`, `subsection`, `status`, `classification`, `applies_to`, `cross_cuts`, `pipeline_links`, plus `notion_url` and `notion_last_edited`. Values are exactly as in Notion.
- **Body** = the page content, converted from Notion to Markdown with nothing reworded or removed.

`standards/archive/` holds the two standards Notion marks Deprecated, unchanged. `CHANGELOG.md` records changes from here on.

Each standard also lists the things it governs in `applies_to_objects` (course plan, unit, assignment, discussion, quiz, exam, problem set, resource, rubric, every page; defined in `objects.yaml`). The file name is the standard's permanent ID.

`INDEX.md` lists every standard by Notion section; `views/by-object.md` lists them by what they govern. Both are generated: `python3 scripts/build.py`. The filterable viewer for IDs is `dist/viewer.html` (`python3 scripts/render_viewer.py`), published at https://claude.ai/artifact/FYVtuJ7xk6iMqCSrQ6zhQD.

Snapshot: page content pulled 2026-11-23 and confirmed current against Notion on 2026-11-30 (every page's last-edited time matched); properties from the Catalog database on 2026-11-30.

## Not in the port (on purpose)

- The Hub's other pages: §1–§6 section pages, Build Guides, Pattern Library, Standards Pipeline, Foundational Principles, Glossary.
- Anything outside Notion: Workbench's Pillars layer and rules, Kate's September edits, the July 2026 course-template work.

These come in later, at the cross-reference step.

## Plan

1. **Port** the Notion Catalog. *(done)*
2. **Structure**: one flat folder, organized by metadata, with generated views. *(done)*
3. **Architecture**: restructure so IDs can tell a rule from a best practice (Required vs Recommended).
4. **Cross-reference** with other documentation (Pillars layer, Workbench, Kate's edits, July template, Psyque) and resolve conflicts.
