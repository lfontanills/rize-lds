<!-- Frozen copy. Source: "Course Plan Builds and Documentation" (Google Doc 1ooDJ5n8_Bk3zhwWAbFHiVWNZU1hjQ3tHJnCnFxpwFmk), uploaded by Laura 2026-12-02: the July 2026 course-template generator handoff, open items, and four generated course plan overviews. Do not edit. -->

Link to course-template-generator Skill: [https\://claude.ai/customize/skills?selectedId=skill\_01BMcaYxYtqCiqGH9ocxBQDc](https://claude.ai/customize/skills?selectedId=skill_01BMcaYxYtqCiqGH9ocxBQDc)

---

# Course Template Generator — Architecture

*Handoff doc, 2026-07-13. Owner: Laura (on leave from 2026-07-31); interim contact: Greg. Companion docs: Course-Template-Generator-Spec-v3.md (the method), Template-Boilerplate-LOCKED.md (the fixed text), Course-Template-Open-Questions.md (the ledger).*

## What this system is

A reusable generator that turns an ID's declarations into a course template: a two-page overview doc plus a workbench spreadsheet, pre-loaded with everything that's fixed (CMs, onboarding, act map, constraints) and deliberately blank everywhere the design is the ID's. It is the generative twin of the Pathways revision [Phase 1 audit prompt](https://docs.google.com/document/d/1KHSnKhvTfQ7CyZOTPVIPNoQ1kx_Hp2JZqhH9sAYx-K8/edit?tab=t.fy5nlrpjw5ll) (current home; also bundled in the pathways-revision plugin) — the generator pre-places what the audit later checks.

## Components

* **Generator spec** — machine-facing instructions.   
* **Boilerplate file** — fixed render text: per-type "what this course is for," pedagogical goals, career goals, act maps with Goals, the 17-item Build Spec constraint list (each item hyperlinked to its LDS Notion Catalog standard), and the per-level final-project blurbs. Text carries status markers (LOCKED / DRAFT / pending re-lock / ON HOLD).  
* **Link to [CM source-of-truth sheet](https://docs.google.com/spreadsheets/d/1knw8p_Px-6Ld569BEGOxmeMIBqfO7AOmxkTZehF_xUA/edit?gid=736637172#gid=736637172)** — read live per run via the Drive connector. The sheet lookup produces a *draft* manifest; a human confirmation produces the truth.  
* **Workbench template (TEMPLATE \- S27)** — the current spreadsheet format for editable course templates, five tabs (Syllabus / Overview / LO Map / Skills / Assignments) with live formulas to check point allocations, LO coverage, and final project placement/points. The generator fills declaration-known cells and manifest rows; every ID-decision cell stays blank.  
* **Claude skill ([course-template-generator.skill)](https://claude.ai/customize/skills?selectedId=skill_01BMcaYxYtqCiqGH9ocxBQDc)** — packages spec \+ boilerplate \+ an S27 snapshot so anyone with Cowork can run the generator without reassembling the context. Installed, it triggers on "generate a course template for…" and follows the spec as written.  
* **Upstream dependencies** — the [**LDS Catalog**](https://app.notion.com/p/36e0538d03838084b431dd4c4b34a0d7?v=36e0538d0383806186df000c56bf555f), the [**program skill remap workbooks**](https://docs.google.com/spreadsheets/d/1f_INuNV5bYZg1UgBeCfuX_Afi-svVp7TwxwCccOpvA0/edit?gid=0#gid=0) (feeds the Skills tab), the [F26 onboarding updates](https://docs.google.com/document/d/1Txsw0EXI5zml-7lclTcvmyxc7VgtyJ5kn98IW21LyVU/edit?tab=t.0) spec.

## Current Scope

* Intro 100  
* Fun 200  
* Advanced Prereq  
* Advanced Elective. 

**Careers 200 and Capstone 400 are ON HOLD** (2026-07-13) — guidance for both is in flux; their boilerplate drafts are preserved as starting material. 

# **Course Plan Overview open items**

---

## **1\. Asks of the CM source-of-truth sheet**

*Source: [CM ID Guide F'26 Updates](https://docs.google.com/spreadsheets/d/1knw8p_Px-6Ld569BEGOxmeMIBqfO7AOmxkTZehF_xUA/edit?gid=736637172#gid=736637172)*

*These are data gaps or ambiguities in the sheet itself. Each one currently forces the tool to either guess or flag — filling them in the sheet removes the guesswork.*

**1a. CM-30 (ROI Journey) — Course Type and scope cells are blank.** The row sits in the Advanced Prereq block with 20 points and a "no change" note, but its **Course Type** cell, its **Every-course / Once-per-type** cell, and its placement (Unit/Act locked) cells are all empty. Because of that I can't tell from the sheet alone whether ROI Journey is a standing every-course milestone for Advanced Prereq.

* *Need:* confirm CM-30 belongs to Advanced Prereq as an every-course milestone, and fill in its course type \+ placement window.  
* *Blocks:* Advanced Prereq template

**1b. Advanced Elective placement windows — blank for CM-35, CM-36, CM-37, CM-53.** Only CM-33 (MyCareer Onboarding & ROI Extension) has an explicit placement (Act 1). ROI Journey, Job Discovery, and Future Planning have empty placement cells — I derived their window from the type's career sequence (registration season / Act 3), not from the sheet. **Resume Workshop (CM-53)** has no natural anchor at all.

* *Need:* set placement windows for CM-35/36/37, and decide where CM-53 (Resume Workshop) lands.  
* *Blocks:* Advanced Elective Template

**1c. Career Course rows (CM-12 through CM-24) are stubs.** Every Career Course row carries a title only — no points, no placement, no scope, no status. This is why a 200 Career overview can't produce a ledger from the sheet and can’t build a template right now.

* *Need:* decide whether these rows should be populated with points/placements in the sheet, **or** whether 200 Career points are ID-determined. Right now it's neither clearly.  
* *Blocks:* Careers 200 Template

**1d. Capstone Course milestones and points \- blank for CM-40–47, CM-49, CM-51.** 

* *Need: set placement windows and points for CM-40-47/49/51*

---

## **2\. Asks of the Capstone template**

Source: [400 Level Capstone Course Plan Guidance - Draft](https://docs.google.com/document/d/116DdoT5C2WBsEYrDnFjZtEkQds92cm2EWJCCIAag_W0/edit?tab=t.0#heading=h.z0hgkw8rofe3)

**2a. Do we still want to mandate project submission in Unit 10, with the heavy career-milestone sequence (applications, interview practice, networking, fair) concentrated in Units 11–14?** Flagging because I recall this coming up as a pain point in Fall builds.

# **Course Plan Overview — Project Management I (PROJM I)**

**Course:** Project Management I **Code:** PROJM I **Type:** Intro 100 **Level:** 100 **Schedule:** 14-week **Prerequisite:** None **Date:** 2026-07-09 **Manifest confirmed by Laura Fontanills on 2026-07-09**

---

## **What this course is for**

This is a student's first Rize course — and likely their first online course. Its job is exploratory: build trust, teach one real, resume-worthy skill, and educate students on the subject, themselves, and their goals at the same time, so they can choose what's next well — even when the answer points away from this program. We don't push the subject on students who aren't a good fit; we help every student find the path that is.

---

## **Pedagogical goals**

* The course's skills are practiced and assessed across many graded rubric criteria. Skills recur throughout the course allowing time and opportunity for practice.  
* The final project applies the course's skills to an authentic, real-world problem and grows across four feedback-incorporating stages. At the 100 level, in design and scope, the project should be **guided**:  
  * be heavily scaffolded, possibly through the use of templates.  
  * be centered on a topic or issue that is as interesting as possible to the student, it does not have to be industry relevant  
  * Generate a portfolio piece that the student is proud of and excited to share with others

**Act map**

| Act | Units | Goal |
| ----- | ----- | ----- |
| Act 1 | 1–2 | Orient students in the course |
| Act 2 | 3–6 | Build a robust skill, student feels satisfaction / payoff |
| Act 3 | 7–9 | Build additional skills toward the final project |
| Act 4 | 10–14 | Create a portfolio piece the students are proud of in the final project |

*The act map is anchored to the registration calendar. Act 2 focuses on skill building Unit 6 so students hold a real skill before Units 7–9 — registration season, when the career-journey milestones concentrate. Act 4 goes heads-down on the final project after registration closes. Points concentrate late in the course by design.*

---

## **Career goals**

The career work in this course is exploratory. Students onboard into MyCareer and articulate their goals (Goal Exploration), learn to treat education as an investment (ROI Foundation), and then connect the skill they've been building to pathways (ROI Journey) and pathways to real roles (Job Discovery) during registration season, so course-selection conversations happen with evidence in hand.

---

## **PROJM I Build Spec**

**Point Allocation**

* Fixed — Career Milestones: **80**  
* Fixed — Onboarding: **50**  
* Free pool: **870**

**Constraints**

*Structure*

1. Exactly 14 units; each a coherent module on one topic, \~one week of student work. — [Course Structure](https://app.notion.com/36e0538d038380ac8c5eeb7139be974e) (Platform)  
2. Unit 1 carries the AcOps onboarding bundle, totaling 50 points, including the discussion forum (20 points). — [Onboarding Unit](https://app.notion.com/36e0538d0383809cb301f4161be1b45a) (Platform)  
3. Every unit except Unit 1 includes ≥1 graded activity assessing a PLO or CLO — a unit whose only graded item is a Career Milestone doesn't qualify. — [Activity Mix](https://app.notion.com/36e0538d038380f59149d4d57c8af0a7)  
4. One topic per unit; everything connects to it. — [Single-Topic Unit Coherence](https://app.notion.com/36e0538d03838062a1c3ec601e19ef42)  
5. No unit carries more than two substantive graded activities (Unit 1 onboarding exempt). — [Unit Activity Cap](https://app.notion.com/36e0538d03838033b7adccf2b02afaa5)  
6. All graded work is individual — no shared deliverables. — [No Group Work](https://app.notion.com/36e0538d0383800cba49ee7d3878a2ce) (Platform)

*Points*

7. Total exactly 1,000; extra credit excluded. — [Total Points](https://app.notion.com/36e0538d038380988fa4d12be8257bea) (Platform)  
8. Points scale with complexity and effort; back-loaded toward the final project; weekly workload roughly comparable outside FP units. — [Point Allocation](https://app.notion.com/36e0538d03838015a586fdc06c01a6ab)  
9. Point values match across assignment description, gradebook, and course plan. — [Point Allocation](https://app.notion.com/36e0538d03838015a586fdc06c01a6ab)

*Final project*

10. Exists with a rubric; tangible and original — two students following instructions correctly never produce the same artifact. — [Final Project: What It Is](https://app.notion.com/36e0538d03838072ad6bd3eb6fb207e4)  
11. PLO in ≥1 FP rubric criterion; ≥3 CLOs across FP stages. — [Final Project: What It Is](https://app.notion.com/36e0538d03838072ad6bd3eb6fb207e4)  
12. FP stages sum to 200–400 points. — [Point Allocation](https://app.notion.com/36e0538d03838015a586fdc06c01a6ab)  
13. Proposal → draft → final → async fair; ≥1 full unit between feedback stages (8-week: different calendar weeks); points strictly rise; each stage after the first requires incorporating prior feedback. — [Final Project Milestones and Feedback Cadence](https://app.notion.com/36e0538d0383807e8c2dddd10ea14191)  
14. Complexity scales with level: 100 Guided · 200 Semi-independent · 300 Independent · 400 Capstone. — [Final Project: How It Scales](https://app.notion.com/36e0538d038380d5bd92f2c69d5994e0)  
15. Build backward: every graded assignment can answer "what final-project skill does this build?" — [Backwards Design](https://app.notion.com/36e0538d0383807b858bc18b999a9f4f)

*Outcomes & logistics*

16. Every PLO and CLO assessed in ≥2 separate graded assignments or project components. — [Learning Outcome Assessment Frequency](https://app.notion.com/36e0538d038380b8b4f1e441ee7f9b49) (Compliance)  
17. Paid materials listed in the course plan (or "None"); approved ≥1 semester before first run. — [Paid Materials Approval](https://app.notion.com/36e0538d03838031bbbae84f21d84c01) (Compliance)

# **Course Plan Overview — AI for Decision Making (AIL II)**

**Course:** AI for Decision Making **Code:** AIL II **Type:** Fun 200 **Level:** 200 **Schedule:** 14-week **Prerequisite:** AIL I (AI for Everyone) **Date:** 2026-07-09 **Manifest confirmed by Laura Fontanills on 2026-07-09**

---

## **What this course is for**

The most fun, engaging topic in the subject — the course that jumps off the page during registration. Alongside the intro course this is a conversion class: many students arrive undecided, and the course's job is to turn interest into commitment. Students should leave with a final project they genuinely want to show people.

---

## **Pedagogical goals**

* The course's skills are practiced and assessed across many graded rubric criteria. Skills recur throughout the course allowing time and opportunity for practice.  
* The final project applies the course's skills to an authentic problem, grows across four feedback-incorporating stages, and ends in a shareable artifact with a sharing step built in. At the 200 level, in design and scope, the project should be **semi-independent**:  
  * be scaffolded at the structure level, not the content level — stages and checkpoints are given, but the approach within each stage is the student's. Templates may be offered.  
  * connect student interest to a professional context: a simulated professional deliverable (a brief, a client scenario, a real dataset). Industry relevance enters here.  
  * generate a portfolio piece that reads as professional work — something the student shares and can explain the choices behind.

**Act map**

| Act | Units | Goal |
| ----- | ----- | ----- |
| Act 1 | 1–2 | Orient students; returners reconnect with Rize/MyCareer, first-timers catch up |
| Act 2 | 3–6 | Build a robust skill through the subject at its most engaging — fast, visible payoff |
| Act 3 | 7–9 | Build additional skills toward the final project and motivate students to continue in the program |
| Act 4 | 10–14 | Create a shareable portfolio piece students are proud of — built to be shown off |

*The act map is anchored to the registration calendar. Act 2 focuses on skill building so students hold a real skill before Units 7–9 — registration season, when the career-journey milestones concentrate. Act 4 goes heads-down on the final project after registration closes. Points concentrate late in the course by design.*

---

## **Career goals**

The career work rides the course's momentum. Students reconnect with their goals and MyCareer early (Goal Exploration), ground educational ROI while their skill is still building (ROI Foundation). ROI Journey connects it to pathways, Job Discovery connects pathways to real roles. Every milestone runs dual-track, meeting first-time and returning students where they are.

---

## **AIL II Build Spec**

**Ledger**

* Fixed — Career Milestones: **80**  
* Fixed — Onboarding: **50**  
* Free pool: **870**

**Constraints**

*Structure*

1. Exactly 14 units; each a coherent module on one topic, \~one week of student work. — [Course Structure](https://app.notion.com/36e0538d038380ac8c5eeb7139be974e) (Platform)  
2. Unit 1 carries the AcOps onboarding bundle, totaling 50 points. — [Onboarding Unit](https://app.notion.com/36e0538d0383809cb301f4161be1b45a) (Platform)  
3. Every unit except Unit 1 includes ≥1 graded activity assessing a PLO or CLO — a unit whose only graded item is a Career Milestone doesn't qualify. — [Activity Mix](https://app.notion.com/36e0538d038380f59149d4d57c8af0a7)  
4. One topic per unit; everything connects to it. — [Single-Topic Unit Coherence](https://app.notion.com/36e0538d03838062a1c3ec601e19ef42)  
5. No unit carries more than two substantive graded activities (Unit 1 onboarding exempt). — [Unit Activity Cap](https://app.notion.com/36e0538d03838033b7adccf2b02afaa5)  
6. All graded work is individual — no shared deliverables. — [No Group Work](https://app.notion.com/36e0538d0383800cba49ee7d3878a2ce) (Platform)

*Points*

7. Total exactly 1,000; extra credit excluded. — [Total Points](https://app.notion.com/36e0538d038380988fa4d12be8257bea) (Platform)  
8. Points scale with complexity and effort; back-loaded toward the final project; weekly workload roughly comparable outside FP units. — [Point Allocation](https://app.notion.com/36e0538d03838015a586fdc06c01a6ab)  
9. Point values match across assignment description, gradebook, and course plan. — [Point Allocation](https://app.notion.com/36e0538d03838015a586fdc06c01a6ab)

*Final project*

10. Exists with a rubric; tangible and original — two students following instructions correctly never produce the same artifact. — [Final Project: What It Is](https://app.notion.com/36e0538d03838072ad6bd3eb6fb207e4)  
11. Every PLO in ≥1 FP rubric criterion; ≥3 CLOs across FP stages. — [Final Project: What It Is](https://app.notion.com/36e0538d03838072ad6bd3eb6fb207e4)  
12. FP stages sum to 200–400 points. — [Point Allocation](https://app.notion.com/36e0538d03838015a586fdc06c01a6ab)  
13. Proposal → draft → final → async fair; ≥1 full unit between feedback stages (8-week: different calendar weeks); points strictly rise; each stage after the first requires incorporating prior feedback. — [Final Project Milestones and Feedback Cadence](https://app.notion.com/36e0538d0383807e8c2dddd10ea14191)  
14. At the 200 level, in design and scope, the project should be **semi-independent**: — [Final Project: How It Scales](https://app.notion.com/36e0538d038380d5bd92f2c69d5994e0)  
    1. be scaffolded at the structure level, not the content level — stages and checkpoints are given, but the approach within each stage is the student's. Templates may be offered.  
    2. connect student interest to a professional context: a simulated professional deliverable (a brief, a client scenario, a real dataset). Industry relevance enters here.  
    3. generate a portfolio piece that reads as professional work — something the student shares and can explain the choices behind.  
15. Build backward: every graded assignment can answer "what final-project skill does this build?" — [Backwards Design](https://app.notion.com/36e0538d0383807b858bc18b999a9f4f)

*Outcomes & logistics*

16. Every PLO and CLO assessed in ≥2 separate graded assignments or project components. — [Learning Outcome Assessment Frequency](https://app.notion.com/36e0538d038380b8b4f1e441ee7f9b49) (Compliance)  
17. Paid materials listed in the course plan (or "None"); approved ≥1 semester before first run. — [Paid Materials Approval](https://app.notion.com/36e0538d03838031bbbae84f21d84c01) (Compliance)

# **Course Plan Overview — Lifecycle Nutrition 1 (NDM IV)**

**Course:** Lifecycle Nutrition 1 **Code:** NDM IV **Type:** Advanced Prereq **Level:** 300 **Schedule:** 14-week **Prerequisite:** NDM I (Intro to Nutrition) **Date:** 2026-07-09 **Manifest confirmed by Laura Fontanills on 2026-07-09** — one open item: CM-30 (ROI Journey) pending Tom.

---

## **What this course is for**

This is where academic preparation converts into career outcomes. It isn't prep for a distant future: the goal is an internship secured by the end of the course or the following summer, alongside the deepest subject expertise students will gain in the program. Applications, networking, and interview practice are coursework here, not extras.

---

## **Pedagogical goals**

* The course's skills are practiced and assessed across many graded rubric criteria. Skills recur throughout the course allowing time and opportunity for practice.  
* The final project is a substantial portfolio piece that should hold up in an interview, grown across four feedback-incorporating stages — scope its complexity to the course's declared level (200–400) per the Learning Design Standards.  At the 300 level, in design and scope, the project should be **independent**:  
  * be minimally scaffolded — students define the problem and the approach; the feedback stages are the guardrails, rather than relying heavily on templates.  
  * be centered on a real problem with a real context or user — industry relevance is required, and the output should be functional: deployed, tested, or applied in the real world where feasible.  
  * generate a portfolio piece that holds up in an interview — the student can defend the decisions, not just present the artifact.

**Act map**

| Act | Units | Goal |
| ----- | ----- | ----- |
| Act 1 | 1–2 | Orient students; bridge from prior coursework into advanced work; the career work turns outward to internships/networking |
| Act 2 | 3–6 | Deepen subject expertise on real problems; students take this course's real career steps — exploring, applying, or connecting, per its milestones |
| Act 3 | 7–9 | Build the remaining skills the final project needs; students practice presenting themselves and their work professionally |
| Act 4 | 10–14 | Create an interview-ready portfolio piece — evidence in hand for the opportunity they're pursuing |

*The act map is anchored to the registration calendar. Act 2 focuses on skill building so students hold a real skill before Units 7–9 — registration season, when the career-journey milestones concentrate. Act 4 goes heads-down on the final project after registration closes. Points concentrate late by design.*

---

## **Career goals**

The career work turns outward: exploration gives way to action. Across this course type, students scope real internships (Internship Exploration), apply to them (Internship Application), build professional connections (Network with Employers), practice interviewing once they have advanced work worth talking about (Interview Practice), and re-run the ROI lens with a specialist's eye (ROI Journey). A program can have more than one course of this type, so the once-per-type milestones are split across them.

Not in this course: Internship Application, Network with Employers — confirmed running elsewhere in the program.

---

## **NDM IV Build Spec**

**Ledger**

* Fixed — Career Milestones: **90** *(CM-25 30 \+ CM-29 40 \+ CM-30 20; includes CM-30 as a working assumption pending Tom. Without CM-30: 70.)*  
* Fixed — Onboarding: **50**  
* Free pool: **860** *(1000 − 140; would be 880 if CM-30 is not carried here.)*

*Cap check: CM total is at or under the Advanced Prereq ceiling of 160 either way (90 or 70). ✓*

*Onboarding delta (Advanced Prereq): the Unit 1 bundle stays 50 points, but a Prerequisite Bridge Assignment lands in Unit 2, and the AI Assignment and its resource are absent under the prereq rule.*

**Constraints**

*Structure*

1. Exactly 14 units; each a coherent module on one topic, \~one week of student work. — [Course Structure](https://app.notion.com/36e0538d038380ac8c5eeb7139be974e) (Platform)  
2. Unit 1 carries the AcOps onboarding bundle, totaling 50 points. — [Onboarding Unit](https://app.notion.com/36e0538d0383809cb301f4161be1b45a) (Platform)  
3. Every unit except Unit 1 includes ≥1 graded activity assessing a PLO or CLO — a unit whose only graded item is a Career Milestone doesn't qualify. — [Activity Mix](https://app.notion.com/36e0538d038380f59149d4d57c8af0a7)  
4. One topic per unit; everything connects to it; CMs sit where they thematically fit. — [Single-Topic Unit Coherence](https://app.notion.com/36e0538d03838062a1c3ec601e19ef42)  
5. No unit carries more than two substantive graded activities (Unit 1 onboarding exempt). — [Unit Activity Cap](https://app.notion.com/36e0538d03838033b7adccf2b02afaa5)  
6. All graded work is individual — no shared deliverables. — [No Group Work](https://app.notion.com/36e0538d0383800cba49ee7d3878a2ce) (Platform)

*Points*

7. Total exactly 1,000; extra credit excluded. — [Total Points](https://app.notion.com/36e0538d038380988fa4d12be8257bea) (Platform)  
8. Points scale with complexity and effort; back-loaded toward the final project; weekly workload roughly comparable outside FP units. — [Point Allocation](https://app.notion.com/36e0538d03838015a586fdc06c01a6ab)  
9. Point values match across assignment description, gradebook, and course plan. — [Point Allocation](https://app.notion.com/36e0538d03838015a586fdc06c01a6ab)

*Final project*

10. Exists with a rubric; tangible and original — two students following instructions correctly never produce the same artifact. — [Final Project: What It Is](https://app.notion.com/36e0538d03838072ad6bd3eb6fb207e4)  
11. Every PLO in ≥1 FP rubric criterion; ≥3 CLOs across FP stages. — [Final Project: What It Is](https://app.notion.com/36e0538d03838072ad6bd3eb6fb207e4)  
12. FP stages sum to 200–400 points. — [Point Allocation](https://app.notion.com/36e0538d03838015a586fdc06c01a6ab)  
13. Proposal → draft → final → async fair; ≥1 full unit between feedback stages (8-week: different calendar weeks); points strictly rise; each stage after the first requires incorporating prior feedback. — [Final Project Milestones and Feedback Cadence](https://app.notion.com/36e0538d0383807e8c2dddd10ea14191)  
14. At the 300 level final projects should be independent, and highly professionally relevant. Students should tackle a real world problem originally and creatively, demonstrating as many course skills as possible.  — [Final Project: How It Scales](https://app.notion.com/36e0538d038380d5bd92f2c69d5994e0)  
15. Build backward: every graded assignment can answer "what final-project skill does this build?" — [Backwards Design](https://app.notion.com/36e0538d0383807b858bc18b999a9f4f)

*Outcomes & logistics*

16. Every PLO and CLO assessed in ≥2 separate graded assignments or project components. — [Learning Outcome Assessment Frequency](https://app.notion.com/36e0538d038380b8b4f1e441ee7f9b49) (Compliance)  
17. Paid materials listed in the course plan (or "None"); approved ≥1 semester before first run. — [Paid Materials Approval](https://app.notion.com/36e0538d03838031bbbae84f21d84c01) (Compliance)

# **Course Plan Overview — Food Economics (NDM III)**

**Course:** Food Economics **Code:** NDM III **Type:** Advanced Elective **Level:** 300 **Schedule:** 14-week **Prerequisite:** NDM I (Intro to Nutrition) **Date:** 2026-07-09 **Manifest confirmed by Laura Fontanills on 2026-07-09**

---

## **What this course is for**

This course teaches a skill genuinely valuable across careers and everyday life — the widest doorway into the program. It's built to work for students at any stage of their college journey, and its job is to make one transferable skill so obviously worth having that whatever the student does next builds on it.

---

## **Pedagogical goals**

* The course's skills are practiced and assessed across many graded rubric criteria. Skills recur throughout the course allowing time and opportunity for practice.  
* The final project applies transferable skills to a real problem broad enough that any next course builds on it, across four feedback-incorporating stages — scope its complexity to the course's declared level (200–400) per the Learning Design Standards. At the 300 level, in design and scope, the project should be **independent**:  
  * be minimally scaffolded — students define the problem and the approach; the feedback stages are the guardrails, rather than relying heavily on templates.  
  * be centered on a real problem with a real context or user — industry relevance is required, and the output should be functional: deployed, tested, or applied in the real world where feasible.  
  * generate a portfolio piece that holds up in an interview — the student can defend the decisions, not just present the artifact.

**Act map**

| Act | Units | Goal |
| ----- | ----- | ----- |
| Act 1 | 1–2 | Orient a mixed room — students at any stage re-anchor in MyCareer and their goals |
| Act 2 | 3–6 | Build the transferable skill across varied contexts — show its reach beyond this program |
| Act 3 | 7–9 | Build additional skills toward the final project; students lock in skill paths for what's next |
| Act 4 | 10–14 | Create a portfolio piece broad enough that whatever the student does next builds on it |

*The act map is anchored to the registration calendar. Act 2 focuses on skill building so students hold a real skill before Units 7–9 — registration season, when the career-journey milestones concentrate. Act 4 goes heads-down on the final project after registration closes. Points concentrate late by design.*

---

## **Career goals**

Students re-anchor in MyCareer and extend their ROI thinking on arrival (MyCareer Onboarding & ROI Extension). During registration season the milestone sequence runs: ROI Journey connects the new skill to pathways, Job Discovery connects pathways to real roles, and Future Planning locks in skill paths for the next two semesters. The Resume Workshop puts the skill on paper. Every milestone runs dual-track, meeting first-time and returning students where they are.

---

## **NDM III Build Spec**

**Ledger**

* Fixed — Career Milestones: **90**  
* Fixed — Onboarding: **50**  
* Free pool: **860**

*Cap check: CM total matches the expected Advanced Elective total of 90\. ✓*

**Constraints**

*Structure*

1. Exactly 14 units; each a coherent module on one topic, \~one week of student work. — [Course Structure](https://app.notion.com/36e0538d038380ac8c5eeb7139be974e) (Platform)  
2. Unit 1 carries the AcOps onboarding bundle, totaling 50 points. — [Onboarding Unit](https://app.notion.com/36e0538d0383809cb301f4161be1b45a) (Platform)  
3. Every unit except Unit 1 includes ≥1 graded activity assessing a PLO or CLO — a unit whose only graded item is a Career Milestone doesn't qualify. — [Activity Mix](https://app.notion.com/36e0538d038380f59149d4d57c8af0a7)  
4. One topic per unit; everything connects to it; CMs sit where they thematically fit. — [Single-Topic Unit Coherence](https://app.notion.com/36e0538d03838062a1c3ec601e19ef42)  
5. No unit carries more than two substantive graded activities (Unit 1 onboarding exempt). — [Unit Activity Cap](https://app.notion.com/36e0538d03838033b7adccf2b02afaa5)  
6. All graded work is individual — no shared deliverables. — [No Group Work](https://app.notion.com/36e0538d0383800cba49ee7d3878a2ce) (Platform)

*Points*

7. Total exactly 1,000; extra credit excluded. — [Total Points](https://app.notion.com/36e0538d038380988fa4d12be8257bea) (Platform)  
8. Points scale with complexity and effort; back-loaded toward the final project; weekly workload roughly comparable outside FP units. — [Point Allocation](https://app.notion.com/36e0538d03838015a586fdc06c01a6ab)  
9. Point values match across assignment description, gradebook, and course plan. — [Point Allocation](https://app.notion.com/36e0538d03838015a586fdc06c01a6ab)

*Final project*

10. Exists with a rubric; tangible and original — two students following instructions correctly never produce the same artifact. — [Final Project: What It Is](https://app.notion.com/36e0538d03838072ad6bd3eb6fb207e4)  
11. Every PLO in ≥1 FP rubric criterion; ≥3 CLOs across FP stages. — [Final Project: What It Is](https://app.notion.com/36e0538d03838072ad6bd3eb6fb207e4)  
12. FP stages sum to 200–400 points. — [Point Allocation](https://app.notion.com/36e0538d03838015a586fdc06c01a6ab)  
13. Proposal → draft → final → async fair; ≥1 full unit between feedback stages (8-week: different calendar weeks); points strictly rise; each stage after the first requires incorporating prior feedback. — [Final Project Milestones and Feedback Cadence](https://app.notion.com/36e0538d0383807e8c2dddd10ea14191)  
14. At the 300 level final projects should be independent, and highly professionally relevant. Students should tackle a real world problem originally and creatively, demonstrating as many course skills as possible. — [Final Project: How It Scales](https://app.notion.com/36e0538d038380d5bd92f2c69d5994e0)  
15. Build backward: every graded assignment can answer "what final-project skill does this build?" — [Backwards Design](https://app.notion.com/36e0538d0383807b858bc18b999a9f4f)

*Outcomes & logistics*

16. Every PLO and CLO assessed in ≥2 separate graded assignments or project components. — [Learning Outcome Assessment Frequency](https://app.notion.com/36e0538d038380b8b4f1e441ee7f9b49) (Compliance)  
17. Paid materials listed in the course plan (or "None"); approved ≥1 semester before first run. — [Paid Materials Approval](https://app.notion.com/36e0538d03838031bbbae84f21d84c01) (Compliance)