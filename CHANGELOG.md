# Changelog

Changes to the standards in this repo, newest first. History from before the port lives in Notion: [Appendix C: Changelog & Version History](https://app.notion.com/p/3720538d0383813f8e7ee5454bf4feab).

## 2026-12-02

- **Architecture (step 3) done.** Every one of the 62 standards now labels each check **Required** (strict: platform and compliance rules), **Default** (deviations go through Learning & AI) or **Recommended** (good practice, not checked), with ⚙ for checks a script can run. Each standard names an owner (`owners.yaml`).
- Notes were folded into their checks or cut; duplicate rules became "→ See …" cross-references. Every wording change, cut and level decision is recorded in Laura's words in `sources/rulings/2026-12-01.md`, and the build checks every line against Notion's text or a ruling.
- Notion's Subsection and Cross-cuts properties were dropped; an `ai-aware` theme was kept.
- New: `dist/standards.json` (machine-readable) and `dist/viewer.html`, a filterable viewer for IDs.

## 2026-11-30

- **Structure (step 2):** standards stay in one flat folder; each now lists the objects it governs (`applies_to_objects`, vocabulary in `objects.yaml`). Quiz, exam and problem set are separate, matching Psyque's document types (Matt, 2026-12-01); other labels pending Psyque's exact names. File names are permanent IDs. New generated view: `views/by-object.md`. No standard's text changed.
- **Archived** Scope Transparency and Resource Tiers (both Deprecated in Notion, retired 2026-07-09) to `standards/archive/`. Their files are unchanged and still say where their rules went.
- **Ported** the 64 Notion Standards Catalog pages, unchanged (see README).
