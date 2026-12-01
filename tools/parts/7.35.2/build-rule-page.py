"""Part 7.35.2 data for tools/build-rule-page.py. Executed into that tool's namespace by
tools/partlib.py; the tool holds the code, this file holds what is true of the Part."""

SOURCE = os.path.join(ROOT, "source-text", "rules-7.35.2-adopted-2026-06-23-published.txt")
CITE = "7.35.2 NMAC as adopted"
HAS_DEFS = False
DOC = "/documents/rules-7.35.2-adopted-2026-06-23-published.pdf"
DOCDATE = "June 23, 2026"
NSECTIONS = 27

# The amendment adopted by the Statement of Reasons dated November 19, 2026, effective
# December 8, 2026. Sections 7, 10, and 24 are typeset from it, in its strike-and-add
# notation; every other section from the June 23 text.
AMENDED_SOURCE = os.path.join(ROOT, "source-text",
                              "rules-7.35.2-amendments-adopted-2026-12-08-approved.txt")
AMENDED_DOC = "/documents/rules-7.35.2-amendments-adopted-2026-12-08-approved.pdf"
AMENDED_CITE = "7.35.2 NMAC Approved Amendment, Sections 7, 10, and 24, effective December 8, 2026"
AMENDED_SECTIONS = [7, 10, 24]

KICKER = ('Adopted rule in effect &middot; <b>as amended effective December 8, 2026</b> '
          '&middot; sections 7, 10, and 24 amended')
LEDE = ("The full text of 7.35.2 NMAC, all twenty-seven sections, as in effect from December 8, "
        "2026: the rule published in the New Mexico Register on June 23, 2026, with the amendment "
        "to Sections 7, 10, and 24 adopted by the Secretary of Health and effective December 8, "
        "2026. Those three sections are typeset from the amendment as the department posted it, "
        "in its own notation: bracketed text, shown struck through, is removed, and the added "
        "text, underlined in the PDF, is not marked here. The New Mexico Register has not printed "
        "the amendment through Volume XXXVII, Issue 22, of November 17, 2026; Issue 23 is "
        "scheduled for December 8, 2026. Line breaks are collapsed for reading, and the four "
        "testing tables read as run-on text; where the extraction stumbles, the linked PDF governs.")
STAMP = ("Sections 7, 10, and 24 from the amendment effective December 8, 2026; every other section "
         "from the official PDF published June 23, 2026.")

# Notes placed under the section they describe. Every claim is sourced.
# type: open | settled | defect | blue
def _a(pages, label=None):
    first = pages.split(" ")[0]
    return (f"<a href='{AMENDED_DOC}#page={first}' target='_blank' rel='noopener' "
            f"data-cite='{AMENDED_CITE}, page {first}'>{label or 'amendment, pp. ' + pages}</a>")
def _j(page):
    return (f"<a href='{DOC}#page={page}' target='_blank' rel='noopener' "
            f"data-cite='{CITE}, {DOCDATE}, page {page}'>June 23 text, p. {page}</a>")
_SOR = ("<a href='/documents/rules-7.35.3-statement-of-reasons-2026-11-19.pdf#page=4' "
        "target='_blank' rel='noopener' data-cite='Statement of Reasons, November 19, 2026, "
        "finding 16, page 4'>Statement of Reasons, finding 16, p. 4</a>")
_HO = ("<a href='/documents/rules-7.35.3-hearing-officer-report-2026-11-13.pdf#page=66' "
       "target='_blank' rel='noopener' data-cite='Report of Hearing Officer, November 13, 2026, "
       "page 66'>hearing officer's report, p. 66</a>")
_HIST = ("History note: N, 6/23/2026; A, 12/8/2026. The Secretary of Health adopted the amendment "
         f"by the Statement of Reasons dated November 19, 2026 ({_SOR}). ")
ANNOTATIONS = {
    7: [("settled", "Amended effective December 8, 2026",
         _HIST + f"This section is the amended text ({_a('1 to 4')}); the text it replaces is the "
         f"{_j(1)}. The amendment adds, among other terms, administrative review committee, "
         "adverse health event, certificant, educational program, facilitator, healing center, "
         "integration session, New Mexico module, practicum, and preparation session; strikes the "
         "standalone Guide definition, so that guide survives as an alias inside the facilitator "
         "definition at (F)(1); rewrites Practitioner at (P)(8) as a clinician certified by the "
         "department to provide medical psilocybin integrative therapy and supervise facilitators; "
         "and corrects Satchet to Sachet at (S)(1). It defines no certifying clinician: the "
         "proposal published August 25, 2026 would have added that definition at (C)(5), and the "
         f"hearing officer recommended adopting the amendments without it ({_HO}). 7.35.3 NMAC "
         "takes its definitions from this section (7.35.3.7)."),
        ("blue", "Struck and added text",
         "Bracketed text, shown struck through, is removed by the amendment. A [RESERVED] that is "
         "the whole of its subsection is the rule's own text; at N and O the [RESERVED] is struck "
         "and a definition takes its place. The added text was underlined in the PDF, and the "
         "extraction does not carry the underline.")],
    10: [("settled", "Amended effective December 8, 2026",
          _HIST + f"This section is the amended text ({_a('4 to 5')}); the text it replaces is "
          f"the {_j(5)}. Subsection A sets out a producer's duties as eight numbered items. Item (7) "
          "permits sale “to other producers, healing centers, and [to] practitioners”, where the "
          "June 23 text permitted sale only to other producers and to practitioners (amendment, "
          "p. 5).")],
    24: [("settled", "Amended effective December 8, 2026",
          _HIST + f"This section is the amended text ({_a('5 to 6')}); the text it replaces is "
          f"the {_j(15)}. Paragraph (1) of Subsection A permits transport by “persons holding a "
          "permit or designated employees, or contractors of a permittee [or], certified "
          "practitioner, or certified healing center” (amendment, p. 5). Under Subsection C, "
          "“The [permittee] person receiving the psilocybin shipment [will] shall verify the "
          "psilocybin is accurately reflected in the chain of custody”, and under Subsection D "
          "the rejection rule binds “[Permittees] Persons” (amendment, p. 5).")],
    19: [("blue", "Start dates are the department's to set",
          "Subsection A lets the department delay or suspend the sample collection, testing, and "
          "labeling requirements in whole or in part, considering whether a laboratory has "
          "validated a method for each test and the laboratories' capacity to collect and "
          "transport samples. No start date is stated in the rule.")],
}
