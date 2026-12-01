# Standing rules and standing facts

Read this before any work, in every session. It holds the rules for how work is done here and the facts that do not change between sessions. These rules outrank habit, and they outrank whatever a model believes a website should look like.

## Read these before writing anything

| File | For |
|---|---|
| `WRITING-STANDARD.md` | How everything here is written. It applies to commit messages and pull request bodies as well as to the site |
| `UPDATING.md` | What to change when a meeting happens or a document is published. The fact index and the page ownership table in Part 2 are the blast radius of any change |
| `ARCHITECTURE.md` | The hosts, the projects, the parts, the paths, and what was decided on September 7, 2026 and not yet built. Read before adding a page, a part, or a host |
| `OPERATIONS.md` | The infrastructure as it stands (DNS, hosting, the counter, credentials) and the runbooks. Read before touching anything outside the content of `docs/` |

## The two workstreams

They are separate. Do not let one drift into the other.

**1. The draft recommendation.** Drafting work for the Training and Education Committee, built against the proposed rule. Lives in `amendments/` and `amendments-remainder/`, each with its own audit harness. The rule it was drafted against, 7.35.3 NMAC, was adopted on November 19, 2026, effective December 8, 2026; the two folders are kept as the record of that drafting and keep their historical names.

**2. The site.** `docs/`, served from `main` by GitHub Pages at https://rules.medical-psilocybin.org. The address is set by `docs/CNAME`; deleting or overwriting that file takes the domain down. The site carries three Parts of the NMAC, 7.35.2, 7.35.3, and 7.35.4, each as a path under the same host (`ARCHITECTURE.md`, Part 2). Its primary content is the rules in force: each adopted Part stated as law, verbatim, with the pages that apply it to a reader's situation and the record of its events. Behind them, each Part's history section, How the rule was made (`docs/7.35.3/history/`), keeps the comparative pages of the rulemaking as they were written. Part 4 is proposed and is stated as proposed. Redirect stubs sit at every retired or moved address. No external deadline.

## When something changes

`UPDATING.md` maps a change in the rulemaking to the pages and tools it touches. This table maps a change to the site's shape or its infrastructure. Every row names the file that holds the procedure; none of it is done from memory.

| Trigger | Touch | Procedure |
|---|---|---|
| A page is added or retired | `tools/sync-nav.py` (`NAMES`, `GROUPS`), then every sync tool, then `check-site.py` | `OPERATIONS.md` 3.1, 3.2 |
| A page moves into a Part's history section | the page into `docs/<part>/history/`, a stub at the old address, root stubs re-pointed, `GROUPS`, every sync tool, `check-site.py` | `OPERATIONS.md` 3.2a |
| A proposed rule or amendment is adopted, or an adopted rule is amended | the documents, the record, the rule page, the pages of the rule in force, a new top layer on `history/changes.html` | `UPDATING.md` Events A and F |
| A document lands | `docs/documents/`, `source-text/`, `tools/sync-record.py`, `tools/sync-nav.py` | `UPDATING.md` Events A and C |
| A Part is added | `docs/7.35.N/`, `parts/7.35.N/`, the rule page tool, the parts index, the statute crosswalk | `OPERATIONS.md` 3.4 |
| A host is added | its own repository and deploy config; `ALLOWED_ORIGINS` in `analytics/wrangler.toml` and a counter redeploy; the hub | `OPERATIONS.md` 4.1 |
| A host name changes or moves | `docs/CNAME`, the Pages setting, DNS, `ALLOWED_ORIGINS`, `ENDPOINT` in `tools/sync-count.py`, the apex redirect rule, `analytics/setup.sh`, absolute links on other hosts | `OPERATIONS.md` 4.2 |
| The hub is built at the apex | the placeholder A records, the redirect rule, the counter origins | `OPERATIONS.md` 4.3 |
| The repository goes private | the site moves to Cloudflare first, then the flip | `OPERATIONS.md` 4.4, 4.5 |
| The counter shows nothing, or the counter host serves the website | the Worker's bindings; a root wrangler config | `OPERATIONS.md` Part 6 and Part 5 |
| A standing fact in this file, `ARCHITECTURE.md`, or `OPERATIONS.md` is no longer true | that file, in the same pull request as the change that made it untrue | |

## What the site must do

Every page, name, layout, tool, and sentence is tested against these six functions. Anything that serves none of them is removed from the site; material of the rulemaking moves to a history section rather than being deleted.

1. State each rule in force, verbatim, as law: the adopted text, the date it took effect, and every amendment with its effective date. Be right every time.
2. Tell a person what the rule in force requires of them in their own situation.
3. Tell a visitor, the moment they arrive, where each Part stands: in effect, amended, adopted and awaiting its effective date, or proposed, with the next date a notice has fixed.
4. Back every statement with its source, one step away: citations open on hover, close on leave, and open the source in a new tab on click.
5. Keep the complete account of how each rule was made, as it was written, in a history section labeled as history and apart from the rule in force.
6. Stay current with less effort than it takes to go stale.

## Conduct in a session

- Never use blocking question dialogs. Write questions out fully, in prose, so they can be answered at any time.
- Fewer words. Lead with the point. A long message must earn every sentence.
- Before building anything substantial, state in two or three sentences what is about to be built and why. Let the owner correct the sentences, not the artifact.
- One thing at a time. Do not deliver a pile.
- When shown a reference, extract the philosophy behind it. Never copy it, and never let one reference take over the design.
- When corrected the same way twice, stop and restate the principle before trying again.

## Writing

`WRITING-STANDARD.md` holds the full standard. These rules come up most, and they apply to the site, this repository, commit messages, and conversation alike.

- Complete sentences a person would speak. No fragments, no headline rhythm, no punch lines written for effect.
- State what things are. A negative construction is used only when the negative fact itself is the point.
- No urgency or countdown language. Dates carry urgency by themselves.
- Clinical and emotionless. Facts, dates, attributions. A community position is stated as a fact about what is proposed.
- Every element introduces itself. No insider shorthand, no first names standing alone, no term used before its meaning.
- No em dashes anywhere.
- **The rule in force is stated as law.** An adopted Part is "the rule" or "the adopted rule", cited to its subsection and page, in the present tense: the rule requires, the practitioner shall. A proposal is cited as proposed, in the past tense once it is superseded or adopted: the August 25 text required. A rule applies from its effective date, December 8, 2026 for 7.35.3 NMAC and the amendment to 7.35.2 NMAC, and the effective date is the one stated when saying what applies.
- Process vocabulary is exact, and it is the vocabulary of the history section and the record: the proposed rule or published text; a recommendation; public comment; the rule hearing; the adopted rule, published in the New Mexico Register as a Part of the NMAC. The word "docket" does not belong to this process. The word "amendment" belongs to a change to an adopted rule: the amendment to 7.35.2.7, .10, and .24, proposed August 25, 2026 and adopted effective December 8, 2026; the proposed amendment to 7.35.2.7 published October 20, 2026 with 7.35.4 NMAC; and any later amendment to an adopted Part, 7.35.3 NMAC included. Nothing in the 7.35.3 rulemaking before adoption is an "amendment." The folders `amendments/` and `amendments-remainder/` keep their historical names; new prose does not adopt the word for their contents.
- **The statute is cited by its compiled section.** The statute is NMSA 1978, Sections 26-2D-1 through 26-2D-11, Article 2D of Chapter 26, enacted as Laws 2025, Chapter 73, effective June 20, 2025. Its short title, set by 26-2D-1, is the Medical Psilocybin Act, and that name is used in prose. The citation form is "Section 26-2D-7 NMSA 1978", never "SB 219, Section 7". The bill number is cited only for legislative history and for the bill's Sections 12 through 14, which amended other chapters. The pages and the tool data were swept to this form on September 7, 2026; `docs/statute/` carries Article 2D section by section with the Part that carries each. A provenance log entry keeps the words it was written with.
- **Role vocabulary.** In the site's own voice the roles are the adopted rule's names: the **practitioner** and the **facilitator**, defined in 7.35.2.7 as amended effective December 8, 2026, which 7.35.3.7 imports. The **certifying clinician** belongs to the history section and the record only: the role the August 25 text proposed and the adopted rule removed, with its controlled-substance number and its in-person examination. A page of the rule in force names it only to say that the adopted rule has no such role, and links the history. The recommendation's proposed renames, **medical screener** for the screening role and **Licensed Provider** for the middle role, were not adopted; they are stated where the recommendation itself is described, attributed to it. Verbatim quotes and printed section titles keep each document's own words. The earlier pair convention, certifying clinician / medical screener, is retired.

## Design

- The site is an instrument, not a publication. Nothing on it may be shaped like a blog: no feed of posts, no stacked cards of prose, no page that is only a scroll of headed text.
- Light mode. Color belongs to meaning alone: state, category, encoding on a chart. Decoration gets no color.
- Typography does the structure: one quiet display voice, monospace for data, dates, and wayfinding. Space instead of boxes.
- Robust over fancy. Everything must render correctly everywhere, degrade cleanly without JavaScript, and survive a slow connection.
- Interactivity exists so a reader can interrogate the model: touch a quantity, see what changes for a person. It never exists for engagement.

## The timeline of the 7.35.3 rulemaking, and why the dates are what they are

This is the history of the rule now in force. The record pages carry every event; this table keeps the dates sessions most often get wrong.

| Date | Day | What |
|---|---|---|
| July 17, 2026 | Friday | Board meeting, morning; Training and Education Committee, afternoon. Practicum and didactic hours deferred to the committee. Definitions also deferred to the committee, with the instruction to get language back to the department "sooner than later." No publication date was given |
| July 23, 2026 | Thursday | The department published the proposed rule and scheduled the hearing |
| July 27, 2026 | Monday | The committee's recommendation reached the department as a summary of the recommended rules, one day ahead of the working date below |
| July 28, 2026 | Tuesday | One month before the hearing. The working date for the recommendation to be in the department's hands |
| August 14, 2026 | Friday | Advisory Board meeting. By this meeting the July 23 publication and its August 28 hearing had been set aside, spoken of on the record as an accomplished fact; no notice of the set-aside is held. Record: `analysis/8-14-board-extraction.md` |
| August 21, 2026 | Friday | Training and Education Committee meeting. Both education and training proposals, the subcommittee's and the department's, were shown side by side; no vote was taken; the department restated the schedule below. Record: `analysis/8-21-committee-extraction.md` |
| August 25, 2026 | Tuesday | The department published the revised proposed rule for 7.35.3 NMAC, proposed amendments to 7.35.2.7, .10, and .24 NMAC, and the notice fixing the October 2 rule hearing. The date had been stated August 14 and August 21 |
| September 4, 2026 | Friday | Training and Education Committee meeting, 9 to 11 AM, scheduled at the close of August 21 |
| October 2, 2026 | Friday | Rule hearing, 9:00 AM, Harold Runnels Building auditorium, Santa Fe, and by video conference and telephone. Fixed by the notice published August 25. Written comment was due by the close of the hearing. First set for August 28 with the July 23 publication |
| November 9, 2026 | Monday | The department's response to the public comments, proposing revisions to the text heard October 2 |
| November 13, 2026 | Friday | The hearing officer's report, recommending adoption as revised by the November 9 response, and the 7.35.2 amendments without the certifying clinician definition |
| November 19, 2026 | Thursday | The Secretary of Health adopted 7.35.3 NMAC and the amendment to 7.35.2 NMAC by the Statement of Reasons |
| December 8, 2026 | Tuesday | 7.35.3 NMAC and the amendment to 7.35.2.7, .10, and .24 take effect |

**The hearing date moved with the set-aside, and is now fixed by notice.** The hearing was set for August 28 when the rule was published on July 23. The publication and hearing were then set aside, on the record by August 14; the department placed the hearing at the end of September or early October on August 14, named October 2 on August 21, and fixed it by the notice published August 25. The department's reason for the set-aside is not asserted anywhere on the site; the site reports the set-aside as fact and attributes the schedule statements.

**The hearing notice is held**: `docs/documents/hearing-notice-2026-08-25.pdf`, 2 pages, covering the adoption of 7.35.3 NMAC and the amendments to 7.35.2.7, 7.35.2.10, and 7.35.2.24 in one hearing. The former gap over the missing notice is closed.

## Named people

Zurlo, Leeman, Peskuski, Dezbaá, Fatemi, Wilson, Caldwell, Burgard, Dunn, Ryan, Truckner. These are the corrected spellings for auto-generated transcripts.

The July 9 transcript carries speaker labels. **Both July 17 transcripts do not.** Name a speaker from an unlabelled transcript only where the surrounding text fixes it, and state the basis.

## Constraints

- **Never name who compiles the information or who reviews it,** in any committed file. Not in page text, not in a commit message, not in a pull request body. Meeting participants are named as participants; that is different.
- **This repository is public today and may become private later.** Neither state changes what may be committed: everything committed is treated as published, including commit messages and everything in `analysis/`. There is no internal directory. Making the repository private is a hosting change first (`OPERATIONS.md` 4.4 and 4.5).
- **No private workspace is referenced in any committed file.** No link to, identifier of, or page name from a private notes workspace appears in the repository or on the site. Such material is research; it informs the site and is never cited by it. Where a file was copied from one, the public document it stands for replaces it. Existing references are removed in the layout move (`ARCHITECTURE.md`, order of work, step 2).
- **Every statement on the site rests on a publicly obtainable document,** held in `docs/documents/` and listed in the register. A claim with no such document is stated as unsourced, per `WRITING-STANDARD.md` Part 1, or not stated.
- **The summary of the recommended rules, submitted July 27, 2026, is not committed to this repository and is not downloadable from the site.** Every page cites it by name and states its figures; the document itself stays out until the department places it in the public record.
- **Verbatim means verbatim.** Quoted text is never altered, and every claim carries its source.
- **Do not push to `main`.** Branch, commit, open a pull request.
- **The rule page of an adopted Part is read from the official text.** Until the New Mexico Register publishes an adopted rule, the source is the department's approved text; once the Register issue is held, it is the source, and any difference between the two is stated at the provision (`ARCHITECTURE.md` Part 3).
- **A history page keeps the words it was written with.** Pages in a history section are not revised to the rule in force. Their links, menu, banner, and provenance block change; their prose does not. A correction of fact on a history page is made as a dated revision entry that says what was corrected.
- **A date the department states is never carried as a scheduled item.** Stated dates in this rulemaking have been set and overridden. The site reports a stated date only inside the record of the meeting that stated it, in the past tense and attributed. The status surfaces list a forward date only when a notice fixes it, as the August 25 notice fixes October 2, or when a public body scheduled its own meeting on the record.
- **The recommendation is history.** There is one recommendation, the committee's, at its August 21 position, compared against the August 25 text on `docs/7.35.3/history/recommendation.html` and in `analysis/8-25-recommendation-comparison.md`. It is never a standing position on a page of the rule in force. Materials another party shows at a meeting, such as the department's August 21 side-by-side, are meeting record and live on the record pages.

## Where things are

| Path | What |
|---|---|
| `docs/` | The site, served from `main`. `docs/index.html` is the parts index; `docs/statute/` and `docs/about/` are site-wide pages; `docs/7.35.2/` holds the producer and laboratory pages, `docs/7.35.3/` the pages of the Part 3 rule in force, and `docs/7.35.3/history/` How the rule was made; a redirect stub sits at every retired or moved address; `style.css` and `documents/` are shared and linked by root-absolute path |
| `archive/` | Pages withdrawn from the site and kept, not served: the comment pages of each Part, withdrawn October 22, 2026, which carry an input form |
| `docs/documents/` | Source PDFs, linked from the site |
| `source-text/` | Plain-text extractions, searchable |
| `analysis/` | Extractions, deltas, research. Public |
| `amendments/` | Drafting for the practicum sections, with its own audit harness. Branch work |
| `amendments-remainder/` | Drafting for the sections outside the practicum, with its own audit harness |
| `analytics/` | The visit-counter Worker. The only wrangler config in the repo. Kept; the dashboard is at `count.medical-psilocybin.org` (`OPERATIONS.md` 1.4) |
| `ARCHITECTURE.md` | Hosts, projects, parts, paths; the decisions of September 7, 2026 and their state |
| `OPERATIONS.md` | The infrastructure inventory and the runbooks |
| `tools/` | `partlib.py` says which Part a tool works on (`--part 7.35.2`, `7.35.3`, or `7.35.4`; the default is 7.35.3) and where its pages live, its own folder and its `history/` folder (`page_paths`), and writes the `../` a history page's copy of a generated block needs (`relink`); each tool's data for a Part is in `tools/parts/<part>/`, and `check-all.py` checks every Part. `build-rule-page.py` regenerates `docs/7.35.3/rule.html` from the current extraction, sourcing the shared menu from `sync-nav.py` and running the stylesheet, counter, and provenance tools over the fresh page; `check-site.py` runs every check; `sync-nav.py`, `sync-record.py`, `sync-provenance.py`, `sync-count.py`, and `sync-css-version.py` each take `--check` |
| `tools/sync-pathways.py` | The content of `docs/7.35.3/pathways.html`: every starting license, every route, and every step. The page is generated from it, so a step, a verdict, or a citation is changed here and the tool is run. Hand-editing the page fails `check-site.py` |
| `tools/sync-recordings.py` | Pulls the caption transcripts of the department's meeting recordings into `source-text/recordings/` and keeps `INDEX.csv`. `--list` reports what the department has published that the index lacks, `--check` verifies the folder without the network, and `CORRECTIONS` holds a meeting date where a recording's title is wrong. `UPDATING.md` Event E |
| `tools/sync-status.py` | The status of each Part: the dated events, each status item's state, date, and summary, and the procession. The status surfaces on `index.html`, `history/hours.html`, `eligibility.html`, and `history/training-hours-record.html` are generated from it, so a status change is made here and the tool is run. Hand-editing a status surface fails `check-site.py` |

## Current state of truth

**Part 2.** 7.35.2 NMAC, Producer and Laboratory Requirements, is the adopted rule, in effect since June 23, 2026, published in the New Mexico Register, Volume XXXVII, Issue 12: `docs/documents/rules-7.35.2-adopted-2026-06-23-published.pdf`, 19 pages, sections 7.35.2.1 through .27. Proposed amendments to 7.35.2.7, .10, and .24 were published August 25 and went to the October 2 hearing. The Secretary of Health adopted them by the Statement of Reasons dated November 19, 2026, effective December 8, 2026: `docs/documents/rules-7.35.2-amendments-adopted-2026-12-08-approved.pdf`, 6 pages, held from the department's rules page on November 30. The adopted amendment is the August 25 proposal except that the certifying clinician definition and its references are removed, with minor wording corrections, as the hearing officer recommended (report, p. 66); the comparison is `analysis/2026-12-08-adopted-7.35.2-delta.md`. From December 8 the adopted text is the June 23 rule as amended in those three sections. As of November 30 the amendment does not appear in the New Mexico Register through Volume XXXVII, Issue 22 (November 17); the Register's schedule sets Issue 23 for December 8. The rule page states the June 23 text as amended in those three sections, effective December 8, 2026. The record from the March 24 notice through the adoption is in `tools/parts/7.35.2/sync-record.py`.

**Part 4.** 7.35.4 NMAC, Treatment Equity Fund, is proposed, not in effect: `docs/documents/rules-7.35.4-proposed-2026-10-20-published.pdf`, 7 pages, sections 7.35.4.1 through .20, published October 20, 2026 with a proposed amendment to 7.35.2.7 (`docs/documents/rules-7.35.2-amendments-2026-10-20-published.pdf`, adding eleven fund terms to the August 25 text) and the notice fixing the rule hearing for November 20, 2026, 9:00 AM, in Santa Fe and by video conference and telephone, with written comment due by its close (`docs/documents/hearing-notice-7.35.4-2026-10-20.pdf`). It follows the equity fund recommendation the Equity, Access and Cultural Considerations Committee voted 5-0 on August 18 and the Advisory Board voted 7-0 on September 11. It departs from the board vote at 7.35.4.14 (A), two sessions per later administration where the board voted three, and does not name the diagnostic evaluation or the medication among allowable expenses; the comparison is `docs/7.35.4/recommendation.html`. No written recommendation is held; the terms are taken from the department's recordings.

**The October 2 hearing.** The department's final exhibit binder, `docs/documents/rules-7.35.3-exhibit-binder-2026-10-05.pdf`, 203 pages, dated October 5, 2026 by its metadata and posted on the Sunshine Portal, is the hearing's record of written comment: Exhibit 8 runs 8.A through 8.XXX, 76 exhibits, with 8.MM withdrawn, leaving 75 written comments. Its list of exhibits ends at 8.RRR; 8.SSS through 8.XXX are in the binder and not on the list. The binder posted October 1, `docs/documents/rules-7.35.3-exhibit-binder-2026-10-01.pdf`, 153 pages, is the earlier state of the same binder: the 7.35.3 rule and the 7.35.2 amendments in words identical to the August 25 publication, 51 written comments (8.A through 8.YY, with 8.MM a second copy of 8.GG), and no anticipated revisions. The 25 comments added after it, 8.ZZ through 8.XXX, were not posted on the department's rules page, although the hearing notice says written comments "will be published on the agency website ... within 3 days of receipt"; as of November 15, 2026 they appear only in the final binder. `analysis/2026-11-09-response-crosswalk.md` sets each written comment and each hearing speaker against the topics of the November 9 response. The department's recording of the hearing is posted on the Sunshine Portal (`ARCHITECTURE.md` 3.1), not on the department's rules page, and is registered in both Parts' records as `recording-2026-10-02-hearing`; it was found there on November 15, 2026. No transcript by the department is posted. The hearing officer, Craig T. Erickson, reported on November 13, 2026, `docs/documents/rules-7.35.3-hearing-officer-report-2026-11-13.pdf`, 66 pages, recommending adoption of Exhibit 1 as revised by the November 9 response (Exhibit 9) and of the 7.35.2 amendments except the certifying clinician definition, and sent it to the Secretary with `docs/documents/rules-7.35.3-transmittal-letter-2026-11-13.pdf` the same day. The gap `gap-hearing-2026-10-02` closed in both Parts' records with the report. The department's rulemaking documents are posted in two places, its rules page and the Sunshine Portal; `ARCHITECTURE.md` 3.1 says what each carries and how to read it.

**The response to comments on 7.35.3.** The department's office of general counsel responded in writing to the public comments on November 9, 2026, addressed to the hearing officer: `docs/documents/rules-7.35.3-response-to-comments-2026-11-09.pdf`, 10 pages, held from the department's rules page on November 15. It proposes revisions to the text heard October 2 and is not adopted text. Among them: removing the certifying clinician, its controlled-substance registration, and the in-person examination, with practitioners certifying patients through a department screening tool and referral; striking the landlord statement at 7.35.3.11; revised staffing ratios at 7.35.3.20 (H); enrollment processing of 10 business days at 7.35.3.8 (C); and one group session in both reciprocity provisions. It does not address the proposed amendments to 7.35.2 NMAC; the certifying clinician left the 7.35.2.7 definitions on the hearing officer's recommendation. Its event is `e-2026-11-09` in the Part 3 record. The adopted rule carries its revisions with differences: no five-year retention for practitioners and facilitators, "advanced practice nurse practitioner with certification to conduct psychotherapy" where the response said "advanced practice registered nurses", the Native American curriculum wording unchanged, and seventeen screening-tool items where the response listed twelve. The comparison is `analysis/2026-12-08-response-commitments-vs-adopted.md`.

**Part 3.**

7.35.3 NMAC is **adopted, effective December 8, 2026**: `docs/documents/rules-7.35.3-adopted-2026-12-08-approved.pdf`, 20 pages, sections 7.35.3.1 through .28, posted on the department's rules page as "7.35.3 NMAC Approved Rule" and held from it on November 30, 2026. The Secretary of Health adopted it, with the 7.35.2 amendment, "as revised in response to public comments" by the Statement of Reasons dated November 19, 2026 by its handwritten date: `docs/documents/rules-7.35.3-statement-of-reasons-2026-11-19.pdf`, 5 pages, a scan with no text layer, its text taken by OCR into `source-text/` with the lines the scan's framing cuts off listed there. Its event is `e-2026-11-19` in both Parts' records. As of November 30 the adopted text does not appear in the New Mexico Register through Volume XXXVII, Issue 22; Issue 23 is scheduled for December 8. The adopted rule supersedes the revised proposed rule published August 25, 2026, `docs/documents/rules-draft-2026-08-25-published.pdf`; every difference is in `analysis/2026-12-08-adopted-7.35.3-delta.md`.

Against the August 25 text, the adopted rule removes the certifying clinician, its controlled-substance number, its module and continuing education, and the in-person examination; the patient's practitioner certifies after a department screening tool listing 17 conditions at 7.35.3.8 (F), with referral to a medical provider. It replaces the landlord statement with an attestation of awareness of legal risk, sets staffing at 7.35.3.20 (H)(5) at one practitioner per nine patients and one more practitioner, facilitator, or qualified student per three, cuts enrollment processing to 10 business days, splits the burden of proof at 7.35.3.27 (L), requires five-year record retention for healing centers and educational programs, and broadens the weapons ban at 7.35.3.20 (B) to anyone entering. It keeps the 65 didactic hours, the 10 simulated patient hours, and the 100 and 120 practicum hours.

**The site states the adopted rule as its primary content.** The rule page, built by `tools/build-rule-page.py`, the routes, the eligibility tables, and the front page are revised to the adopted text, and the record (`tools/sync-record.py`), the provenance chain, the Documents menu, and the status surfaces (`tools/sync-status.py`) state the adoption. The comparative pages of the rulemaking moved unedited on December 1, 2026 to How the rule was made, `docs/7.35.3/history/`: the section-by-section changes, which carry the August 25 to adopted transition as their top layer, the recommendation, the comments and the November 9 response, the training hours model and its record, what a practicum change touches, the controlled-substance number, and the specialized domains. A redirect stub at each old address carries the reader and the fragment to the new one.

The committee's recommendation stood at its **August 21 position** when the August 25 text was published: 80 didactic hours with minimums in nine content areas, a staged practicum of 114 hours for licensed providers or 102 for facilitators closing in case presentation and consultation, stated in full beside the August 25 text on `docs/7.35.3/history/recommendation.html` and recorded in `analysis/8-21-committee-extraction.md`. What the August 25 text took, altered, and declined is `analysis/8-25-recommendation-comparison.md`. The adopted rule keeps the August 25 hours.

The July 23 publication was set aside, on the record by the August 14 board meeting with no set-aside notice held, and is superseded. The August 25 text and earlier documents are history. Cite them only on a history page, in the record, or where a page of the rule in force says what the adopted rule changed. The delta from the July 23 text to the August 25 text is `analysis/8-25-published-delta.md`.

The chain data lives in `tools/sync-record.py` (`DOCUMENTS`, rows marked `chain`), and `tools/sync-provenance.py` reads it and holds the chain narrative (`CHANGED`). When a document supersedes the current one, edit those two first, and regenerate the rule page with `tools/build-rule-page.py` from the new extraction; the tool runs again since August 26 and stamps the shared chrome itself.
