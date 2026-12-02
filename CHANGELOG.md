# Changelog

Changes to the standards in this repo, newest first. History from before the port lives in Notion: [Appendix C: Changelog & Version History](https://app.notion.com/p/3720538d0383813f8e7ee5454bf4feab).

## 2026-12-02

- **Cross-reference (step 4), LD-PIL review 1: quizzes and exams** (branch `step-4-pillars`). Exam Use gains six Pillars checks from LD-PIL-10 (timed; final proctored, midterm not; open/closed note documented; cumulative; points above any quiz). Quiz Policies gains LD-PIL-15's progress-quiz rule for Pillars exam-primary courses; Unit Activity Cap exempts progress quizzes; Activity Mix's "Quizzes are fully optional" now applies to Pathways and Pillars project courses only. Rulings: `sources/rulings/2026-12-02-ld-pil.md`; Workbench's Pillars layer frozen at `sources/workbench/`.
- **Cross-reference (step 4), Kate's Pillars changes** (branch `step-4-pillars`). New standard: **Reading Guides** (Interim, Pillars). Turn In Quality adds "Turn In and Steps agree…". Context Quality takes Kate's product-neutral Why, a product-split "real framing" line (Recommended), and "Context does not summarize the assigned reading or preview the Steps." Practice Exam unchanged. `scripts/build.py` now checks a standard with no Notion copy against the rulings alone. Rulings: `sources/rulings/2026-12-02-kate-pillars.md`.
- **Cross-reference (step 4), revision spec** (branch `step-4-revision-spec`). The Pathways Revision Ruleset's fall 2026 data closed the July "pending fall data" open items. New Pathways checks (Default): Context under 200 words; scaffolding for resources over 1,000 words or ~10 minutes; one core + one secondary graded item per unit, balanced by points and context-switches (replacing Unit Activity Cap's old review check); an exemplar for every final-project stage; "If material supports finishing the assignment, call it required. Save 'optional' for genuine extras." Context Quality, External over Custom, Unit Activity Cap, Resource-Step Integration and Exemplars are now Stable. Resource Sufficiency drops the Cross-unit reference optional category (two remain: Prerequisite refresher, Professional documentation). Rulings: `sources/rulings/2026-12-02-revision-spec.md`.
- **Architecture (step 3) done.** Every one of the 62 standards now labels each check **Required** (strict: platform and compliance rules), **Default** (deviations go through Learning & AI) or **Recommended** (good practice, not checked), with ⚙ for checks a script can run. Each standard names an owner (`owners.yaml`).
- Notes were folded into their checks or cut; duplicate rules became "→ See …" cross-references. Every wording change, cut and level decision is recorded in Laura's words in `sources/rulings/2026-12-01.md`, and the build checks every line against Notion's text or a ruling.
- Notion's Subsection and Cross-cuts properties were dropped; an `ai-aware` theme was kept.
- New: `dist/standards.json` (machine-readable) and `dist/viewer.html`, a filterable viewer for IDs.

## 2026-11-30

- **Structure (step 2):** standards stay in one flat folder; each now lists the objects it governs (`applies_to_objects`, vocabulary in `objects.yaml`). Quiz, exam and problem set are separate, matching Psyque's document types (Matt, 2026-12-01); other labels pending Psyque's exact names. File names are permanent IDs. New generated view: `views/by-object.md`. No standard's text changed.
- **Archived** Scope Transparency and Resource Tiers (both Deprecated in Notion, retired 2026-07-09) to `standards/archive/`. Their files are unchanged and still say where their rules went.
- **Ported** the 64 Notion Standards Catalog pages, unchanged (see README).
