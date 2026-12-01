"""Part 7.35.2 data for tools/sync-provenance.py. Executed into that tool's namespace by
tools/partlib.py; the tool holds the code, this file holds what is true of the Part."""

CHANGED = {
    "rules-7.35.2-amendments-adopted-2026-12-08-approved":
        "The amendment to 7.35.2.7, .10, and .24 adopted by the Secretary of Health on November "
        "19, 2026, effective December 8, 2026. It amends the rule adopted June 23, 2026, which "
        "stands in its other twenty-four sections. It adopts the August 25 proposal except that "
        "the certifying clinician is not defined and is struck from the definitions that named "
        "it, as the hearing officer recommended on November 13. Not yet in the New Mexico "
        "Register through Volume XXXVII, Issue 22, as of November 30, 2026; Issue 23 is scheduled "
        "for December 8, 2026. The rule page of this site typesets Sections 7, 10, and 24 from "
        "it.",
    "rules-7.35.2-adopted-2026-06-23-published":
        "The adopted rule, published in the New Mexico Register on June 23, 2026 and in effect "
        "from that day: twenty-seven sections governing producer and laboratory permits, "
        "premises, allowed products, traceability, the five required tests and their action "
        "levels, packaging and the product information document, wastage, transportation with a "
        "chain of custody, monitoring, and discipline. It supersedes the text proposed on March 24 "
        "and heard on April 24, 2026. Three of its sections, 7, 10, and 24, are amended "
        "effective December 8, 2026; the other twenty-four stand as published.",
}

# Per-page revision entries, newest first.
REVISIONS = {
    "index": [
        ("December 1, 2026", "The plaque, the portals, the list of changes, and the page directory state the amendment to Sections 7, 10, and 24 as adopted and in effect from December 8, 2026, not yet printed in the New Mexico Register; the status item on the further 7.35.2.7 amendment states the November 20 hearing as past."),
        ("November 30, 2026", "The status surfaces state that the amendment to 7.35.2.7, .10, and .24 was adopted November 19, 2026, effective December 8, 2026, without the certifying clinician; the Scheduled column carries the effective date."),
        ("November 15, 2026", "The status surface states that the department's recording of the October 2 hearing is posted on the Sunshine Portal; no transcript or hearing officer's report is posted."),
        ("October 22, 2026", "The portal to comment states the October 2 hearing as past and the amendments as not adopted, and names the November 20 hearing on the further 7.35.2.7 amendment."),
        ("October 22, 2026", "The status surfaces carry the further amendment to 7.35.2.7 proposed October 20 with 7.35.4 NMAC, and the November 20 hearing on it."),
        ("September 7, 2026", "Created as the front page of the Part: the plaque, the portals by role, the status surfaces written by tools/sync-status.py, what the August 25 amendments would change, and the page directory."),
    ],
    "rule": [
        ("December 1, 2026", "The rule as in force from December 8, 2026: Sections 7, 10, and 24 typeset verbatim from the adopted amendment, in its strike-and-add notation, each with its history note and links to the amendment and to the June 23 text; the other twenty-four sections from the June 23 text. The notes on the August 25 proposals are replaced by notes on the adopted amendment."),
        ("October 22, 2026", "The kicker, the lede, and three notes state the October 2 hearing in the past tense; the amendments are not adopted."),
        ("September 7, 2026", "Created, generated from the Register extraction by tools/build-rule-page.py: all twenty-seven sections verbatim, cited to the PDF page, with the three sections the August 25 amendments would change annotated at the section."),
    ],
    "producers": [
        ("December 1, 2026", "Sale to healing centers, transport by employees or contractors of certified healing centers, and verification by the person receiving a shipment are stated as requirements in force from December 8, 2026, cited to the adopted amendment; the closing section states what the amendment changed."),
        ("September 7, 2026", "A section at the top, Before you apply: what the rule says an applicant has in hand, cited item by item, with what the rule does not state about the application itself."),
        ("September 7, 2026", "Created: what the adopted rule requires of a producer, in the order a producer meets it, from the permit application through discipline, each requirement cited to its subsection and page, and what the August 25 amendments would change."),
    ],
    "laboratories": [
        ("December 1, 2026", "The transport section and the closing section state 7.35.2.24 as amended effective December 8, 2026, cited to the adopted amendment."),
        ("October 22, 2026", "The note on the transport amendment states the hearing as past."),
        ("September 7, 2026", "A section at the top, Before you apply: the records and the credential a laboratory applicant has in hand, cited item by item, with what the rule does not state about the application itself."),
        ("September 7, 2026", "Created: what the adopted rule requires of a psilocybin testing laboratory, from the accreditation the permit rests on through the five required tests, the additional services the rule allows, reporting, and discipline, each cited to its subsection and page."),
    ],
    "record": [
        ("November 30, 2026", "The hearing officer's report of November 13, his transmittal letter, the Statement of Reasons of November 19, and the adopted amendment are registered with two events; the August 25 proposed amendments are restated as superseded, and the hearing gap is closed."),
        ("November 15, 2026", "The department's recording of the October 2 hearing, found posted on the Sunshine Portal, is registered and attached to the hearing; the hearing gap counts the missing transcript, hearing officer's report, and response on the 7.35.2 amendments."),
        ("October 22, 2026", "The October 1 exhibit binder is registered with its own event; the October 2 hearing is restated as past and named in the gaps register."),
        ("October 22, 2026", "The October 20 proposed amendment to 7.35.2.7 is registered, with its event."),
        ("September 7, 2026", "Created: the dated chain from the March 24 notice through the October 2 hearing, the register, and the gaps, generated by tools/sync-record.py. Records of the Propagation Committee's meetings are not held and are registered as absent."),
    ],
}
