<!-- Frozen copy of Workbench (coursedev plugin) dev/docs/pillars-port-conflicts.md, as synced 2026-12-02. Do not edit. -->

# Conflicts: workshop docs vs repo standards (unresolved — decide before binding)

**When to read this:** you are wiring the workshop-derived Pillars references into the plugin and need to know where they contradict `standards/standards.md` or existing plugin docs. None of these are resolved here; each needs an owner ruling.

Workshop paths are relative to `/Users/samuel/Desktop/Mucking/projects/coursedev/process/profiles/pillars/`; repo paths to `/Users/samuel/Desktop/Mucking/projects/hacking/repos/coursedev/`.

---

## C1. Bank storage format and schema

- **Workshop** `question-bank-architecture.md:22`: "Bank lives at `{COURSE}/question_bank.csv`. Mirror to Google Sheets for SME review per course need." — with snake_case columns (`question_id, unit, outcome_id, additional_outcomes, clo_id, tier, allocation, ...`, lines 34–48) and a MAP-forward-compatible `outcome_id` column (lines 159–163).
- **Repo** `skills/build-course/SKILL.md:364`: "a central per-course **question bank** at `{course_dir}/data/master-questions.xlsx` (with sheets for `Multiple Choice`, `Short Answers`, `Long Answers`, matching the schemas in `templates/source/exam-question-bank.xlsx`)" — Title Case columns (`Q-ID, Unit, KLO, Allocation, ...`), enforced by `scripts/check_question_bank.py:88-110`.
- The new `question-bank-discipline.md` follows the repo xlsx schema (the plugin's operative one). The workshop CSV schema, its `outcome_id`/MAP forward-compatibility design, and its `grading_notes`/`status`/`source` columns have no repo equivalent — if any of that is wanted, it's a schema change, not a doc port.

## C2. What "Tier" means

- **Workshop** `question-bank-architecture.md:39`: "In our schema, `tier` is the section-type — i.e. which exam section the row would belong in. We do NOT use a separate 'scaffolding tier per act' column. Scaffolding evolves naturally across the unit sequence ... and is captured by `exemplar-annotations.md`, not by a per-row column."
- **Repo** `skills/build-course/SKILL.md:546`: "The act the unit sits in determines the scaffolding tier (Act 1 → Tier 1, Act 2 → Tier 2, Act 3 → Tier 3 per `standards/standards-architecture.md`)."
- Same word, two meanings (exam-section type vs scaffolding level by act). The bank's `Tier` column on SA/LA sheets reads as section-type; SKILL.md's Phase 6 step 4 tells the conductor to set tier by act. A builder following both will corrupt the column.

## C3. Allocation × Question Type matrix divergences

Three-way disagreement between workshop, standards, and the shipped validator (`scripts/check_question_bank.py:55-88`):

- **Essay in quizzes.** Workshop `question-bank-architecture.md:89`: Quiz = "`multipleChoice`, `trueFalse`, `numerical`, `matching`, `multipleAnswer` (auto-gradable only)" — no essay. Repo `standards/standards.md:322`: "Quizzes are restricted to auto-gradable types only" yet its own table at :333 lists "Essay ... Use sparingly in quizzes" (standards.md is internally tense here). The validator allows `essay`/`essayQuestion` for Quiz ("Plus essay sparingly").
- **Numerical in problem sets.** Workshop `question-bank-architecture.md:90`: Problem Set permits "`numerical` (when shown-work is uploaded separately)". Validator's Problem Set set is `essay, essayQuestion, fileUpload, shortAnswer, longAnswer` — no numerical.
- **MC rows in walkthroughs.** Workshop `question-bank-architecture.md:52`: MC rows are "allocation: Quiz, Exam Bank; never Problem Set, never Walkthrough". Validator: Walkthrough allows any type including `multipleChoice` ("any question type can be the subject of a walkthrough"). `SKILL.md:399` says only "Quiz / Exam Bank only — never Problem Set" (silent on Walkthrough).

The new `question-bank-discipline.md` documents the validator's matrix (what actually gates), not the workshop's.

**Numerical-in-problem-sets RESOLVED 2026-09-09 (Samuel's math tier convention):** a math problem set is a shown-work UPLOAD (`fileUpload`/`showYourWorkRequired`), never a bare auto-graded `numerical` field, so the validator's exclusion of `numerical` from Problem Set is correct and aligned, not a defect. The Small/Medium/Large tier layer (now in `question-bank-discipline.md`) is the governing convention. The essay-in-quizzes and MC-in-walkthroughs sub-points remain informational (validator is the floor).

## C4. Walkthrough sizing: per-unit vs per-question-type

- **Workshop** `unit-structure.md:35` and `lecture-notes-format.md:18`: "Walkthrough scripts per teaching unit (**6 problems**, 10–20 min video)" / "6 problems per unit (typically 4 SA + 2 LA)".
- **Repo** `standards/standards.md:295` (LD-PIL-14): "For each distinct question type in the AI-generated exam, provide **4–5 worked examples**. One per question type is designated for video walkthrough (P1 courses only)"; echoed at `skills/build-course/SKILL.md:612` ("Walkthrough allocation: 4–5 worked examples per question type per LD-PIL-14").
- These describe different deliverables sized on different axes (6 per unit vs 4–5 per question type, video for all courses vs "P1 only"). The workshop's 6-problem video walkthrough is the operational practice (ECONM I exemplar); LD-PIL-14 reads as the worked-examples resource page. Needs an owner statement of how they relate.

## C5. Lecture notes: which courses produce them

- **Workshop** `lecture-notes-format.md:5-8` / `unit-structure.md:36-38`: lecture notes are mandatory per teaching unit for **conceptual** courses; math/quantitative courses (CALC, LINALG, DIFFEQ, DISC-MATH) produce walkthrough scripts only, "no lecture notes initially".
- **Repo** `skills/build-course/SKILL.md:630-653, 681`: lecture notes are "Exam-Primary only" and the Phase 8 per-unit deliverable list includes `lecture-notes.docx` "One or more per unit" — with no math-course carve-out.
- A math exam-primary course built strictly per SKILL.md produces lecture notes the workshop design (aligned with Greg) says not to produce.

## C6. Math courses: no secondaries vs LD-PIL-15 progress quizzes

- **Workshop** `unit-structure.md:50` (math simplification, "Per Samuel's design (aligned with Greg)"): "**No secondary assessments** (no quizzes, no discussions except U1 light intro)".
- **Repo** `standards/standards.md:314` (LD-PIL-15): "At minimum, every third unit must include a progress quiz drawing 1–2 questions from prior units alongside current unit content."
- Direct contradiction for math exam-primary courses. Either LD-PIL-15 gets a math exception in standards.md, or the math simplification adds progress quizzes.
- **RESOLVED 2026-09-09 (Samuel):** LD-PIL-15 wins — math courses get the every-third-unit progress quiz too. The "no secondaries" math design is retired in favor of the standard. `exam-unit-layer/reference/unit-structure.md` updated; the only remaining math carve-out is "no other secondaries" (no discussions beyond a light U1 intro, no extra quizzes).

## C7. Exam section count: exactly 3 vs 3-or-4

- **Repo** `standards/sanity-activity-conventions.md:129`: "Every Rize exam has exactly **3 sections** matching this pattern"; `standards/standards.md` LD-PIL-21 likewise folds the PLO long-answer into Section 3.
- **Workshop** `exam-sanity-convention.md:101-108`: "Pillars exams use 3 **or 4** sections ... **(Final exam only) Synthesis Question** (fileUpload, points 15-25) — MATHS II does this explicitly. Other courses fold the synthesis into the Long Answer section. ... Either pattern is fine."
- Live MATHS II data has 4 sections; the repo convention forbids it. Decide whether the 4-section synthesis variant is legal or a migration target.

## C8. Unproctored midterm doc type (`exam` vs `quiz`)

- **Workshop** `exam-sanity-convention.md:18`: "Learn's exam UI auto-renders a 'This exam will be proctored through HonorLock' callout box for any `_type=="exam"` doc, regardless of the doc's own description text. There is no `proctored` boolean on the exam schema to suppress this." Hence :27-29: unproctored midterms are built as `_type:"quiz"` (MATHS II/V, ECONM-II do this).
- **Repo** `standards/sanity-activity-conventions.md:104`: "CHEMY I has two exam docs: a midterm in Unit 5 (90 min) and a final in Unit 14 (120 min)" — the exemplar the import skill mirrors; `skills/import-to-sanity/SKILL.md:261`: "For exam docs (Unit 7 midterm, Unit 14 final per Pillars convention), build the three-section structure...".
- Per `standards/standards.md:247` (LD-PIL-10) midterms are "Unproctored. Treat as a high-stakes practice run, not a security checkpoint." If the workshop's HonorLock-callout finding still holds in Learn, the repo's midterm-as-`exam` pattern shows students a proctoring notice on an unproctored midterm. Verify the callout behavior in current Learn, then pick one convention.
- **RESOLVED 2026-09-09 (Greg's PR #46 review, confirmed against the live schema):** the exam type HAS a required `proctored` boolean (37 live exams carry `false`, 0 lack the field). The workshop's premise was wrong, so the quiz workaround is retired: every administration is an `exam` doc, midterms `proctored: false`. Still to verify on the first unproctored midterm published this cycle: whether Learn hides the callout when the flag is false. Same review: `honorlockPassword` is required on every exam; the "null-and-patch-later" advice is retired (13 published exams carry null via API writes and are invalid).

## C9. Exam per-question point values: fixed vs observed ranges

- **Repo** `standards/standards.md:449-452` (LD-PIL-21): fixed 2 / 6 / 15 points for AG / SA / LA, 24 items, 120 raw. `standards/sanity-activity-conventions.md:135`: Section 3 "2 (midterm) – 4 (final)" questions at "15–20 pts each"; CHEMY final SA section sums to 26 raw.
- **Workshop** `exam-sanity-convention.md:103-106`: observed AG "points: 2-10", SA "points: 5-10", LA "points: 10-15", synthesis "15-25".
- LD-PIL-21 is the generation target; live courses vary. Fine as-is for reading existing courses, but a builder must not treat the observed ranges as license — new builds follow 2/6/15.

## C10. Midterm raw-point sizing

- **Workshop** `question-bank-architecture.md:120`: "One midterm administration: 12–15 AG + 4–5 SA + 3 LA = ~21 items / **93–105 pts**."
- **Repo** `standards/standards.md:467`: midterms are "typically **100–200 raw points**".
- Overlapping but not identical; the workshop's item mix is more specific than anything in standards. Harmless until a validator enforces one of them.

## C11. Validator reality vs workshop claims (informational)

- **Workshop** `question-bank-architecture.md:194-217` claims `lib/coursedev/check_question_bank.py` checks tier vocabulary, outcome coverage, the WB-EXAM-CEILING difficulty rule, pool targets, and point integrity, with a course-code CLI.
- **Repo** `scripts/check_question_bank.py` (different tool, `--course/--xlsx` CLI) actually checks: per-row structural fields, allocation × type, scenario-tag uniqueness per unit, exam-pool composition bands (`PER_ADMIN_TARGET` at :296 uses LA=4 combined — it cannot verify the 1 PLO-mapped LA subtarget), problem-set sizing/mix, and cross-exam Q-ID dedup. It does **not** check point values (`EXAM_POINTS_BY_TYPE` at :289 is defined but never used), tier vocabulary, KLO-coverage completeness, or WB-EXAM-CEILING.
- The new `question-bank-discipline.md` describes the repo script's real behavior. Gaps worth backlog entries: WB-EXAM-CEILING mechanical check, points check, LA-PLO subtarget.

## C12. Workshop-internal: U7 "no resources" vs the prep-page pattern

- `unit-structure.md:26-27`: "U7 (Midterm): Exam only. Same 3-section structure as final. **No resources, no PS.**"
- `exam-sanity-convention.md:46-55`: every observed exam unit carries a "Before Your Midterm/Final" `resource` prep page, and optionally an Overview and Formula Sheet (PHYSC I has 4 resources in U7).
- Ported docs read "no resources" as "no new instructional resources"; the prep page is standard. Flagging because the literal texts contradict.

---

## Workshop TBDs / open questions worth carrying forward

1. **Eight SME questions before any exam push** (`exam-sanity-convention.md:189-202`): midterm proctored? open/closed book? time limit? HonorLock password now or patch later? calculator type? scratch paper? formula sheet? AI-policy phrasing? — deliberately unresolved per-course variance; kept as the pre-push checklist in the ported `exam-sanity-convention.md`.
2. **Which P1 courses get lecture videos** (`unit-structure.md:15`): "Lecture (P1 only). TBD which P1 courses receive these." Still undecided anywhere in the repo.
3. **Practice exams in Sanity** (`exam-sanity-convention.md:187`): convention is separate `_type=="resource"` docs, but ECONM-II's practice exams were never pushed — the convention has one confirming course (MATHS VIII), not a fleet.
4. **`assignmentGroup` on exam docs** (`exam-sanity-convention.md:69`): "MATHS II sets this; PHYSC I leaves it null. Set when you can." Repo `sanity-activity-conventions.md` says exam `assignmentGroup` is auto-set/read-only — verify against the live schema before anyone "fixes" nulls.
5. **Repo standards' own pending list** (`standards/standards.md` Appendix A) already tracks final-exam scaling, skills framework, spaced practice, AI stoplight, office-hours reframe, and the Course Topics layer — nothing in the ported docs may build against those.

## C13. Build order: bank-by-unit (Build Guide 4E) vs exam-first (LD-PIL-13, Samuel's lock ladder)

- **Build Guide 4E §4.1:** "The reason you will be building **by unit** and not **starting with the final** is that you will generate the master question bank of questions unit by unit, and then select from the resulting bank for the final exam." Units generate the bank; exams assemble last.
- **Repo `standards/standards.md` LD-PIL-13:** Topics → PLOs/CLOs → "Exam Generation… sets the assessment target **before unit build begins**" → Worked Examples → "Unit Build: Back-solve unit structure from exam." Exam target first, units back-solved.
- **Samuel's ruling (2026-09-08, encoded in exam-builder's lock ladder):** KLOs locked → bank locked → exams locked → units. Matches LD-PIL-13's direction, not 4E's.
- **RECONCILED in the tool (2026-09-09), pending Greg's confirmation:** the ladder now locks the exam's DESIGN first (KLO map → bank shape as stub rows → exam blueprints naming which rows fill which slots) and lets item PROSE fill unit by unit exactly as 4E prescribes; exam docs are assembled from the blueprint once their rows carry prose. Both documents are satisfied: LD-PIL-13's "assessment target before unit build" by gates 1–3, 4E's "generate the bank unit by unit" by gate 4. Also folded in Greg's 4E comment that exam items are selected, not randomly sampled. Greg has not yet seen this reading; the Build Guide's 4E §4.1 sentence should be revised to match when he does.

## C15. `Tier` vocabulary (found 2026-09-09)

- **Team template + Build Guide 4E:** `Tier` = `Foundational` / `Applied` (scaffolding destination: walkthroughs vs assessments).
- **Repo, until 2026-09-09:** `question-bank-discipline.md` said Tier = exam section type (SA/LA), following the old workshop doc; `build-course` says scaffolding tier by act.
- **Resolved in the tool:** Foundational / Applied, per the template the team actually uses. The validator never checked Tier values, so no code change. `build-course` (CLI) still carries the by-act language; fix on its next touch.

## C16. Career Milestone points (found 2026-09-09)

- **Build Guide 3E review point 2:** CMs "placed in units 3 and 7 and are worth 25 pts each." **LD-PIL-11:** U3 + U7–9 window, no points.
- **Repo, until 2026-09-09:** plan-builder said no published Pillars CM value exists and asked cold.
- **Resolved in the tool:** propose 25 + 25 in U3/U7 citing the Guide, ID confirms. Belongs in LD-PIL-11 as a number if Greg agrees.

## C17. Quiz cadence and the activity cap (docs item, tool follows standards)

- **Build Guide Core Attributes:** "2 activities per unit, max (not inc. quizzes)"; quizzes "at least every few units."
- **LD-PIL-09 / LD-PIL-15:** only PROGRESS quizzes are exempt from the two-activity cap; a progress quiz every third unit.
- The tool follows standards.md (standards win over the Guide). The Guide's parenthetical should read "not inc. progress quizzes" and name the every-third-unit rule when next revised.

## C18. Project-primary Pillars: Kate's S27 guide and sheet vs the April LDS (found 2026-09-11)

The tool follows Kate's guide and sheet for project-primary courses (the operative S27 process, locked by Steven 2026-09-11). Each divergence is said once to the ID; all are Greg's to fold into the LDS.

| Item | `standards/standards.md` (April, re-blessed by Greg 2026-09-08) | Kate (Build Guide `1UMA2…` / sheet `1VYSvZ…`) |
|---|---|---|
| Proposal / Draft / Submission units | LD-PIL-07, App. B: U10 / U11 / U13 | U9–10 / U12 (or U11) / U14 |
| Async Fair | LD-PIL-07/09: required, U14 | optional secondary, U14, 25–60 |
| Act 3 budget | LD-PIL-08: 150–300 | sheet target 250–400 |
| Arc total | LD-PIL-08: ≤400, scope "proposal + draft + submission + async fair" | 200–400 (adds a floor); scope ruled 2026-09-14 (Steven): anything that is final project prep, feeder assignments included |
| U14 fair discussion | LD-PIL-17 stagger (posts U N, replies U N+1) has no U14 case | ruled 2026-09-14 (Samuel): posts and replies both inside U14 |
| PLO pick / Bloom's floor on legacy syllabi | LD-PIL-03, LD-PIL-04 | moot for new S27 syllabi (Steven, 2026-09-14); a legacy syllabus raises it once |
| Midterm checkpoint points | none | 100–150, formats enumerated |
| Stage points | none | guide 40–50 / 90–120 / 150–250; sheet 80–150 / 100–200 / 150–250 (Kate's two docs disagree; sheet wins, aloud) |
| ≤5 units with a secondary | LD-PIL-09 states it under exam-primary only | applied to project courses |
| CM points | LD-PIL-11: units only | MyCareer 10 (U3) + ROI Journey 20 (U8) |
| Onboarding | Unit 1 | 40 in U1 + 10 in U2 |
| KLOs | LD-PIL-20 titled exam-primary, 35–55 | required for project courses, no count |
| U13 | Submission | revision window |
| Reading guide / method page | absent | required every teaching unit / when a skill is introduced |
| Exam-vs-project default | LD-PIL-02 Rule 1: follow what most universities do | S27 guide: "lean towards project-based final assessments where possible" (classification-loader still applies Rule 1; the S27 lean is the ID's call at the SME meeting) |

Also: Kate's Practice Exam standard (graded 10-pt exam doc, U11, simulated proctoring) is the Honorlock technology check already in `exam-sanity-convention.md`, now with a standard behind it; the ungraded content practice exam (resource doc, review unit) remains a separate thing.

## C20. Video documents: Steven's Rize SME Scripts spec replaces Greg's 9/09 format and the 9/14 corpus rules (2026-09-17)

Steven (Greg/Steven/Samuel DM, 2026-09-17): "Replace the existing guidance with this," pointing at his `/rize-sme-scripts` skill, iterated with Joel on Pathways work. The Workbench now carries his spec verbatim (`skills/video-scripts/reference/sme-scripts-spec.md`) and `video-scripts` feeds it. Three things it overrides, recorded so nobody rediscovers them:

| Item | Before (Greg 9/09 format + C19 corpus rules) | Steven's spec (governs) |
|---|---|---|
| Lecture length | 450–900 Say-column words (4–6 min), from the six 70%+ watch-rate S26 courses | 2,900–3,400 words total, 1,200–1,600 in the Say column; Say cells two to five sentences, median ≥35 words. He names the S26 documents (BIOLG VI, CHEMY I, MATHS VIII) as the superseded format. **Open for Greg/Steven:** the shorter high-watch lectures are the only outcome-linked evidence we hold; if watch rates on the new longer format come in lower, this is the first place to look. |
| Instructor Reference blocks | Key points (flat bullets) + Key terms + Illustration; italic Transition lines between concepts | Nested numbered directives with sub-bullets; Key terms optional; no Illustration; no transition; no time estimates; no meta line |
| Walkthrough | Six problems, Problem / Worked Solution / Key Points / Teaching Notes, opened by Joel's four header sections (9/11) | Demonstrations `WT-U#-## \| Tier` with a one-line goal and numbered bold-lead steps; no header block (Joel co-authored this version, so the 9/11 header ask is treated as absorbed). Pillars gloss of the tiers is the Workbench's addition, said in `video-scripts`. |

Also: render via python-docx with explicit borders (pandoc's docx has none); the spec's five scripts ship in `skills/video-scripts/scripts/`. Repo exemplars under `research/exemplars/unit-deliverables/{lecture-notes,walkthroughs}/` are kept as history and marked superseded; `video-scripts` does not load them.

## C19 (informational, superseded by C20). Video documents: Greg's format prompt vs the high-watch corpus (found 2026-09-14)

Joel's six 70%+ watch-rate courses (BIOLG VI, HISTY IX, PSYCH I, MATHS VII, CHEMY I, BUSNS XIII; sent via Steven 2026-09-14) are all in Greg's Instructor Reference + Detailed Example format, so no format conflict. Three places where the corpus and the written rules differ, and how the tool resolves each:

| Item | Written rule | Corpus | Tool's resolution |
|---|---|---|---|
| Lecture Close naming the assignment | Greg's prompt: no "assessment references" | PSYCH I and HISTY IX Closes name the problem-set task plainly ("Problem 4 of the problem set") | Read the exclusion as codes and mappings (KLO/CLO ids, bank ids); the plain task name is allowed in the Close, matching Joel's header item 3. Greg to confirm or overrule. |
| Walkthrough problem count | video-scripts: 6 per unit (LD-PIL-14: 4–5 worked examples per question type) | MATHS VII 6, CHEMY I 5, BIOLG VI 6, BUSNS XIII **1** (a tool-parallel problem run in three scenarios, every unit) | Six is the default; the single tool-parallel problem is an allowed shape when the unit's skill is operating a tool (Joel's "Tool steps" non-empty). |
| Lecture length | none written | 450–900 spoken words per lecture, one to three lectures per unit; BIOLG VI later re-cut its units into two or three shorter lectures | Binding size rule added to the reference and enforced by `scripts/check_video_scripts.py`. |

Also observed, not a conflict: every corpus document still carries KLO/CLO codes and bank ids in headers; the tool's no-codes rule stands (the codes are metadata the SME never needs).

## C14 (informational). Spine rules present in the AI Prompts pipeline but absent from repo standards

Found 2026-09-08; now carried operationally in `skills/exam-builder/reference/klo-spine.md`, but none are LDS text: exactly-1 CLO per KLO; 4–7 KLOs per CLO with hard cap 9; every KLO assigned to exactly one unit; the per-unit KLO ramp (U1 ≤1 · U2 2–3 · U4+ 3–5 · midterm/U13/U14 none); topic↔KLO coverage; and the Exam Design first-half/second-half sourcing rules. If these are meant to bind, they belong in standards.md (Greg's lane); until then they are pipeline doctrine the tooling enforces with attribution.
