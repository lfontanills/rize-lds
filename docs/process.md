# rize-lds: process

*Laura Fontanills with Claude. Restarted 2026-11-30 after a first attempt mixed steps together. That attempt is archived as `rize-lds-attempt-1.zip` on Laura's Desktop.*

**Goal:** a standards repo that is the single source of truth for Rize's Learning Design Standards. IDs should be able to read it, machines should be able to parse it, and anything a script can check should be checked deterministically. Notion becomes external, partner-facing documentation.

## Ground rules

1. **One step at a time.** Anything that belongs to a later step goes in the parking lot below and waits.
2. **Each step gets its own branch** and is merged into `main` when done. `main` always holds the last finished step.
3. **Keep the original wording.** Only Laura changes wording. Each change is recorded in her words and noted in `CHANGELOG.md`.
4. **Flag, don't pick.** When sources disagree, Claude shows the versions and gives a recommendation. Laura decides.
5. **Claude raises problems without being asked:**
   - overlaps and duplicate checks;
   - checks that belong in another standard;
   - levels that look wrong;
   - "auto" checks a script couldn't actually run;
   - missing tags;
   - stale references (Sanity, benchmarks, KLOs in Pathways).

   Problems inside the Catalog are handled in the current step. Anything that depends on another source is parked for cross-referencing.
6. **Laura reviews in docs or artifacts,** not long chat threads.

## Steps

| # | Step | Status | Laura's time |
|---|---|---|---|
| 1 | Port | ✅ Done 2026-11-30 | — |
| 2 | Structure | Next | ~1 h |
| 3 | Architecture | | ~3 h |
| 4 | Cross-reference | | ~3–4 h |
| 5 | Release | | ~1 h |

### 1. Port ✅

All 64 Notion Standards Catalog pages are in the repo, unchanged and verified current. Each file's frontmatter is Notion's properties; each body is the page converted to Markdown. The two Deprecated standards are in `standards/archive/`, and `CHANGELOG.md` has started. Pushed to github.com/lfontanills/rize-lds.

### 2. Structure

**Decides** how the standards are organized: by Notion's six sections, by what an ID is building in Psyque (course plan, unit, assignment, rubric, resource), or another way. It also decides how the repo connects to Psyque and Workbench.

**Claude prepares:**
- reads the Psyque review, the Workbench review and the integration notes in this project;
- writes up two or three options, each with a sample folder layout and what it would make easier or harder.

**Done when** Laura picks a structure and the repo is reorganized into it, wording unchanged.

### 3. Architecture

**Decides** how an ID tells a rule from a best practice, and how they see only the standards for their course type. Only the Catalog standards are in scope.

**Starting draft** (from the first attempt, Laura's decisions):
- **Levels:** Required, Default and Recommended. A deviation from a Default goes through Learning & AI. There is no "Required unless approved".
- **Wording:** Notion's text is kept exactly.
- **Check method:** auto or review, shown as a small tag after the rule. IDs see ⚙ on automatic checks.
- **Owner on each standard:** Engineering, Learning & AI, Academic Operations (which also covers accreditation), or Product. Unit Activity Cap is owned by both Ac Ops and Learning & AI.
- **Tags** for program (Pathways, Pillars project, Pillars exam), schedule (14- or 8-week), Pathways course type and course level, so IDs can filter.

**Process:**
1. Claude shows three or four standards side by side to pin down where rule vs best practice is unclear today.
2. Laura reacts to the starting draft.
3. Pilot the format on about five standards from different areas; An does a gut check.
4. Claude converts the rest mechanically. Laura checks levels and tags one area at a time.
5. Build a viewer that IDs can filter by course type.

**Done when** every standard is in the format with its wording unchanged, An agrees it solves the confusion, and the work is merged.

### 4. Cross-reference

Go one source at a time. Each pass ends in new tagged checks, flags, or "no change":

1. Pillars layer and Workbench rules
2. Kate's September 2026 edits
3. The July 2026 course-template work: act map, course-type profiles, Capstone. The first attempt's rulings are in the archive zip under `sources/rulings/`.
4. Notion's section pages and Build Guides
5. The Workbench drift check (`integration/lds-drift-check-2026-11-18.md`)
6. Psyque: what breaks if the Build Guides go away

**Done when** no flags are open and every addition traces to its source.

### 5. Release

- Rewrite the README.
- Remove the review aids (source tags, flags).
- Walk through the viewer for each course type.
- An's sign-off.
- Decide what Notion becomes and rebuild it as external documentation.
- Merge.

## Parking lot

Items that came up early and belong to a later step:

- **(Step 4)** Rulings from the first attempt, to re-apply when cross-referencing:
  - Capstone: the July rules win.
  - Onboarding: always Unit 1; its contents are set entirely by Ac Ops each semester.
  - 300-level guidance: trust Rob's edits, but see them in context first.
  - Career milestone lineups: link to the Universal CM Tracker; don't copy it.
- **(Step 4)** Rob Lucas's 10/29 edits to the 300-level guidance docs. Drive shows no content change to compare; check Version history or ask Rob.
- **(Step 4)** The AI Assignment rule and the list of items removed in F26: Ac Ops content, or a repo rule?
- **(Step 4)** Kate's Pillars project-template conflict (C18), unverified.
- **(Step 3)** The CM Tracker's owner.
- **(Step 5)** Rewrite the README.

## Housekeeping (for Claude)

- **Repo:** the `rize-lds` folder on Laura's Desktop, connected to Cowork.
- **Commits:** use `git -c user.name="Laura Fontanills" -c user.email=… commit`. Pushing is blocked from Cowork, so remind Laura to `git push` from her terminal.
- **Delete permission:** git needs it to clear its own lock files. Ask once per chat.
- **Files Claude can't stage:** copy them with `cat a > b && rm a && mv b a` first.
