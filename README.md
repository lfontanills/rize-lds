# rize-lds

**Rize's Learning Design Standards: the single source of truth.** One repo for Pathways and Pillars. It replaces the Notion Standards Catalog, Workbench's Pillars standards file, Kate's September 2026 changes and the Pathways revision ruleset, all of which are folded in here. Notion will become external, partner-facing documentation.

## Where to look

| You are | Read |
|---|---|
| An ID | The viewer, filtered to your course type: `dist/viewer.html` (published at https://claude.ai/artifact/FYVtuJ7xk6iMqCSrQ6zhQD) |
| A tool or agent (Workbench, Psyque) | `dist/standards.json`; course templates in `dist/templates.json` |
| Engineering, for automation | `views/automatable-checks.md` (also `dist/automatable-checks.csv`) |
| Anyone browsing | `INDEX.md` (by section) or `views/by-object.md` (by what a standard governs) |

Every file under `views/`, `dist/` and `INDEX.md` is generated. Never edit them by hand: edit `standards/`, then run `python3 scripts/build.py` and `python3 scripts/render_viewer.py`.

## How a standard is written

One Markdown file per standard in `standards/`. The file name (for example `turn-in-quality`) is the permanent ID.

- **Frontmatter:** `title`, `section`, `owner` (see `owners.yaml`), `status` (Stable, Interim, Under Evaluation), `classification`, `applies_to` (Pathways, Pillars) and `applies_to_objects` (course plan, unit, assignment, discussion, quiz, exam, problem set, resource, rubric, every page; see `objects.yaml`).
- **`# Standard`:** a one-paragraph summary.
- **`## What compliance looks like`:** the checks. Each is one line:
  - `- **Required.** <rule> {auto}`: strict, platform and compliance rules. Every course does this.
  - `- **Default.** <rule> {review}`: the expected design. A deviation goes through Learning & AI.
  - The `{…}` tag says how it's checked: `auto` (a script can check it; ⚙ in the viewer), `review` (a person judges it), or both (`auto; review`: a script checks part, such as presence, and a reviewer judges the rest).
  - Other tags scope a check: `pathways`, `pillars`, `pillars-exam`, `pillars-project`, `8w`, `14w`, `capstone`, `100`–`400`. An untagged check applies wherever the standard applies.
  - An indented sub-line is part of the check above it. A plain paragraph after the list is a cross-reference ("See …").
- **`## Recommended`:** good practice, not checked.
- **`# Open Item(s)`:** questions still pending. Don't build against them.

## Prescribed by templates, not by standards

Some course components are fixed by other teams' templates, and IDs only make room for them and count their points:

- **Career milestones:** the lineup and point values come from the Universal Career Milestone Tracker (see Point Allocation).
- **Onboarding:** the activities come from Academic Operations' current guidance; they total 50 points (see Onboarding Unit).

The standards say that these are present and accounted for. They don't restate what they contain.

Course plan templates live in `course-templates/` (see its README), separate from the standards.

## Lab courses

A lab course is a Pillars course whose labs come from an outside lab vendor (SI). The vendor supplies the lab activities, sets their points and grades them per question, so lab activities have no Steps and no rubrics. Total Points, Three-Heading Structure, Learning Outcome Assessment Frequency and Right-Sized Rubric exempt lab courses.

## Where the wording comes from

Every check is word for word from a source, or from one of Laura's recorded rulings. `scripts/build.py` fails if it isn't.

- `sources/notion/`: the Notion Catalog as ported (2026-11-30).
- `sources/revision-spec/`, `sources/kate-pillars/`, `sources/workbench/`, `sources/july-templates/`: the other documents folded in, frozen.
- `sources/rulings/`: every decision, dated, in Laura's words.
- `CHANGELOG.md`: what changed and when. `docs/process.md`: how the repo was built, and what's still parked.

Guiding principles behind the standards: `docs/principles.md`.

Owner: Laura Fontanills (Learning & AI).
