# Course templates

Templates are not standards. A standard says what a course must or should do; a template is the fixed structure an ID starts from. The build checks nothing in this folder, and nothing here carries Required or Default. Tools read these from `dist/templates.json`, kept separate from `dist/standards.json`.

One rule keeps this folder from drifting: **a template is stored here only if it has no other home.** A template another team owns gets a link file that names the owner and points to the real source, with no copy.

| Template | Program | Stored here? | Owner |
|---|---|---|---|
| [Pillars course plan (project-primary)](pillars-course-plan-project.md) | Pillars | Yes, copied from the Google Sheet | Learning & AI |
| [Pillars course plan (exam-primary)](pillars-course-plan-exam.md) | Pillars | Yes, copied from the Google Sheet | Learning & AI |
| [Pathways course plan boilerplate](pathways-course-plan.md) | Pathways | Yes | Learning & AI |
| [Career milestones](career-milestones.md) | Pathways, Pillars | No, link only | Francesca |
| [Onboarding](onboarding.md) | Pathways, Pillars | No, link only | Academic Operations |

The Pillars sheets are still edited in Google Drive. When one changes, re-copy it here and update `copied:`.
