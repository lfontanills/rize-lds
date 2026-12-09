# Rulings, 2026-12-09 (Laura Fontanills): rules living outside the standards

Source: Samuel Wachtel's "Phantom Standards First Pass" (2026-12-07), which read about 20 documents IDs and Workbench use against this repo at commit 24ff1a7. Decisions worked through with Claude on 2026-12-09; the full log is in the Rize Tool Reviews project (`standards-repo/phantom-standards-decisions.md`).

## KLOs

- Scope. Laura: KLOs' "purpose are to build exam and quiz questions. So project courses (inc. pathways) don't need a defined #, but they are useful for identifying knowledge check points in all courses." Hard required in exam courses, recommended and looser in project courses. Laura: "My call"; Greg gets an FYI.
- Summary, wording drafted by Claude from the ruling: "KLOs (Knowledge-Level Objectives) are discrete, observable units of knowledge derived from CLOs, used to build exam and quiz questions. Exam-Primary courses require them; other courses may define them for their quizzes and knowledge checks."
- Learning Outcomes, check, Default, auto, pillars-exam: "Exam-Primary courses define KLOs, documented in the LO Map sheet of the course plan." (Replaces "KLOs are documented in the LO Map sheet of the course plan.")
- Learning Outcomes, check, Default, auto, any course with KLOs. Laura accepted a new automatic check: "Each KLO maps to exactly one CLO."
- Learning Outcomes, coverage. Midterm plus final carry about 25-30 auto-graded questions against a 35-55 KLO template default, so exam-only coverage can't pass. Laura: "Exams plus quizzes". Check, Default, auto, pillars-exam: "Each KLO is assessed by at least one auto-gradable question in the course's graded exams or quizzes. The Unit 11 Practice Exam does not count." (Replaces "Each KLO is assessed by at least one auto-gradable exam question.")
- Learning Outcomes, Recommended, pillars-project and pathways: "A course with quizzes or other knowledge checks defines KLOs for the knowledge those questions assess. No minimum or maximum count."
- 35-55 KLOs per course. Laura: "Yes default only in exam template". A template default, not a check (already absent from this repo).
- Quiz Question Design, check, Default, auto, wording drafted by Claude from the ruling: "Every question is mapped to at least one learning outcome. Questions map to KLOs where the course defines them, and to CLOs otherwise." (Replaces the 12/4 exam-primary/all-other-courses split.)

## Templates

- Onboarding template. Laura: "Mine: update the note now". Keep the link to Academic Operations' Fall 2026 doc and note it is the newest version (the Spring 2027 spec sheet is blank); confirm with Academic Operations, not as a blocker.
- Project template. KLOs are recommended, not required (see KLOs above).

## Unit Activity Cap

- Onboarding. Laura: "Exempt it wherever Ac Ops places it". Academic Operations' Fall 2026 guidance puts the onboarding survey in Unit 2.
- Career milestones. Laura: "Exempt, but watch the workload". Not counted as an item, but the ID balances the unit with the milestone in mind.
- Summary, wording drafted by Claude from the rulings: "No unit contains more than two substantive graded activities. Onboarding items, wherever Academic Operations places them, and career milestones are excluded from the count."
- Cross-reference paragraph: "Onboarding items, wherever Academic Operations places them, and career milestones are exempt from the two-activity-per-unit cap." Replaces the sub-line "Unit 1 onboarding items (Academic Operations bundle) are counted separately from the cap."
- Check, Default, review: "When a unit carries a career milestone, the ID balances the unit's points and student time with the milestone in mind."

## Resource Naming

- Recurring video titles. The baselining sheet requires "Unit XX Walkthrough" / "Unit XX Lecture". Laura: "Series label plus topic". Sub-line under the no-positional-names check, wording drafted by Claude from the ruling: "Exception: a recurring video series (walkthroughs, lectures) may lead with a series label, provided the topic follows: Unit 05 Walkthrough: Equilibrium."

## Act Structure

- Pathways final-project placement by unit. Laura: "Leave it to the template". No change; Final Project Milestones and Feedback Cadence governs spacing.

## Activity Naming

- Extra credit prefix (baselining sheet, ExtraCredit_Titles). Laura: "This is fine but would be better dealt with via a UI fix. Make it standard for now, then add a note for me to ask engineering/design about it later". Sub-line, wording drafted by Claude: "Exception: extra credit activities start with Extra Credit: — Extra Credit: Industry Interview Reflection."
- Proctoring labels in titles (Notion Building Quizzes and Exams). Laura: "Yes, add to Activity Naming". Check, Default, auto: "Exam titles carry no proctoring label such as [HonorLock]; the exam's proctoring setting shows it."

## Held

- Proctoring for Pathways cert-prep exams (ASM, CFP). Laura: "Leadership's call: hold".

## Point Allocation

- Program scope. Point Allocation now applies to Pillars for the lines below; its other checks stay Pathways-only (tagged).
- Career milestones (decision 1c). Laura: the carveout applies to Pillars "wherever the tracker assigns CMs". The existing check is untagged, so it now covers Pillars.
- CM placement. Laura: "Place within a window as default. If IDs want to deviate from windows, they ask Francesca." and "My call; just tell her". Check, Default, auto: "Each career milestone sits within the unit window the tracker gives it, unless Francesca approves another placement."
- Final-project points (candidate 19). Laura: the 200-400 rule is a standard and extends to Pillars project courses. Tags: pathways; pillars-project.
- Low-stakes activities worth less (candidate 20). Laura: "extend to pillars". Check untagged (both programs).
- Points in student copy (candidate 26). Laura: "Avoid points in student copy (use UI, but it's default to avoid discrepancies)." Check, Default, review: "Avoid printing point values in student copy; the platform shows them."
- The course plan retires (contradiction A). Laura: "The course plan retires." The Required match check drops it: "Point values match across the assignment description and the LMS gradebook." Pathways only for now; extending it to Pillars and to time, proctoring and book policy is held (candidate 24).
- Student-facing CM name. Laura: "Already covered" by the internal-vocabulary rule; the name itself is Francesca's.

## Program scope (decision 1)

- Total Points. Laura: apply to Pillars "with lab exception". Sub-line, wording drafted by Claude: "Exception: lab courses, whose lab points are set by the lab vendor."
- Onboarding Unit. Laura: "Yes, apply to Pillars".

## Exams and problem sets

- 120-minute final (decision 3). Laura: "Add to Exam Use as a standard" and "Drop the accommodations sentence". Check, Default, auto, pillars-exam: "The final exam has a 120-minute time limit."
- Midterm format (candidate 7). Laura: "Accept". Check, Default, review, pillars-exam: "The midterm uses the final exam's format."
- Worked examples (candidate 7). Laura: "Accept". Exemplars sub-line: "Each worked example comes with at least one practice problem."
- Problem Set Structure summary. Laura: "describe the Sanity type". Summary, wording drafted by Claude: "Problem sets are a Pillars-specific assignment subtype, built with the CMS's problem-set document type: instructions, problems students answer with their work shown, and an answer key that only instructors see."
- Answer-key deduction rules (candidate 10). Laura: "that's fine". Checks, Default, review, pillars: "In quantitative courses, one error costs one deduction: later work that correctly carries an earlier error forward loses no further points." and "In quantitative courses, an answer that carries the problem's own rounding forward, or starts from a displayed rounded value, earns full credit."
- Distractors (candidate 5). Laura: "distractors plausible is ID judgement but good standard to live with or near comments standard". Quiz Question Design, check, Default, review: "Distractors are plausible."

## Lab courses

- Laura: "Standing exception in the standards". Three-Heading Structure and Learning Outcome Assessment Frequency, cross-reference paragraph: "Lab courses are exempt: their activities and grading come from the lab vendor. See the README's definition of a lab course."

## Final project and backwards design (candidates 19-21)

- Laura: the final-project rules "are standards" and the Pathways-only standards "extend to pillars project courses". Final Project Milestones and Feedback Cadence, Final Project: What It Is and Backwards Design now apply to Pathways and Pillars project-primary courses (each check tagged pathways; pillars-project). The four-touchpoint line keeps its Pathways tag: for Pillars, Act Structure and Activity Mix make the Async Fair optional (12/4).
- Unit pacing. Laura: "this is a recommendation for unit pacing and backwards design". Backwards Design, Recommended: "Each unit's primary assignment both tests that unit's material and rehearses one piece of the final project."
- Early rehearsal (candidate 21). Laura: "fold into backwards design as recommended (not default)". Recommended: "By Unit 3, students have tried a small version of the final project's core skill."

## Classification and materials

- Paper as project (candidate 9a). Laura: "Accept (recommendation: papers are easily AI-able and IDs should consider that heavily in design)". Course Classification sub-line: "A paper counts as a project." Recommended, pillars: "Papers are easy to produce with AI. Weigh that heavily when choosing a paper as the final assessment and when designing it."
- Low-cost materials (candidate 9c). Laura: "We used to have a standard preferring free OER or low cost, so we can add that back". Paid Materials Approval, Recommended: "Prefer free or low-cost materials, such as OER, where they meet the course's needs."
- Paid Materials Approval's "The course plan lists all required paid materials" is a planning-time check and stands although the plan retires after the build.

## Rubrics

- Rubric default (candidate 2). Laura: "accept as default, with an exception for exams and problem sets." Plus the lab exception. Right-Sized Rubric, check, Default, auto: "Every graded assignment and discussion has a rubric attached. Exams, problem sets and lab courses are exceptions."
- Either scale counts. Laura: "Yes, make it a compliance line". Check, Default, review, from the May 29 changelog: "Either scale can count toward Learning Outcome Assessment Frequency when the rubric criterion meaningfully measures the outcome."
- Gentle. Laura: "Name scales by level count". Open item now reads: "Sanity's Gentle preset is the 6-level scale. Earlier course content may carry rubrics on other scales (Fair, Simple, or Custom variants in the platform). These are legacy."
- Criterion-Level LO Mapping. Laura: "Allow quality/mechanics criteria to be empty". Check: "Each rubric criterion lists the specific outcome(s) it assesses. The quality or mechanics criterion that Rubric Criteria requires may list none."

## New standards (wording drafted by Claude from the rulings)

- Working Links and Current Resources (candidate 1). Laura: "accept new standard". Checks, Default: "Every link in the course resolves to the intended page or file." (auto) and "Resources are current: no outdated editions, retired tools, or stale data presented as current." (review)
- No Required Public Sharing (candidate 3). Laura: "applied as a standard. Agree it can sit near No Group Work". Checks, Required, review: "No assignment requires students to share work publicly or with anyone outside the course." and "Sharing beyond the class is the student's free choice and earns or costs no points." Recommended: "Sharing with the class (discussions, peer review, an async fair) is fine."
- No Internal Vocabulary (candidate 4). Laura: "Accept new standard". Checks, Default: "Student copy contains no internal course, milestone or question codes, such as DSM II, CM-30 or MC-001." (auto) and "Student copy uses no team vocabulary, such as skill benchmark, KLO or CM." (review)
- Gradebook Integrity (candidate 5). Laura: "Accept". Checks, Required, auto: "Rubric points sum to the assignment's point total." and "Every quiz question has a non-empty answer set with the intended correct answers marked."
- Access Across Devices (candidate 6). Laura: "Accept". Checks, Default: "External tools work on current Windows, macOS and (for non-technical programs) ChromeOS, in Chrome, Firefox, Safari and Edge." (review) and "Shared Drive folders and files for student materials are set to Anyone with the link can view." (auto)
- No Case Reuse Across a Major (candidate 17). Laura: "not reusing a real-world or synthetic case can become a standard". Check, Default, review: "Cases, exemplar scenarios and graded scenarios are not reused from an earlier course in the same major."
- Interim Style Rules (candidate 9b). Laura: "This is a style guide thing but can sit in standards for now until a more developed style guide exists". Check, Default, review: "Reviewers flag AI-sounding language in student copy."
- Interoperability (candidate 23). April Pillars build guide: "Incorporate all 'Universal' or 'Very common' topics and LOs". Laura: "This should be added to standards for pillars." Learning Outcomes, check, Default, review, pillars: "The course covers the topics and outcomes that most universities teaching the course include." Laura will also share the PLO/CLO writing guidance for program development, for a new program-design section.

## README and templates (continued)

- What's in a Rize Course. Laura: "Incorporate into the readme as a short overview". README gains "What's in a Rize course" (every course, Pathways, Pillars, lab courses), linking each rule to its standard; the Google Doc becomes superseded.
- Pathways template career goals. Laura: CM names come from the tracker. The four DRAFT ¶1 paragraphs (Intro 100, Fun 200, Advanced Prereq, Advanced Elective) now use the tracker's names (MyCareer Check-In, What Your Degree Returns, Find Courses That Build Your Skills, Build Your Course Plan, Build Next Semester Around Your Target Skills, Internship Exploration, Internship Applications, Interview Practice, Grow Your Network). The FP checklist line drops "points strictly rise" (12/4) for "the draft is worth less than the final submission".
- Advanced Prereq career goals add Grow Your Network (15 points, any unit), from the tracker's full Master CM List (pasted by Laura).
- Extra credit and the cap. The baselining sheet's extra-credit surveys (Unit 7, Units 13-14) would trip the automatic flag. Laura: "No: extra credit doesn't count". Cross-reference paragraph now reads: "Onboarding items, wherever Academic Operations places them, career milestones and extra credit items are exempt from the two-activity-per-unit cap."

## Criterion-Level LO Mapping (revised)

- Laura, revising the earlier call: "The LO rule goes in one direction - all LOs need to be mapped to rubric criteria across the course (or pset/exams). But not all rubric criteria need to map to LOs." Check, Default, review (was auto), wording drafted by Claude: "A rubric criterion lists only the specific outcome(s) it assesses. Not every criterion needs an outcome: the rule runs one way, so every outcome must land on a criterion somewhere in the course, but a criterion may list none." The guides that say "not every criterion needs an LO" are correct.

## Onboarding

- AI Onboarding Assignment. Laura: "The AI onboarding assignment is dead, kill it." Remove it wherever documents still place it (Standards and Practices Updates item 5; Academic Operations' onboarding doc).
- Project template stage points. Kate's guide (Proposal 40-50, Draft 90-120, Submission 150-250, Fair 25-60) and the template (Proposal 80-150, Draft 100-200, Submission 150-250) both exceed the 200-400 total at their upper ends. Laura: "Drop stage ranges". The template keeps only Proposal < Draft < Submission and the 200-400 total; IDs split the points.

## Exam setup dates

- Kate (12/9): the two Honorlock setup copies differ because of the extended exam grace period; setup should stay date-agnostic because windows change every semester. Laura: "Yes, as worded". Exam Use, check, Default, review, pillars-exam: "Exam setup guidance and templates don't hard-code exam dates or grace periods; those are set each term."

## Resource Naming (revised)

- Steven (12/9): walkthrough and lecture video names "have to be in that format so I can get videos in" (Unit XX Walkthrough / Unit XX Lecture, no topic). Laura: "i can make that change in standards then." Sub-line replaces the series-label-plus-topic exception: "Exception: walkthrough and lecture videos use the exact titles Unit XX Walkthrough and Unit XX Lecture (for example, Unit 05 Walkthrough), because video import requires that format."

## Discussion Responses (where the prompt lives)

- Laura, after trimming the Turn In template: "the Turn In should not ask for a specific response prompt. That belongs in Steps! We can update the standard accordingly." Sub-line under the specific-prompt check: "The response prompt lives in Steps. Turn In states only whether responses are required, optional, or not expected, and how many." The baselining sheet and Standards and Practices Turn In template now reads: required "Submit an initial post of [X-Y] words by the end of Unit #. Then respond to [#] classmates by the end of Unit #."; optional "... Responding to classmates is optional."; not expected "Submit an initial post of [X-Y] words by the end of Unit #."
