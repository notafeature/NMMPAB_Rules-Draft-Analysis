"""Part 7.35.3 data for tools/sync-status.py. Executed into that tool's namespace by
tools/partlib.py; the tool holds the code, this file holds what is true of the Part."""

# # The dated events of the rulemaking. Every date a status surface states is
# one of these, so a date that moves is corrected here and nowhere else.
# ---------------------------------------------------------------------------

DATES = {
    "deferred":  "2026-07-17",   # the 7-0 vote sending the hours to committee
    "published": "2026-07-23",   # the proposed rule published, hearing set for August 28
    "submitted": "2026-07-27",   # the committee recommendation reached the department
    "board":     "2026-08-14",   # Advisory Board meeting
    "committee": "2026-08-21",   # Training and Education Committee meeting: both proposals
                                 # side by side, no vote, the schedule restated
    "republish": "2026-08-25",   # the revised proposed rule, the 7.35.2 amendments, and
                                 # the hearing notice published
    "committee2": "2026-09-04",  # next Training and Education Committee meeting
    "board2":    "2026-09-11",   # full Advisory Board, afternoon, on the committee's work
    "hearing":   "2026-10-02",   # the rule hearing, fixed by the notice published
                                 # August 25. First set for August 28 with the July 23
                                 # publication, which was set aside
    "binder":    "2026-10-01",   # the department's exhibit binder for the hearing
    "hearing4":  "2026-11-20",   # the rule hearing on 7.35.4 and a further 7.35.2.7 amendment
    "response":  "2026-11-09",   # the department's written response to the comments on 7.35.3
    "report":    "2026-11-13",   # the hearing officer's report to the Secretary
    "adopted":   "2026-11-19",   # the Statement of Reasons adopting 7.35.3 and the 7.35.2
                                 # amendment, by its handwritten date
    "effective": "2026-12-08",   # both adopted texts take effect, 7.35.3.5 and the 7.35.2
                                 # amendment's cover line
}


# ---------------------------------------------------------------------------
# The status items. Newest date first. Each item:
#
#   state     open, defect, or settled, which sets the label on the front page
#   date      the item's most recent state change, one of the DATES above
#   summary   the item in one line
#   stand     the full statement the front page carries, an HTML fragment
# ---------------------------------------------------------------------------

STATUS = [
    {
        "id": "text",
        "state": "settled",
        "date": DATES["adopted"],
        "summary": "7.35.3 NMAC and the amendment to 7.35.2.7, .10, and .24 were adopted on "
                   "November 19, 2026, effective December 8, 2026; the pages of this site still "
                   "state the August 25 text",
        "stand": "The Secretary of Health adopted 7.35.3 NMAC and the amendment to 7.35.2.7, "
                 ".10, and .24 NMAC \"as revised in response to public comments\", by a Statement "
                 "of Reasons dated November 19, 2026, adopting the hearing officer's November 13 "
                 "recommendation and the reasoning of the department's November 9 response. Both "
                 "texts are effective December 8, 2026, 7.35.3.5, p. 1. The department posted the "
                 "<a href=\"/documents/rules-7.35.3-adopted-2026-12-08-approved.pdf\" "
                 "target=\"_blank\" rel=\"noopener\">adopted rule</a> and the adopted amendment on "
                 "its rules page; as of November 30, 2026 neither appears in the New Mexico "
                 "Register, through Volume XXXVII, Issue 22. The adopted rule removes the "
                 "certifying clinician and the in-person examination in favor of practitioner "
                 "screening and referral, replaces the landlord statement with an attestation, "
                 "and revises the staffing ratios; in places it departs from the November 9 "
                 "response. <a href=\"rule.html\">The published rule</a> and the other pages of "
                 "this site still state the August 25 text and have not been revised to the "
                 "adopted rule. The record is on "
                 "<a href=\"record.html#e-2026-11-19\">Meetings and filings</a>.",
    },
    {
        "id": "cs-number",
        "state": "settled",
        "date": DATES["adopted"],
        "summary": "The adopted rule removes the certifying clinician and its controlled-substance "
                   "number, and the adopted 7.35.2.7 does not define the role",
        "stand": "The adopted rule removes the certifying clinician, its controlled-substance "
                 "number, and its application requirements; the practitioner submits a patient's "
                 "enrollment with \"professional licensure of the practitioner\", 7.35.3.8 (B)(3), "
                 "p. 2. The adopted amendment to 7.35.2.7 does not define certifying clinician. "
                 "The reciprocity deadlines, set to December 31, 2027 on July 9, stand unchanged in "
                 "the adopted rule, 7.35.3.10 (D)(1), p. 5. The pages of this site that state the "
                 "number as a requirement have not been revised.",
    },
    {
        "id": "hours",
        "state": "settled",
        "date": DATES["adopted"],
        "summary": "The adopted rule keeps the 65 didactic hours, the 10 simulated patient "
                   "hours, and the 100 and 120 practicum hours of the August 25 text",
        "stand": "The revised text answers the hours question the board sent to committee: "
                 "the therapy module doubles to 65 didactic hours, at least one third in "
                 "person, with 10 simulated patient hours, an 80-hour module total matching "
                 "the recommendation's, without the recommendation's minimums in nine "
                 "content areas; the practicum keeps 100 hours for facilitators and 120 for "
                 "practitioners, adding a case-presentation evaluation inside them. The "
                 "committee's recommendation stands at its "
                 "<a href=\"recommendation.html\">August 21 position</a>, and the two "
                 "positions can be compared on the <a href=\"hours.html\">working model of "
                 "the hours</a>. The rule adopted November 19, effective December 8, keeps these "
                 "hours, 7.35.3.18 (B), p. 12, and 7.35.3.19, pp. 13 to 14, and adds "
                 "\"suicidality response\" to the didactic topics.",
    },
    {
        "id": "defects",
        "state": "defect",
        "date": DATES["republish"],
        "summary": "Five defect notes across four sections, verified against the August 25 "
                   "text and not yet against the adopted rule",
        "stand": "The published text carries five defect notes across four sections, each "
                 "<a href=\"rule.html#s14\">at the provision it sits in</a>, re-verified "
                 "against the August 25 text. Three provisions a "
                 "practicum change reaches are flagged as not working as written on "
                 "<a href=\"deferred.html\">What a practicum change touches</a>. Two of those "
                 "three are among the five; the third, a conflict between the two waivers that "
                 "set 40 contact hours, is analyzed there and carries no note in the rule. The "
                 "adopted rule makes both waivers read one group session, 7.35.3.10 (D)(1), p. 5, "
                 "and 7.35.3.19 (H)(4)(b), p. 14; the notes have not been checked against the "
                 "rest of the adopted text.",
    },
]


# The scheduled dates, oldest first, as the front page lists them under
# "Scheduled". Each date is one of the DATES above. Only a meeting a public
# body scheduled on its own record belongs here; a date the department has
# stated but no notice fixes belongs in ANTICIPATED, under its own label.

SCHEDULED = [
    (DATES["effective"], "7.35.3 NMAC and the amendment to 7.35.2.7, .10, and .24 NMAC take "
                         "effect, as fixed by the adopted texts, 7.35.3.5, p. 1."),
]

ANTICIPATED = []


# The five stages of the rulemaking, drawn as the procession on the front
# page. `flag` is empty, "here" for the current stage, or "todo".

STAGES = [
    ("Committee recommendation", "JAN – AUG 21", ""),
    ("First published text", "JUL 23 · SET ASIDE", ""),
    ("Revised rules", "PUBLISHED AUG 25", ""),
    ("Rule hearing", "OCT 2", ""),
    ("Adopted rule", "NOV 19 · EFFECTIVE DEC 8", "here"),
]


# The two dated status definitions in the eligibility legend: the class on the
# swatch, the word, and the definition. The rest of that legend defines the
# verdict vocabulary of the tables and stays with the page.

LEGEND = [
    ("set", "Settled", "The published text of August 25 states it, and it was not changed "
                       "on the record before adoption. These tables have not yet been checked "
                       "against the rule adopted November 19, effective December 8."),
    ("open", "Open", "The published text of August 25 states it, and it was still moving "
                     "before adoption: the didactic, practicum, mentoring, and supervisory hours "
                     "carried the committee's August 21 recommendation beside the revised text. "
                     "The adopted rule keeps the August 25 hours."),
]


# ---------------------------------------------------------------------------


def render_kicker():
    """The kicker line on the training-hours page."""
    return ('    <p class="kicker">7.35.3.17, .18, and .19 · '
            f'<b>revised text published {abbr_date(DATES["republish"])}</b> · '
            f'rule hearing held {abbr_date(DATES["hearing"])} · '
            f'<b>adopted {abbr_date(DATES["adopted"])}, effective {abbr_date(DATES["effective"])}</b></p>')


def render_strip():
    """The status strip on the training-hours record: a dated record, not a
    live status block. The label carries the date of the newest status change
    the strip states, and the strip closes by naming the front page as where
    the current state of the rulemaking lives. A record page carrying a live
    status block is how this page came to misstate the recommendation for a
    day, and this frame is what ends that failure mode."""
    asof = max(i["date"] for i in STATUS)
    return (
        '      <div class="statusline">\n'
        f'        <span class="lab">Status as of {long_date(asof)}</span>\n'
        f'        <p>On <b>{short_date(DATES["deferred"])}</b> the Advisory Board voted '
        "<b>7-0</b> to defer the didactic and practicum hours to the Training and Education "
        f'Committee. On <b>{short_date(DATES["published"])}</b> the department published its '
        "proposed rule with the practicum hours unchanged; that publication and its August "
        "28 hearing were later set aside. The committee's recommendation was submitted on "
        f'<b>{short_date(DATES["submitted"])}</b> and refined at the '
        f'<b>{short_date(DATES["committee"])}</b> committee meeting to 80 didactic hours and '
        "a staged practicum of <b>114 or 102 hours</b> by role; the "
        '<a href="recommendation.html">recommendation page</a> holds it in full. On '
        f'<b>{short_date(DATES["republish"])}</b> the department published the revised '
        "proposed rule: the therapy module <b>doubled to 65 didactic hours</b> with 10 "
        "simulated patient hours, the practicum <b>unchanged at 100 and 120 hours</b> with "
        "a case-presentation evaluation added inside them. The rule hearing was "
        f'<b>{short_date(DATES["hearing"])}</b>, fixed by notice. The rule was adopted on '
        f'<b>{short_date(DATES["adopted"])}</b>, effective <b>{long_date(DATES["effective"])}</b>, '
        "with the didactic and practicum hours <b>unchanged</b>. The figures below are "
        "from the August 25 published text. The current state of the rulemaking is on "
        '<a href="index.html">Where things stand</a>.</p>\n'
        "      </div>"
    )


BLOCKS = [
    ("index.html", "status stand", render_stand),
    ("index.html", "status scheduled", render_scheduled),
    ("history/hours.html", "status kicker", render_kicker),
    ("eligibility.html", "status legend", render_legend),
    ("history/training-hours-record.html", "status strip", render_strip),
]
