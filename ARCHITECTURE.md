# Site architecture

What exists, what was decided on September 7, 2026, and what is still open. Read this before
adding a page, a part, a hostname, or a project. `OPERATIONS.md` holds the infrastructure
facts and the runbooks; `CLAUDE.md` holds the standing rules; `UPDATING.md` says what to
touch when the rulemaking moves.

The words used here: a **host** is a hostname such as `rules.medical-psilocybin.org`; a
**project** is one deployable thing that answers on one host; a **part** is one Part of
Chapter 35, Title 7 NMAC, such as 7.35.2; a **page** is one HTML file.

---

## Part 1: The hosts

One host per project. Projects link to each other by absolute URL and share nothing at build
time. This was decided before September 2026 and stands.

| Host | Serves | Today (built) | Decided (not yet built) |
|---|---|---|---|
| `medical-psilocybin.org` | The hub: what this is, what it covers, where each area lives | The hub Worker is deployed and routed on the host (repository `medical-psilocybin.org`); a Cloudflare redirect rule still sends every path to `rules.` until it is disabled in the dashboard (`OPERATIONS.md` 4.3) | The hub answers |
| `www.medical-psilocybin.org` | The hub, same page | Same route, same redirect rule | Same |
| `rules.medical-psilocybin.org` | Analysis of the rules, and only that | This repository, `docs/` on `main`, GitHub Pages | The same host, with one path per part: `/7.35.2/`, `/7.35.3/` |
| `count.medical-psilocybin.org` | The visit counter and its dashboard | The `nmmpab-count` Worker in `analytics/` | Unchanged. Every new host is added to its allowed origins |
| `pathways.medical-psilocybin.org` | One pathway per role: what its rule requires, where each item comes from, agency by agency, and what is not yet known; a drafter for the two documents 7.35.2.8 names | Built September 7, 2026, one folder per role since September 8: `/producers/`, `/testing/`, `/practitioners/`, `/facilitators/`, `/healing-centers/`, `/educational-programs/`, `/patients/`. The producer pathway is worked for the City of Santa Fe and Santa Fe County; since December 3, 2026 the Part 3 roles state the adopted 7.35.3 NMAC, effective December 8, 2026, cited to its subsection and page, and producers and testing cite 7.35.2.7, .10, and .24 as amended; `/clinicians/` is a stub, out of the navigation, saying the adopted rule has no certifying clinician | Other jurisdictions one at a time; a facility-address selector once a third jurisdiction exists ("Location selector" below); other tools follow the same pattern, one project each |
| `nm.medical-psilocybin.org` | The front door for New Mexico: four doors (produce, provide, train, get care), one row per role with its status, what its rule asks, the state fee, and what is not answered; it links to the pathways site for each role's steps and to this site for the text | Put up December 4, 2026 as a preview (repository `nm.medical-psilocybin.org`): one page, marked as a preview and kept out of search indexes; the question box, the sign-up, and the booking link do nothing; counted since December 5, 2026 | The preview mark comes off; one host per state on the same pattern once a second state exists |
| `research.medical-psilocybin.org` | The Core / Extended Data Set recommended by the Research and Continuous Improvement Committee; signed, so it is its own host (below) | Built September 11, 2026 (repository `research.medical-psilocybin.org`): one page and the files beside it at fixed addresses, Summary, Schema, workbook, JSON Schema, CSV, and three diagrams, with a files table carrying size and SHA-256. Not counted | A later revision replaces the files at the same addresses and moves the previous ones to `archive/<date>/` |

The rules site is the neutral reference and stays free. Anything paid, donation-funded, or
signed lives on another host. The rules site itself names no author in any committed file.

---

## Part 2: The rules site

### 2.1 Paths

The part number is the path. `rules.medical-psilocybin.org/7.35.3/` is the Training and
Education rule; `/7.35.2/` is the producer and laboratory rule. The number is how the
department, the board, the Register, and the hearing notice refer to each document, and it
does not change when a part's subject is described differently.

Inside a part, page file names are short slugs (`pathways.html`, `rule.html`) and page
**names** are plain language chosen for the reader ("Routes to a permit", "For producers").
The name is set once, in `NAMES` in `tools/sync-nav.py`, and the title, the H1, and the menu
label are generated from it. `tools/check-site.py` fails when they differ.

Paths shared by every part sit beside the parts, not inside them:

```
docs/
  index.html          the parts and their states; the entry to the rules site
  CNAME               rules.medical-psilocybin.org; deleting it takes the host down
  style.css           one stylesheet, linked by content hash
  documents/          every source PDF, flat, dated file names (unchanged from today)
  statute/            Article 2D section by section, and which part carries each section
  about/              how the site is built: method, verification tiers, the counter, corrections; site-wide
  board/              the board and its seven committees; five have no rule part yet
  7.35.2/             Part 2 pages: the rule in force
  7.35.3/             Part 3 pages: the rule in force
  7.35.3/history/     How the rule was made: the comparative pages of the Part 3 rulemaking
  7.35.4/             Part 4 pages: the proposed rule
```

Every address the site has used still answers. The root addresses of the site before
September 7, 2026 are redirect stubs into the Parts, and the Part 3 addresses of the pages
moved to `history/` on December 1, 2026 are redirect stubs into `history/`. A stub into
`history/` carries the reader's `#fragment` forward with `location.replace`, so an old link
to an anchor still lands on it, and `check-site.py` verifies each stub's target and anchor.

### 2.2 What a part contains

Every part follows the same shape, so a reader who has learned one can read the other and a
session that has built one can build the next. A Part's own folder holds the rule in force;
its `history/` folder holds How the rule was made.

| Page | Owns | Built by |
|---|---|---|
| `index.html` | Where this part stands: in effect, amended, adopted and awaiting its effective date, or proposed; the next fixed date | status tool |
| `rule.html` | The rule in force, every section verbatim; for a proposed Part, the proposed text, marked as proposed | `tools/build-rule-page.py` from the official extraction |
| `record.html` | The dated chain of meetings and filings for this part, and its document rows | record tool |
| Pages by audience | One page per kind of reader the rule reaches ("For producers", "For testing laboratories", "Routes to a permit") | hand-maintained or a content tool |
| `history/changes.html` | What each publication changed, one layer per transition, newest on top, through the adopted text | hand-maintained |
| `history/` pages | The comparative pages of the rulemaking: recommendations beside the text, comments and responses, models of contested quantities | hand-maintained, unedited once moved |

Part 3 has five pages of the rule in force, `index`, `rule`, `pathways`, `eligibility`, and
`record`, and eight in `history/`: `changes`, `recommendation`, `comments`, `hours`,
`training-hours-record`, `deferred`, `cs-number`, and `specialization`. Part 2, built
September 7, 2026, has five: `index`, `rule`, `producers`, `laboratories`, and `record`; it
has no history pages, and its menu's How the rule was made group links its record's events and
the Part 3 history, with which its amendment was heard. Part 4, built October 22, 2026, has
five: `index`, `rule`, `fund` (by who the rule reaches), `recommendation` (the September 11
board vote beside the proposed text, in the committee-material form of `WRITING-STANDARD.md`),
and `record`. When Part 4 is adopted, its `recommendation` page moves to `7.35.4/history/`.
The `comment` page of each Part was withdrawn on October 22, 2026; its address is a stub and
the page is kept in `archive/comment-pages/`.

### 2.3 The tools are per part

Since September 7, 2026 every tool asks `tools/partlib.py` which Part it is working on
(`--part 7.35.3`, the default) and where that Part's pages live, and `check-site.py` checks the
Part's pages and the root together. Each tool still holds its data in constants at the top of
the file (`NAMES`, `GROUPS`, `STATUS`, `EVENTS`, `DOCUMENTS`, `STARTS`, `ANNOTATIONS`), and
since September 7, 2026 that data lives in `tools/parts/<part>/<tool>.py`, one file per tool
per Part, executed into the tool's namespace by `partlib.load_data()`; the tools hold code
only. A tool with no data for a Part stops with a plain message rather than writing one
Part's content into another's folder, and the pathways tool does nothing for a Part with no
routes. `tools/check-all.py` runs the checks for every Part.

The tools find a Part's pages through `partlib.page_paths()`, which lists the Part's folder
and then its `history/` folder, and key them by their path inside the Part (`rule.html`,
`history/hours.html`). A slug names one page across both folders, so `NAMES` and `REVISIONS`
are keyed by slug alone. The generated blocks are written for a page at the top of the Part;
`partlib.relink()` adds the `../` a history page's copy needs, and `check-site.py` takes it
off again before comparing menus.

### 2.4 The statute layer

The statute is NMSA 1978, Sections 26-2D-1 through 26-2D-11, Article 2D of Chapter 26,
enacted as Laws 2025, Chapter 73, effective June 20, 2025. Its short title, set by 26-2D-1,
is the Medical Psilocybin Act, and that name is used in prose. Citations use the compiled
section: "Section 26-2D-7 NMSA 1978". The bill number, Senate Bill 219, is cited only for
legislative history and for the bill's Sections 12 through 14, which amended other chapters.

`docs/statute/` carries Article 2D section by section, and for each section the part that
carries it, built September 7, 2026: 26-2D-7 is cited as authority by Parts 2, 3, and 4, two adopted and one proposed;
26-2D-11 by the proposed Part 4, from October 22, 2026; 26-2D-8, -9, and -10 are carried by
no published part. The statute folder is a
site-wide page outside any Part, listed in `SITE_DIRS` in `tools/partlib.py` and checked by
`check-site.py` with the root pages.

### 2.5 The board layer

`docs/board/` carries the Medical Psilocybin Advisory Board and its seven committees:
Patient Qualification and Safety; Dosage, Administration and Clinical Practice; Propagation;
Research and Continuous Improvement; Equity, Access and Cultural Considerations; End of Life
Care; Training and Education. Two committees have produced a rule part. The other five have a
page that states their meetings on the record and that no rule part is published. A committee
page never predicts a part number.

### 2.6 The history section

How the rule was made is each Part's account of the rulemaking that produced its rule in
force: the comparative pages written while the rule was proposed, moved into `history/` when
the rule was adopted, unedited. Each history page opens with one banner, generated by
`tools/sync-nav.py` from `HISTORY_BANNER` in the Part's data, saying that the page documents
the rulemaking and naming the adopted rule and its effective date. The menu has two groups
per Part, The rule in force and How the rule was made.

A history page is never revised to the rule in force. Its prose, its dates, and its tense
stay as written; the banner supplies the present. Its menu, banner, links, and provenance
block change with the tools, and a correction of fact is a dated revision entry. The top
layer of `history/changes.html` is the last proposed text against the adopted text, and an
amendment to an adopted Part adds a layer above it (`UPDATING.md` Event F).

---

## Part 3: Sources

Every statement on the site rests on a document that a member of the public can obtain
without asking anyone. The documents the site relies on are held in `docs/documents/`, with
a searchable extraction in `source-text/`, and listed in the register on the record page.

The official text of an adopted part is the New Mexico Register issue that adopted it, or
the compiled NMAC file for the part. Both are published by the State Records Center and
Archives. The Register issue is the source for the rule page; the compiled file is the source
once the part has been amended, because it carries the history notes.

### 3.1 Where the department's documents are posted

Two public places carry the department's rulemaking documents. Check both when an event
happens; neither is complete without the other.

| Where | What it carries | How to read it |
|---|---|---|
| The department's rules page, https://www.nmhealth.org/about/asd/cmo/rules/ | Proposed texts, notices, the exhibit binder posted the day before a hearing, responses to comments. For 7.35.3 it links the written comments received by October 1, 2026 as one item, "7.35.3 Public Comment submitted by October 1, 2026", and as of November 15, 2026 carries none received after that date, nor the final exhibit binder | Each document is served at `https://www.nmhealth.org/publication/view/rules/<id>/`. The ids are sequential across the whole department, and the response header `content-disposition` carries the file name, so a scan of the ids after the last known one finds new rulemaking documents without opening each file |
| The Sunshine Portal, the state's transparency portal, Rule Hearing Search: https://statenm.my.salesforce-sites.com/public/SSP_RuleHearingSearchPublic (linked from https://www.sunshineportalnm.com/) | One record per noticed rule hearing: the purpose, the summary, how and when to comment, the hearing details, and the hearing's files. The 7.35.3 record carries the proposed rule, the 7.35.2 amendments, the notice, the final exhibit binder, the hearing recording, and the response to comments. The recording of the October 2 hearing is posted here and not on the department's rules page | Search with Agency set to Department of Health and the hearing-date filter set to All, then View Details. Each file is a Salesforce content link of the form `https://statenm.my.salesforce.com/sfc/p/#4100000137C2/a/<id>/<key>`, which opens in a browser viewer with a download button. The page and the viewer need JavaScript; a plain HTTP fetch of either returns only a script shell |

The 7.35.3 file links on the Sunshine Portal, as listed November 15, 2026:

| File as the portal names it | Link |
|---|---|
| 7.35.3 NMAC New Rule | https://statenm.my.salesforce.com/sfc/p/#4100000137C2/a/UW00000BBBhl/4MVojPa6w2PeVsHdjtoafEqmqIk23NkyVGBgiOq9vL0 |
| 7.35.2 NMAC Amendments | https://statenm.my.salesforce.com/sfc/p/#4100000137C2/a/UW00000BBBeX/myjBTK13xXZiL9cWq8p12MJx5gPE2zgdjAedfz4gwRA |
| 7.35.2, 3 NMAC Notice of Hearing | https://statenm.my.salesforce.com/sfc/p/#4100000137C2/a/UW00000BBBg9/vRtTdR7wSrAuFm0vlhdXE34iDyowrxJh7HtrrQIDIrg |
| 0. 7.35.3 NMAC Exhibit Binder Final | https://statenm.my.salesforce.com/sfc/p/#4100000137C2/a/UW00000BgXE9/y5xSY_gTinbYogo1hsTj5fy3sde8G6VoUhKzTLjSit8 |
| Medical Psilocybin Rules Hearing 10226 - Recording (MP4) | https://statenm.my.salesforce.com/sfc/p/#4100000137C2/a/j80000003o0H/E7HWX6gYGpsHosAJVdrlOAm_E_0QSkYRvmeF1CRYejw |
| DOH Response Letter to Public Comments 11-9-26 | https://statenm.my.salesforce.com/sfc/p/#4100000137C2/a/j80000003o3V/8_uO6VK4FpnTi2H9NQtW8Z5jaLvsQTQZi8au_A36kFY |

The same search returns a second Department of Health record for 7.35.3, titled "CANCELED -7.35.3 NMAC Medical Psilocybin Patients, Certifying Clinicians, et al", whose purpose reads "CANCELED. RULEMAKING TO BE RESCHEDULED." It is the portal's record of the hearing first set with the July 23 publication. Its details page has not been read, so the site does not yet cite it.

A cloud session reaches these hosts only when its environment allows them: `www.nmhealth.org` for the rules page; `statenm.my.salesforce-sites.com`, `statenm.my.salesforce.com`, `statenm.file.force.com`, `b.static.lightning.force.com`, and `www.sunshineportalnm.com` for the Sunshine Portal.

### 3.2 Private material

Working notes, drafts, meeting summaries, and any material that lives in a private workspace
are research. They inform the site and are never linked from it. No committed file carries a
link to, an identifier of, or the name of a page in a private workspace. Material that was
copied from one is replaced by the public document it stands for.

---

## Part 4: The repository

### 4.1 Today

```
docs/                    the site: the parts index, the stubs, statute/, about/, 7.35.2/, 7.35.3/, style.css, documents/
analysis/                extractions, deltas, research (Part 3)
source-text/             plain-text extractions (Part 3, the statute, 7.35.2)
Document Register/       original PDFs as received
amendments/              drafting for the practicum sections (Part 3), own audit harness
amendments-remainder/    drafting for the sections outside the practicum (Part 3), own audit harness
analytics/               the counter Worker; the only wrangler config in the repository
tools/                   the site tools, Part-aware through partlib.py
CLAUDE.md  WRITING-STANDARD.md  UPDATING.md  ARCHITECTURE.md  OPERATIONS.md  README.md
```

### 4.2 Decided

```
docs/                    the site, as in Part 2.1
parts/7.35.2/            analysis/, source-text/, drafting/, site.py
parts/7.35.3/            analysis/, source-text/, amendments/, amendments-remainder/, site.py
statute/                 the enrolled bill, the compiled Article 2D, analysis
board/                   board and committee extractions that belong to no single part
tools/                   part-aware tools
analytics/               unchanged
Document Register/       unchanged
```

`redesign/` was removed on September 7, 2026 and is recoverable from history.

The `parts/` and `statute/` folders are not yet made. The two drafting harnesses in
`amendments/` and `amendments-remainder/` read `source-text/` and `docs/documents/` by fixed
path and pass every one of their checks (245 and 772 on September 7, 2026); they are in use
for the October 2 hearing. The folder move waits until after the hearing so that nothing
those harnesses read moves under them.

The repository is public today and may become private later. Neither state changes what is
committed: nothing that names the compiler, nothing from a private workspace, no secret.

---

## Part 5: State of the decisions

| Decision | State | Where it lands |
|---|---|---|
| One host per project; the hub at the apex; `rules.` for rule analysis only | Decided | Part 1 |
| Parts as paths named by part number | Built September 7, 2026: `docs/7.35.3/`, the parts index, the stubs | Part 2.1 |
| Page names in plain language, set in one place | Decided; already the rule for Part 3 | Part 2.1 |
| One repository for the rules site, all parts | Decided; the `parts/` folder move waits until after the October 2 hearing | Part 4 |
| Statute cited by compiled section; the Act's name kept | Done September 7, 2026: the sweep of the pages and the tool data, and `docs/statute/` | Part 2.4 |
| No private-workspace references in any committed file | Done September 7, 2026 | Part 3 |
| Status vocabulary | Kept as `tools/sync-status.py` has it until it is cleaned up | |
| Part 2 pages | Built September 7, 2026: six pages in `docs/7.35.2/`, from the Register text and the department's rulemaking documents | Part 2.2 |
| Hosting for `rules.` | GitHub Pages stays while the repository is public. Moves to Cloudflare when the repository goes private | `OPERATIONS.md` Part 4 |
| The hub at the apex | Built and deployed September 7, 2026; answers once the redirect rule is disabled, one dashboard action | `OPERATIONS.md` 4.3 |
| Application hosts | `pathways.` built September 7, 2026; each further one gets its own project and repository | Part 1 |
| Committee material on any page | Never the basis of a requirement. Minutes, framework outlines, and other documents that predate a rule's promulgation appear only in a labeled block that checks each item against the adopted text, with the result stated per item | `WRITING-STANDARD.md` |
| Location selector on `pathways.` | Planned, not built. A zip code narrows to candidate jurisdictions; the facility address settles city against unincorporated county, because postal zip codes cross municipal boundaries. Built on one data file per jurisdiction, keyed to the rule's record numbers, once a third jurisdiction is written | Part 1 |
| Paid tools, donations | Later. Not on `rules.` | Part 1 |
| Diff of the enrolled bill against the compiled Article 2D | Parked; about an hour of work | Part 2.4 |

### The order of work

1. This document and `OPERATIONS.md`, and the pointers in `CLAUDE.md` and `README.md`.
2. The layout move: `docs/` by Part, redirect stubs, part-aware tools, `redesign/` removed,
   private-workspace references removed, the official 7.35.2 text held. Done September 7,
   2026. The `parts/` folder move is deferred to after the hearing (Part 4.2).
3. Part 2: the official adopted text, the March 24 notice, the hearing exhibits, the
   department's response to comments, and the hearing officer's report into
   `docs/documents/`; the rule page built; the index, the two audience pages, the record,
   and the comment page. Done September 7, 2026.
4. The citation sweep to compiled-section form, and `docs/statute/`. Done September 7, 2026.
5. The hub at the apex, its own project. Built September 7, 2026; the redirect rule is the
   owner's switch.
