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

## What's in a Rize course

A short map for IDs. Each rule lives in the standard linked here; this section doesn't restate them.

### Every course

- **Shape.** 14 units, not weeks, so the same course runs on 14-week and 8-week calendars ([Course Structure](standards/course-structure.md)). Units are grouped into acts ([Act Structure](standards/act-structure.md)).
- **Points.** Exactly 1000, extra credit excluded ([Total Points](standards/total-points.md)). Lab courses are the exception.
- **Fixed components.** Onboarding (50 points, from Academic Operations; [Onboarding Unit](standards/onboarding-unit.md)) and career milestones (from the Universal Career Milestone Tracker, placed within its unit windows; [Point Allocation](standards/point-allocation.md)). Neither counts toward the two-activity cap ([Unit Activity Cap](standards/unit-activity-cap.md)).
- **Outcomes.** PLOs and the CLOs that build them (Pillars: one PLO, up to eight CLOs). Every PLO and CLO is assessed by at least two graded items ([Learning Outcome Assessment Frequency](standards/learning-outcome-assessment-frequency.md)). KLOs are required in exam-primary Pillars courses and recommended in other courses with quizzes or knowledge checks ([Learning Outcomes](standards/learning-outcomes.md)).
- **Activities.** Assignments and discussions use Turn In, Context and Steps ([Three-Heading Structure](standards/three-heading-structure.md)) and carry a rubric on the 6-level or 3-level scale ([Right-Sized Rubric](standards/right-sized-rubric.md)). Quizzes are auto-graded and never single-attempt ([Quiz Policies](standards/quiz-policies.md)). All graded work is individual ([No Group Work](standards/no-group-work.md)), and no student is required to share work outside the course ([No Required Public Sharing](standards/no-required-public-sharing.md)).
- **Resources.** The smallest set that lets a student succeed with effort ([Resource Sufficiency](standards/resource-sufficiency.md)), choosing the least build that does the job ([External over Custom](standards/external-over-custom.md)).

### Pathways

- **Four acts** anchored to the registration calendar: Units 1–2, 3–6, 7–9, 10–14 (Capstone courses use three).
- **The final project is the spine.** It produces an original, portfolio-worthy deliverable that assesses every PLO and at least three CLOs ([Final Project: What It Is](standards/final-project-what-it-is.md)); its stages total 200–400 points ([Point Allocation](standards/point-allocation.md)); it runs through four touchpoints with time for feedback between them ([Final Project Milestones and Feedback Cadence](standards/final-project-milestones-and-feedback-cadence.md)); and the course is built backward from it ([Backwards Design](standards/backwards-design.md)).
- **Exams** appear only in certification-prep courses such as ASM and CFP ([Exam Use](standards/exam-use.md)).
- **Templates** by course type (Intro 100, Fun 200, Advanced Prereq, Advanced Elective) are in `course-templates/pathways-course-plan.md`.

### Pillars

- **Classified** as exam-primary or project-primary before planning, following what most partner universities do ([Course Classification](standards/course-classification.md)). Each course names a primary instructional resource: a textbook, OER or video series ([Primary Instructional Resource](standards/primary-instructional-resource.md)).
- **Exam-primary:** a midterm (Unit 7, unproctored), the universal Practice Exam (Unit 11) and a proctored 120-minute final (Unit 14) ([Exam Use](standards/exam-use.md), [Practice Exam](standards/practice-exam.md), [Act Structure](standards/act-structure.md)); problem sets with answer keys ([Problem Set Structure](standards/problem-set-structure.md)); worked examples for each exam question type ([Exemplars](standards/exemplars.md)).
- **Project-primary:** Proposal (Unit 9 or 10), Draft (Unit 12) and Submission (Unit 14), with an optional Async Fair ([Act Structure](standards/act-structure.md)). The Pathways final-project standards apply.
- **Templates:** `course-templates/pillars-course-plan-exam.md` and `course-templates/pillars-course-plan-project.md`.

### Lab courses

A lab course is a 1-credit Pillars co-requisite that runs alongside a lecture course (General Chemistry I Lab alongside General Chemistry I). Its labs are licensed from Science Interactive (SI) and delivered through SI's platform. SI supplies the lab activities, sets their points and grades them per question, so lab activities have no Steps and no rubrics. Total Points, Three-Heading Structure, Learning Outcome Assessment Frequency and Right-Sized Rubric exempt lab courses. The build itself follows the Lab Course Build Guide.

## Where the wording comes from

Every check is word for word from a source, or from one of Laura's recorded rulings. `scripts/build.py` fails if it isn't.

- `sources/notion/`: the Notion Catalog as ported (2026-11-30).
- `sources/revision-spec/`, `sources/kate-pillars/`, `sources/workbench/`, `sources/july-templates/`: the other documents folded in, frozen.
- `sources/rulings/`: every decision, dated, in Laura's words.
- `CHANGELOG.md`: what changed and when. `docs/process.md`: how the repo was built, and what's still parked.

Guiding principles behind the standards: `docs/principles.md`.

Owner: Laura Fontanills (Learning & AI).
