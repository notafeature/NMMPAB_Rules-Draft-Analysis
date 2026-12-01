"""Part 7.35.2 data for tools/sync-status.py. Executed into that tool's namespace by
tools/partlib.py; the tool holds the code, this file holds what is true of the Part."""

# The dated events of the rulemaking. Every date a status surface states is
# one of these, so a date that moves is corrected here and nowhere else.
DATES = {
    "notice":   "2026-03-24",   # notice of proposed rulemaking, New Mexico Register, Issue 6
    "hearing1": "2026-04-24",   # the rule hearing on the proposed 7.35.2 NMAC
    "adopted":  "2026-06-23",   # adopted, effective, published in the Register, Issue 12
    "amend":    "2026-08-25",   # proposed amendments to .7, .10, .24, and the hearing notice
    "hearing":  "2026-10-02",   # the rule hearing on the amendments, fixed by the notice
    "amend2":   "2026-10-20",   # a further proposed amendment to .7, with the proposed 7.35.4
    "hearing2": "2026-11-20",   # the rule hearing on it and on 7.35.4, fixed by the notice
    "report":   "2026-11-13",   # the hearing officer's report on the October 2 hearing
    "adopted2": "2026-11-19",   # the Statement of Reasons adopting the amendment to .7, .10, .24
    "effective2": "2026-12-08", # the adopted amendment takes effect
}

# The status items. Newest date first. state: open, defect, or settled.
STATUS = [
    {
        "id": "amendments",
        "state": "settled",
        "date": DATES["adopted2"],
        "summary": "The amendment to the definitions, the general producer requirements, and the "
                   "transportation of psilocybin was adopted November 19, 2026, effective December "
                   "8, 2026, without the certifying clinician",
        "stand": "The Secretary of Health adopted the amendment to 7.35.2.7, 7.35.2.10, and "
                 "7.35.2.24 \"as revised in response to public comments\", by a Statement of "
                 "Reasons dated November 19, 2026, effective December 8, 2026. The adopted text is "
                 "the August 25 proposal except that certifying clinician is not defined and is "
                 "struck from the definitions that named it, as the hearing officer recommended "
                 "on November 13; 7.35.2.10 and 7.35.2.24 are adopted as proposed. The department "
                 "posted the <a href=\"/documents/rules-7.35.2-amendments-adopted-2026-12-08-approved.pdf\" "
                 "target=\"_blank\" rel=\"noopener\">adopted amendment</a> on its rules page; as of "
                 "November 30, 2026 it does not appear in the New Mexico Register, through Volume "
                 "XXXVII, Issue 22, and Issue 23 is scheduled for December 8, 2026. "
                 "<a href=\"rule.html#s7\">The adopted rule</a> page typesets the rule as in "
                 "force from December 8, Sections 7, 10, and 24 from the amendment. The record is on <a href=\"record.html#e-2026-11-19\">Meetings and filings</a>.",
    },
    {
        "id": "amendment-fund",
        "state": "open",
        "date": DATES["amend2"],
        "summary": "A further amendment to the definitions, adding eleven terms for the treatment "
                   "equity fund, was proposed October 20 and went to the November 20 rule hearing; "
                   "it is not adopted",
        "stand": "On October 20, 2026 the department proposed a further amendment to 7.35.2.7, "
                 "carrying the terms of the August 25 amendment and adding eleven for the "
                 "proposed 7.35.4 NMAC, Treatment Equity Fund, which imports its definitions "
                 "from this section. The notice fixed the rule hearing on both for November 20, "
                 "2026. The department's exhibit binder for that hearing, with the written public "
                 "comments, is dated November 23, 2026 by its metadata. As of December 1, 2026 no "
                 "hearing officer's report on it and no adoption is posted on the department's "
                 "rules page. It was drawn on the August 25 text, which defined the certifying "
                 "clinician; the amendment adopted November 19 does not. The proposed fund rule and "
                 "the record are on <a href=\"/7.35.4/index.html\">its pages</a>.",
    },
    {
        "id": "text",
        "state": "settled",
        "date": DATES["adopted"],
        "summary": "7.35.2 NMAC, Producer and Laboratory Requirements, is in effect: adopted and "
                   "published June 23, 2026 in the New Mexico Register",
        "stand": "7.35.2 NMAC is the adopted rule for psilocybin producers and testing "
                 "laboratories, in effect since June 23, 2026, published that day in the New "
                 "Mexico Register, Volume XXXVII, Issue 12. Every section carries the history note "
                 "N, 6/23/2026; the amendment to three sections takes effect December 8, 2026. What it requires of a producer is on "
                 "<a href=\"producers.html\">For producers</a>, and of a laboratory on "
                 "<a href=\"laboratories.html\">For testing laboratories</a>; the text is on "
                 "<a href=\"rule.html\">The adopted rule</a>.",
    },
]

# The scheduled dates, oldest first, as the front page lists them.
SCHEDULED = [
    (DATES["effective2"], "The amendment to 7.35.2.7, .10, and .24 NMAC takes effect, as fixed by "
                          "its cover line, with 7.35.3 NMAC."),
]

ANTICIPATED = []

# The stages of this Part's rulemaking, drawn as the procession on the front page.
STAGES = [
    ("Proposed", "NOTICED MAR 24", ""),
    ("Rule hearing", "APR 24", ""),
    ("Adopted", "IN EFFECT JUN 23", ""),
    ("Amendments proposed", "PUBLISHED AUG 25", ""),
    ("Hearing on amendments", "OCT 2", ""),
    ("Amendments adopted", "NOV 19 · EFFECTIVE DEC 8", "here"),
]

# No eligibility legend on this Part.
LEGEND = []

BLOCKS = [
    ("index.html", "status stand", render_stand),
    ("index.html", "status scheduled", render_scheduled),
]
