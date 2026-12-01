# NMMPAB Rules Draft Analysis: Training and Education

A neutral, plain-language community reference for the New Mexico medical psilocybin rules, 7.35 NMAC.

Goal: let anyone, including people who do not follow the rulemaking, read each rule in force, see what it requires of them, and see how it was made. No advocacy. Verbatim rule text and attributed input only.

**Live site:** https://rules.medical-psilocybin.org (GitHub Pages serves the `docs/` folder from `main`; the address is set by `docs/CNAME`). The visit counter answers separately on `count.medical-psilocybin.org` and is described in `analytics/README.md`.

## Read these first

- **[CLAUDE.md](CLAUDE.md)** holds the standing facts: the timeline and the reasoning behind each date, the two workstreams, the corrected transcript spellings, and the constraints.
- **[WRITING-STANDARD.md](WRITING-STANDARD.md)** sets the register for everything written here, including commit messages and pull request bodies.
- **[UPDATING.md](UPDATING.md)** is the propagation map: something happens to a rule, and it says where that lands on the site. Part 2 is the fact index, which is the blast radius of any change.
- **[ARCHITECTURE.md](ARCHITECTURE.md)** holds the hosts, the projects, the parts and their paths, and the decisions of September 7, 2026 with their state: built, decided, or open.
- **[OPERATIONS.md](OPERATIONS.md)** holds the infrastructure as it stands and the runbooks: DNS, hosting, the counter, credentials, and what must never be done.

## The two workstreams

They are separate and they have different clocks.

1. **The draft recommendation.** Drafting work for the Training and Education Committee, built against the proposed rule. Lives in `amendments/` and `amendments-remainder/`, each with its own audit harness. The rule was adopted on November 19, 2026; the folders are kept as the record of that drafting.
2. **The site.** `docs/`, served from `main`. The rules in force for each adopted Part, How the rule was made for each Part's rulemaking, and redirect stubs at retired and moved addresses. No external deadline.

## Where things stand

**7.35.3 NMAC**, Patients, Practitioners, Facilitators, Healing Centers, Other Approved Locations, and Educational Programs, was adopted by the Secretary of Health on November 19, 2026 and is effective **December 8, 2026**: `docs/documents/rules-7.35.3-adopted-2026-12-08-approved.pdf`. The **amendment to 7.35.2.7, .10, and .24 NMAC**, adopted the same day, is effective December 8, 2026; 7.35.2 NMAC, Producer and Laboratory Requirements, has been in effect since June 23, 2026. **7.35.4 NMAC**, Treatment Equity Fund, is proposed. The full statement of the current state is in [CLAUDE.md](CLAUDE.md).

The proposed texts, the committee recommendation, the comments, and the comparisons made during the rulemaking are history, kept unedited in `docs/7.35.3/history/` (How the rule was made) and cited only there, in the record, or where a page says what the adopted rule changed.

For what happened and when, see `docs/7.35.3/record.html`; for what each publication changed, through the adopted rule, `docs/7.35.3/history/changes.html`.

## What's here

```
NMMPAB_Rules-Draft-Analysis/
├── docs/                     <- the site, published by GitHub Pages from main
│   ├── index.html            <- the parts index: every Part of 7.35 NMAC and where it stands
│   ├── about/                <- how the site is built, site-wide: method, verification tiers, the counter, corrections
│   ├── statute/              <- the Medical Psilocybin Act, Article 2D, section by section, with the Part that carries each
│   ├── 7.35.2/               <- the producer and laboratory rule in force: index, rule, producers, laboratories, record
│   ├── 7.35.3/               <- the Part 3 rule in force: index, rule, pathways, eligibility, record
│   │   └── history/          <- How the rule was made: changes, recommendation, comments, hours, training-hours-record, deferred, cs-number, specialization
│   ├── 7.35.4/               <- the proposed treatment equity fund rule: index, rule, fund, recommendation, record
│   ├── *.html                <- a redirect stub at every retired root address
│   └── documents/            <- source PDFs, linked from the site
├── archive/                  <- pages withdrawn from the site and kept, not served: the comment pages
├── amendments/               <- drafting for the practicum sections, with its own audit harness
├── amendments-remainder/     <- drafting for the sections outside the practicum, with its own audit harness
├── analytics/                <- the visit-counter Worker. The only wrangler config in the repo
├── Document Register/        <- original source PDFs and the Medical Psilocybin Act
├── source-text/              <- plain-text extractions, searchable
├── analysis/                 <- extractions, deltas, research. Public
├── tools/                    <- the site tools; partlib.py says which Part a tool works on (--part)
├── CLAUDE.md                 <- standing rules and facts (read first)
├── WRITING-STANDARD.md       <- how everything here is written
├── UPDATING.md               <- what to change when the rulemaking moves
├── ARCHITECTURE.md           <- hosts, parts, paths, and the state of each decision
├── OPERATIONS.md             <- infrastructure inventory and runbooks
└── README.md
```

The site's layout is set out in `ARCHITECTURE.md`, Part 2; the repository folder move that is still open is in Part 4.

## Sources

- **The rules and the drafts:** `docs/documents/`. The adopted 7.35.3 NMAC and the adopted amendment to 7.35.2 NMAC, effective December 8, 2026, are current. The August 25 revised proposed rule, the June 12 recommendation, the June 25 draft, the July 9 draft, and the set-aside July 23 publication are superseded.
- **Transcripts:** `docs/documents/` as PDFs and `source-text/` as searchable text. The July 9 transcript carries speaker labels. **Both July 17 transcripts do not.** A speaker is named from an unlabelled transcript only where the surrounding text fixes it, and the basis is stated.
- **Upstream:** meeting recordings and transcripts are obtained from the public record and copied into this repository. `docs/7.35.3/record.html` lists the documents the repository holds, and `UPDATING.md` Part 6 tracks the gaps for editors. Private working notes are never cited.
- **Names corrected from garbled auto-transcripts:** Zurlo, Leeman, Peskuski, Dezbaá, Fatemi, Wilson, Caldwell, Burgard, Dunn, Ryan, Truckner.

This site is built from public meeting records with AI assistance; the transcripts it relies on are unofficial and may contain errors. See `docs/about/` for the method and the corrections path.

**Everything committed here is treated as published,** including commit messages and everything in `analysis/`, whether the repository is public or private.

Nothing in this repository is final, promulgated rule text.
