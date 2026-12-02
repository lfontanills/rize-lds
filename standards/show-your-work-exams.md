---
title: Show Your Work (Exams)
section: §2 Activities & Assessments
subsection:
- Quizzes & Exams
owner: learning-and-ai
status: null
classification: Design Standard
applies_to:
- Pathways
- Pillars
cross_cuts: []
applies_to_objects:
- exam
pipeline_links: []
notion_url: https://app.notion.com/p/3a00538d038381499a91d33527366dcb
notion_last_edited: '2026-07-17T19:56:20.187Z'
---

# Standard

> Any exam question whose prompt requires students to show their work has the Show Your Work toggle enabled, and Show Your Work sections are placed last in the exam. The toggle is the sole work-submission mechanism — it supersedes the legacy Work Submission / Upload Your Work pattern; never ship both.

## Why

The toggle drives a dedicated work-capture screen in the exam UI. The platform requires that once Show Your Work begins, it continues through the end of the exam, so a SYW section anywhere but last forces every later question into SYW mode. Platform mechanics live in the Build Guide.

## What compliance looks like

- **Default.** Every prompt that says "show your work" has the toggle on — and every toggled question's prompt actually asks for work. {auto; review}
- **Default.** SYW questions sit in the exam's final section(s); read in exam order, toggle states form one unbroken block of "on" ending at the last question. {auto}
- **Default.** No Work Submission / Upload Your Work sections, and no File Upload questions doing work-submission duty. {auto}

## Cross-cuts

- None

## See also

- [Building Quizzes and Exams](https://app.notion.com/p/3730538d0383803094c3cfebec869958) → Show Your Work (exams only)
- [Quiz Policies](https://app.notion.com/p/36e0538d038380b5b2a4fc0dbf4a031c)

---

# Open Item(s)

- On hold (Laura, 12/2): the level of the placement check (Required or Default) and this standard's blank status wait until Laura checks Psyque's current state.
- **Interim:** toggle verified in Rize Future only (reference build: CHEMY I); production rollout pending. Eleven published exams predate the toggle — prompts say "show your work" with no toggle — and need conversion.
- The toggle currently removes the Question Type option entirely; if that platform behavior changes, revisit the "sole work-submission mechanism" language.
