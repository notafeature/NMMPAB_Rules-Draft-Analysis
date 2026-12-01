# What to change when something happens

This is a propagation map. Something happens to a rule: a meeting, a proposal, an adoption,
an amendment, a published document. This file says where that lands on the site.

It answers one question: **"I have new source material. What do I have to touch?"**

It is not a style guide and not a philosophy. If you need to know what a page is for, open
the page. `WRITING-STANDARD.md` holds the writing rules and `CLAUDE.md` the standing facts.

Each Part has two kinds of page. **The rule in force**: for 7.35.3, `index`, `rule`,
`pathways`, `eligibility`, and `record` in `docs/7.35.3/`; for 7.35.2, `index`, `rule`,
`producers`, `laboratories`, and `record` in `docs/7.35.2/`. **How the rule was made**: the
comparative pages of the rulemaking, for 7.35.3 the eight pages in `docs/7.35.3/history/`.
7.35.4 is proposed, and its six pages state it as proposed. A new fact about a rule lands on the
pages of the rule in force and in the record. A history page is not revised to it: its prose
stays as written, and only its menu, banner, links, and provenance block change (`CLAUDE.md`,
Constraints). The parts index is `docs/index.html`, and a redirect stub sits at every retired
or moved address. The facts that go stale fastest live in generated
regions: five sync tools own the menu, the record, the status
surfaces, the routes, and the provenance blocks, and `tools/check-site.py` fails when any
page drifts from its tool. The order of work for any event is therefore: **documents first,
then the tool data, then the run, then the hand-maintained prose, then the checks.** Every
tool takes `--part` (7.35.2, 7.35.3, or 7.35.4; the default is 7.35.3), and each Part's data lives in
`tools/parts/<part>/`; `tools/check-all.py` runs the checks for every Part.

---

## Part 1: The trigger events

### Event A. A proposed rule or a proposed amendment is published

This is the event for a Part still in rulemaking, such as 7.35.4, and for a proposed
amendment to an adopted Part. The comparison it produces is history the moment the text is
adopted: once adopted, Event F applies. The heaviest event. Every page citation is keyed to a section number and a PDF page number,
and **both move between drafts.** A published draft has always renumbered something.

| Order | Touch | Why |
|---|---|---|
| 1 | `docs/documents/rules-draft-YYYY-MM-DD-*.pdf` | the file itself, dated name |
| 2 | Extract text to `source-text/`, diff against the draft it supersedes | see Part 4 |
| 3 | Write the diff to `analysis/DATE-delta.md` | before editing any page |
| 4 | `tools/sync-record.py` | the DOCUMENT event in `EVENTS`, the new register row in `DOCUMENTS` with `"chain": True` and `"status": "current"`, and the superseded row restated as superseded. Run it |
| 5 | `tools/sync-provenance.py` | a `CHANGED` entry for the new document: what it changed, which is the chain narrative every page's provenance block carries. Run it |
| 6 | `tools/sync-nav.py` | `MENU_DOCUMENTS`: the dropdown carries the register, the current operative text, and the documents of the most recent meeting or filing, per `DOCUMENTS_CONTRACT`. Run it |
| 7 | `tools/build-rule-page.py` | point `SOURCE` at the new extraction, update `DOC`, `DOCDATE`, and the hero constants, review `ANNOTATIONS`, run it. The script regenerates `docs/7.35.3/rule.html` with the shared menu imported from `sync-nav.py` and then runs the stylesheet, counter, and provenance tools over the fresh page itself. The August 2026 refusal-to-run is retired with the chrome that caused it |
| 8 | `tools/sync-status.py` | any `STATUS` item whose state or summary the new draft changes, and any date in `DATES`. Run it |
| 9 | `tools/sync-pathways.py` | every step citation carries a section number and a `#page=N` anchor; re-cite against the new PDF. Run it |
| 10 | `docs/7.35.3/history/changes.html` | **add a new diff layer on top.** Previous published vs new published. Older layers stay, unedited, with their own pagination |
| 11 | Every page in the fact index (Part 2) whose figure changed, and every remaining `#page=N` anchor in hand-maintained prose | old anchors are wrong the moment the PDF changes |
| 12 | `tools/sync-provenance.py` → `REVISIONS` | a dated entry for each page whose content changed, then run it again |
| 13 | Run the checks (Part 3) | |

**The trap that has caught three sessions:** a figure that was deferred, tabled, or sent back
to committee can still change in the next published draft. July 23 raised the shared didactic
module from 25 to 30 while it was deferred. Diff every provision. Do not assume anything
carried forward.

### Event B. A meeting happens

| Touch | Why |
|---|---|
| `docs/documents/NMMPAB-YYYY-MM-DD-*-transcript.pdf` | and the plain text in `source-text/`, so it is searchable |
| `tools/sync-record.py` | the MEETING event: what happened, outcome first; what changed as one state transition per line, each linking the page that owns the fact; documents attached by slug, with a register row stating whether the transcript carries speaker labels; an absence stated with a gap id where no record is filed yet. Run it |
| `tools/sync-status.py` | any `STATUS` item the meeting moved, and any date in `DATES` it changed. Run it |
| The page that owns whatever was decided | Part 2 |
| `tools/sync-provenance.py` → `REVISIONS` | a dated entry per changed page. Run it |
| Run the checks (Part 3) | |

A meeting changes the *record*. It does not change the rule text until a draft is published.
Where the meeting and the current draft disagree, state both and attribute each.

### Event C. A document lands that is not a rule draft

Recommendations, public comment, presentations, the hearing notice.

| Touch |
|---|
| `docs/documents/`, and `source-text/` for anything that will be cited |
| `tools/sync-record.py`: a register row, attached to the event it belongs to; if it closes a gap, remove the gap row and the event's absence line together, because `validate()` requires the two to agree. Run it |
| `tools/sync-nav.py` if it is a document of the most recent meeting or filing, per the dropdown contract. Run it |
| The one page it bears on, and its `REVISIONS` entry |
| Run the checks (Part 3) |

### Event D. A date or a deadline changes

Dates are the most duplicated fact on the site, but most of the copies are now generated.
Change the date in `tools/sync-status.py` (`DATES`, and every `STATUS` summary that names
it) and in `tools/sync-record.py` (the SCHEDULED event), update the dropdown subtitles in
`tools/sync-nav.py` if they name it, and run all three. Then grep the fact index for the
copies that live in hand-maintained prose and correct each one; see Part 2. History pages
keep the dates they were written with. Grep first, then edit.

### Event E. The department publishes a meeting recording

The department posts a recording weeks after the meeting. `tools/sync-recordings.py` reads
the department's meeting records page, a search of its YouTube channel, and the channel's
Medical Psilocybin playlist, and pulls the captions of any recording `INDEX.csv` does not
list.

| Touch | Why |
|---|---|
| `python3 tools/sync-recordings.py --list` | reports what is new and writes nothing |
| `python3 tools/sync-recordings.py` | writes the `.vtt` and the `.txt` to `source-text/recordings/` and adds the index row |
| `source-text/recordings/MISSING.md` | by hand, for a recording found only on the channel or a department link that resolves to no video; the tool reports both |
| `CORRECTIONS` in the tool | where a title carries the wrong date: the date the record supports and the basis, which the tool writes into the index row |
| `tools/sync-record.py` | where the recording closes or changes a gap: Event C |
| `python3 tools/sync-recordings.py --check` | every index row has its two files, every `.txt` is what its `.vtt` produces, and the index is in order |

A rule hearing's recording is a different case. The department posts it with the hearing's
record on the Sunshine Portal, not on its YouTube channel or its rules page, so the tool does
not find it. Check the portal's record for the hearing (`ARCHITECTURE.md` 3.1) and register the
recording by hand as a row with no file, linking the portal.

A caption transcript is a copy of the recording. Where the two disagree, the recording
governs, and a quotation from a transcript is the caption text, errors included.

### Event F. A rule is adopted, or an adopted rule is amended

The event of November 19, 2026, when the Secretary of Health adopted 7.35.3 NMAC and the
amendment to 7.35.2.7, .10, and .24, effective December 8, 2026, and of any later amendment
to an adopted Part. An amendment is published as a proposal first (Event A); this event is
its adoption. The adopted text becomes the rule in force on its effective date, and the
rulemaking that produced it becomes history.

| Order | Touch | Why |
|---|---|---|
| 1 | `docs/documents/`, `source-text/` | the adopted or approved text, the Statement of Reasons, and, when it is published, the New Mexico Register issue, each under a dated name |
| 2 | `analysis/DATE-adopted-<part>-delta.md` | every difference between the last proposed text and the adopted text, written before any page is touched |
| 3 | `tools/sync-record.py` | the adoption event; the adopted text as the chain's current row; the proposal restated as superseded; the effective date as a fixed date. Run it |
| 4 | `tools/sync-provenance.py` → `CHANGED` | what the adopted text changed. Run it |
| 5 | `tools/sync-nav.py` → `MENU_DOCUMENTS` | the adopted text, the amendment if any, and the Statement of Reasons. Run it |
| 6 | `tools/build-rule-page.py` | the rule page states the text in force: the rule as amended, with each amended section's history note and effective date. Before the effective date it states the text then in force and notes the adopted change and its date at the provision |
| 7 | `tools/sync-status.py` | the Part's state: adopted, effective date. Run it |
| 8 | The pages of the rule in force, and `tools/sync-pathways.py` | every requirement the adopted text changed, cited to the adopted text's subsection and page; the fact index (Part 2) lists where each fact is stated |
| 9 | `docs/<part>/history/changes.html` | a new top layer, How the rule was made: the last proposed text against the adopted text, from the delta in step 2. Older layers stay unedited |
| 10 | Pages that compared proposals | when the adoption ends a comparison, the page moves to the Part's history section unedited (`OPERATIONS.md` 3.2a); its old address becomes a stub |
| 11 | `docs/index.html`, `docs/statute/` | the Part's state on the parts index, and the state named for each section the Part carries |
| 12 | `tools/sync-provenance.py` → `REVISIONS` | a dated entry per changed or moved page. Run it |
| 13 | Run the checks (Part 3) | |

When the New Mexico Register publishes the adopted text, compare it with the approved text
the site was built from. The Register governs; a difference is stated at the provision and
the rule page's source moves to the Register issue (`ARCHITECTURE.md` Part 3).

---

## Part 2: The fact index

**Which pages assert which fact about the rule in force, in hand-maintained prose.** The
index covers the pages of the rule in force, the parts index, and the statute page. History
pages are outside it: they record what was proposed and are not revised when a rule changes.
A fact that also lives in a tool's data (a status summary, a record event, a pathways step,
the rule page) is corrected in that tool, once; this table maps the copies that are still
corrected page by page. Regenerate it when pages are added or content moves; a stale
version of it is how one fact ended up owned by two pages.

The page column below was measured on December 1, 2026, when the comparative pages moved to
`docs/7.35.3/history/` and before the pages of the rule in force were rewritten to the
adopted text. Regenerate it after that rewrite lands.

| Fact | Owned by | Pages that assert it in prose, December 1, 2026 |
|---|---|---|
| Effective date, December 8, 2026 | each Part's `index.html` (status) | parts index |
| No certifying clinician in the adopted rule | `7.35.3/rule.html` | 7.35.2 index, producers, rule; 7.35.3 eligibility, index, pathways, rule |
| No controlled-substance number | `7.35.3/rule.html` | 7.35.3 eligibility, index, rule; statute |
| Practicum 100 / 120 | `7.35.3/rule.html` | 7.35.3 eligibility, index, rule |
| Didactic 65 plus 10 simulated | `7.35.3/rule.html` | 7.35.3 index, pathways, rule |
| Enrollment processing, 10 business days | `7.35.3/rule.html` | 7.35.3 rule |
| Screening tool, 17 items | `7.35.3/rule.html` | none |
| Staffing ratio, 1 per 9 and 1 per 3 | `7.35.3/rule.html` | none |
| Waiver deadlines, December 31, 2027 | `7.35.3/rule.html` | 7.35.3 eligibility, rule |

`rule.html` appears in these rows because the whole page, annotations included, is generated
by `tools/build-rule-page.py`; a change to it is made in that script's data and the
script is run. Hand-editing the page is how drift started in August 2026 and is over.

**Regenerate it:**

```bash
cd docs && python3 - <<'PY'
import glob, re, os
pages = {}
# the pages of the rule in force and the parts index; history/ is left out
for f in sorted(glob.glob('7.35.[23]/*.html') + ['index.html', 'statute/index.html']):
    s = open(f).read()
    if 'http-equiv="refresh"' in s: continue
    b = s[s.index('</head>'):]
    b = re.sub(r'<header class="topbar">.*?</header>', '', b, flags=re.S)
    b = re.sub(r'<script.*?</script>', '', b, flags=re.S)
    b = re.sub(r'<!-- (\w+(?: \w+)?): generated by tools/[a-z-]+\.py, '
               r'do not hand-edit -->.*?<!-- /\1 -->', '', b, flags=re.S)
    pages[f[:-5]] = b
FACTS = [("effective date", r'December 8, 2026'),
         ("certifying clinician", r'certifying clinician'),
         ("practicum 100/120", r'100 hours|120 hours|100 and 120'),
         ("staffing ratio", r'every nine patients'),
         ("waiver dates", r'December 31, 2027')]   # add rows as facts are added
for name, pat in FACTS:
    hits = sorted(p for p, b in pages.items() if re.search(pat, b, re.I))
    print(f"{name:<24}{len(hits):>3}  {' '.join(hits)}")
PY
```

### What each page owns

A fact lives on exactly one page in full. Other pages state it in one line and link. Where a
tool is named, the page's content is edited in that tool and regenerated, never by hand.

**7.35.3, the rule in force**, `docs/7.35.3/`:

| Page | Owns | Content tool |
|---|---|---|
| `index.html` | Where the Part stands: adopted, effective December 8, 2026, and the next fixed date; the portals; the page directory at `#directory` | status surfaces: `tools/sync-status.py` |
| `rule.html` | The rule in force, all twenty-eight sections verbatim | the whole page: `tools/build-rule-page.py` |
| `pathways.html` | The route to each permit by starting license, step by step, under the adopted rule | picker and panels: `tools/sync-pathways.py` |
| `eligibility.html` | Which licenses map to which permit under the adopted rule | status legend dates: `tools/sync-status.py` |
| `record.html` | The dated chain of events, the document register at `#documents`, and the gaps register at `#gaps` | `tools/sync-record.py` |

**7.35.3, How the rule was made**, `docs/7.35.3/history/`. Each page carries the history
banner written by `tools/sync-nav.py` (`HISTORY_BANNER`) and keeps the prose it was written
with:

| Page | Owns | Content tool |
|---|---|---|
| `changes.html` | Provision-level diffs, one layer per document transition, newest on top; the top layer is the August 25 text against the adopted rule | |
| `recommendation.html` | The committee's August 21 position, beside the August 25 text | |
| `comments.html` | What the written comments asked for, and what the November 9 response proposed | |
| `hours.html` | The working model of the deferred quantities during the rulemaking: the positions, program totals, cost | status kicker: `tools/sync-status.py` |
| `training-hours-record.html` | The dated record of the hours question, July 9 through August 25, and public comment given at meetings | status strip: `tools/sync-status.py` |
| `deferred.html` | Every provision a practicum change touched | |
| `cs-number.html` | The controlled-substance number at the certifying-clinician access point, which the adopted rule removed | |
| `specialization.html` | The July 16 specialized-domain proposal, which no text took up | |

**7.35.2**, `docs/7.35.2/`: `index.html` (where the Part stands, status), `rule.html` (the
June 23 rule as amended effective December 8, 2026, from `tools/build-rule-page.py`),
`producers.html` and `laboratories.html` (what the rule requires of each), and `record.html`
(`tools/sync-record.py`). Its nav's How the rule was made group links the record's events and
the 7.35.3 history, with which the amendment was heard.

**Site-wide**: `docs/about/` (method, verification tiers, the counter, corrections) and
`docs/statute/` (Article 2D section by section, with the state of the Part that carries each).

The redirect stubs at the root of `docs/`, one at every address the site used before it was
arranged by Part on September 7, 2026, are retired addresses. They own nothing, they redirect
into the pages above, and `check-site.py` verifies each stub's target holds the anchor it
promises.

Two ownership rules that have been decided and should not drift back:

- **Public comment.** The comment pages and their input form were withdrawn from the site on
  October 22, 2026 and are kept in `archive/comment-pages/`. Public comment given at a
  meeting stays where the meeting record lives (the hours comments are at
  `history/training-hours-record.html#community`); written comment on 7.35.3 and the November
  9 response are on `history/comments.html`.
- **Status is dated on history pages.** `history/training-hours-record.html` carries a status
  strip "as of" a date, written by `tools/sync-status.py`; the live state of a Part lives on
  its `index.html` only.

---

## Part 3: What is generated, and what is not

The blocks below are generated. **Never hand-edit them**; `tools/check-site.py` or the
tool's own `--check` fails when a page drifts from its tool. Edit the tool, run it. Every
generated region in a page is fenced by a marker comment naming its tool.

| Block | Tool | Covers |
|---|---|---|
| Shared menu and its script, including the Documents dropdown and every page name | `tools/sync-nav.py` (`NAMES`, `TITLE_SUFFIX`, `GROUPS`, `MENU_DOCUMENTS`, `DOCUMENTS_CONTRACT`); `GROUPS` has two groups, The rule in force and How the rule was made | every content page of the Part, history included, with `../` on a history page's relative links |
| The history banner | `tools/sync-nav.py` (`HISTORY_BANNER`) | every page in `docs/<part>/history/` |
| The chain of events, the document register, the gaps register | `tools/sync-record.py` (`EVENTS`, `DOCUMENTS`, `GAPS`) | `record.html` |
| The four status surfaces: Where things stand and the Scheduled dates, the hours kicker, the eligibility legend dates, the training-hours-record strip | `tools/sync-status.py` (`STATUS`, `DATES`, `STAGES`, `SCHEDULED`, `BLOCKS`) | `index.html`, `history/hours.html`, `eligibility.html`, `history/training-hours-record.html` |
| The starting-license picker and every route panel | `tools/sync-pathways.py` (`STARTS`) | `pathways.html` |
| The provenance block: chain narrative and the per-page revision log | `tools/sync-provenance.py` (`CHANGED`, `REVISIONS`; the chain data is read from `tools/sync-record.py`) | every content page of the Part, history included |
| The whole rule page | `tools/build-rule-page.py` (`ANNOTATIONS`; runs the stylesheet, counter, and provenance tools itself after writing) | `rule.html` |
| Visit-counter beacon | `tools/sync-count.py` | every page: the parts index, the stubs, and each Part |
| The versioned stylesheet link, `style.css?v=<hash>` | `tools/sync-css-version.py` | every page that links `style.css` |

A new page needs nothing special from the counter tool: run it and the beacon appears. The
counter's endpoint is the `ENDPOINT` constant in `tools/sync-count.py` and lives nowhere
else, so moving the counter is `python3 tools/sync-count.py --endpoint https://NEW-HOST`.
What the counter records is stated on `about.html`; the Worker behind it is in `analytics/`,
which has its own README.

**Never let a second Cloudflare Worker config into this repository.** `analytics/wrangler.toml`
is the only one. The Cloudflare GitHub integration will offer to add a `wrangler.jsonc` at the
root that claims the same Worker name and serves `docs/` as a static site; accepting it
silently replaces the counter with a copy of the website. Keep the build connection
disconnected. This has happened twice.

**Everything else is hand-maintained in every page that states it.** That is why the fact
index above exists.

### The checks

One entry point runs everything:

```bash
python3 tools/check-site.py
```

It covers, on every page, stubs included: HTML parses, no nested anchors, no em dashes, the
counter and the versioned stylesheet link are present; and on every content page, history
included: the shared menu is byte-identical, apart from the `../` a history page adds, and
complete, every history page carries the history banner and no other page does, titles, headings, and menu labels agree with `sync-nav.NAMES`,
every document in the dropdown has a register row, every internal link and cited anchor
resolves (including `#start=` state links into `pathways.html`, checked against the routes
data), every page is reachable, no live-blog tense, and the record, pathways, and status
regions match their tools. A link with a fragment to a redirect stub is checked against the
stub's target, because a stub into `history/` carries the fragment forward; every such stub
must, and no stub may point at another stub.

Each sync tool also takes `--check` and exits 1 when a page is stale against it:

```bash
for t in nav record status pathways provenance count css-version; do
  python3 tools/sync-$t.py --check
done
```

Two failure classes are still checked by hand, and both have shipped broken before:

| Check | What it catches |
|---|---|
| Cited section appears on cited PDF page | `#page=N` and section numbers that disagree with the PDF itself |
| Quoted fragments appear verbatim in the source | paraphrase inside quotation marks |

---

## Part 4: Extracting and diffing a new draft

`pypdf` needs the `cryptography` import blocked in some environments.

```bash
python3 - <<'PY'
import sys
class B:
    def find_module(s, f, p=None):
        if f == "cryptography" or f.startswith("cryptography."): return s
    def load_module(s, f): raise ImportError()
sys.meta_path.insert(0, B())
from pypdf import PdfReader
r = PdfReader('docs/documents/NEW.pdf')
open('/tmp/new.txt','w').write("".join(
    f"\n===== PAGE {i} =====\n" + (p.extract_text() or "") for i, p in enumerate(r.pages, 1)))
PY
```

Then build the section-to-page map, because every citation on the site depends on it:

```bash
python3 - <<'PY'
import re
raw = open('/tmp/new.txt').read()
pages, cur = {}, None
for line in raw.split('\n'):
    m = re.match(r'===== PAGE (\d+) =====', line)
    if m: cur = int(m.group(1)); pages[cur] = []; continue
    if cur: pages[cur].append(line)
for p in sorted(pages):
    for m in re.finditer(r'7\.3[45]\.3\.(\d+)', '\n'.join(pages[p])):
        print(f"7.35.3.{m.group(1)}\tp.{p}")
PY
```

Diff section by section against the previous extraction, aligning on headings rather than
order. Write the result to `analysis/DATE-delta.md` **before** touching a page.

PDF extraction inserts spaces inside words. `certification` extracts as `certif ication`.
Normalise in the comparison; never reproduce it on the page.

---

## Part 5: Non-negotiables

- **Verbatim means verbatim.** Never paraphrase inside quotation marks. Mark elisions with an
  ellipsis and verify each side of it separately against the source.
- **Cite to the subsection and the page.** "7.35.3.19 (A), p. 13", not "the practicum section".
- **Unlabelled transcripts stay unlabelled.** Both July 17 transcripts carry no speaker
  labels. Name a speaker only where the surrounding text fixes it, and state the basis.
- **A meeting is the source for what it decided. The published draft is the source for what
  the rule says.** Where they differ, state both.
- **No em dashes.** Commas, colons, or a full stop.
- **Never nest an `<a>` inside another `<a>`.**
- **Links to documents open in a new tab.**
- **The repository is public.** Everything committed is published, including commit messages
  and everything in `analysis/`. There is no internal directory.

---

## Part 6: Known gaps

Things the site asserts that have no source document **in this repository**. Not errors;
missing paperwork. The reader-facing list is the gaps register at `record.html#gaps`, whose
data is `GAPS` in `tools/sync-record.py`; keep this table, that data, and the upstream
pointers in step. Landing any of these closes a gap.

Meeting recordings and transcripts are obtained from the public record and copied here. Where
a working record was written from an unofficial transcript, the Upstream column names it.

| Missing here (gap id) | What rests on it | Upstream |
|---|---|---|
| Official minutes, any meeting (`gap-minutes`) | the June 26 motion's mover is attributed from a meeting-note summary | the department's recording of June 26 is in the register; its captions carry no speaker labels, so the attribution still rests on the meeting-note summary |
| May 22 committee meeting, the full record (`gap-may22`) | nothing; the meeting is recorded as held | the department published a 13 minute recording under the title May 26, 2026; it is in the register, its captions are `source-text/recordings/2026-05-22-tae-gZJS4sPuacg.txt`, and `INDEX.csv` there states the basis for the date. No record of the rest of the meeting is held |
| The notice setting aside the July 23 publication (`gap-aug14`) | the set-aside of the July 23 publication | sourced to how it was spoken of at the August 14 board meeting, whose recording is in the register; the working record is `analysis/8-14-board-extraction.md` |

The gaps for the June 12, June 25, July 16, and August 21 recordings closed on October 1,
2026, when the department's recordings were registered. What rests on those meetings was
written from meeting notes or a live transcript before the recordings were published. The
August 21 hour figures were checked against the captions that day. The quotations and
attributions for those meetings, and everything on `specialization.html`, have not been
reconciled with the captions; the working records are `analysis/6-25-hearing-extraction.md`,
`analysis/6-26-board-extraction.md`, `analysis/eol-july16-committee-source.md`,
`analysis/8-14-board-extraction.md`, and `analysis/8-21-committee-extraction.md`.

**Copying one in is Event C** (Part 1). Put the PDF in `docs/documents/`, the searchable
text in `source-text/`, add the register row and remove the gap in `tools/sync-record.py`
in the same edit, and record on the register row whether the transcript carries speaker
labels.
