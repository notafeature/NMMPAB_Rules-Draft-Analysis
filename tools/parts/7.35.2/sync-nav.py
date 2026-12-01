"""Part 7.35.2 data for tools/sync-nav.py. Executed into that tool's namespace by
tools/partlib.py; the tool holds the code, this file holds what is true of the Part."""

# The canonical name of each page. One name per page, used as the nav label, as
# the <title> before the suffix, and as the H1.
NAMES = {
    "index": "Where things stand",
    "rule": "The adopted rule",
    "producers": "For producers",
    "laboratories": "For testing laboratories",
    "record": "Meetings and filings",
}

# The dropdown's members, in the order they appear: the register, the operative
# text, then the documents of the most recent filing.
MENU_DOCUMENTS = [
    {
        "href": "record.html#documents",
        "label": "All documents",
        "sub": "The register: what each one is and whether it is current",
    },
    {
        "href": "/documents/rules-7.35.2-adopted-2026-06-23-published.pdf",
        "label": "The adopted rule &middot; June 23",
        "sub": "7.35.2 NMAC as published in the New Mexico Register, in effect",
    },
    {
        "href": "/documents/rules-7.35.2-amendments-adopted-2026-12-08-approved.pdf",
        "label": "Adopted amendment &middot; effective December 8",
        "sub": "Sections 7, 10, and 24, as adopted November 19",
    },
    {
        "href": "/documents/rules-7.35.3-statement-of-reasons-2026-11-19.pdf",
        "label": "Statement of Reasons &middot; November 19",
        "sub": "The Secretary's findings adopting the amendment",
    },
    {
        "href": "/documents/rules-7.35.2-amendments-2026-10-20-published.pdf",
        "label": "Proposed definitions &middot; October 20",
        "sub": "Eleven terms for the treatment equity fund; heard November 20",
    },
]

# The nav groups. Each entry is (href, data-nav slug or None, sub-line[, label]).
GROUPS = [
    ("rule", "The rule in force", [
        ("/", None, "Every Part of Chapter 35, and where each stands", "All parts of 7.35 NMAC"),
        ("index.html", "index", "In effect since June 23; amendment adopted, effective December 8"),
        ("rule.html", "rule", "All twenty-seven sections, verbatim"),
        ("producers.html", "producers", "The permit, the premises, testing, labeling, transport"),
        ("laboratories.html", "laboratories", "Accreditation, sampling, the required tests, reporting"),
        ("record.html", "record", "The dated chain, newest first"),
        ("record.html#documents", None, "The register: every document and its status", "All documents"),
        ("/about/", None, "Sources, method, and corrections", "How this site is built"),
    ]),
    ("history", "How the rule was made", [
        ("record.html#e-2026-03-24", None, "The March 24 notice through adoption on June 23",
         "The rule of June 23, 2026"),
        ("record.html#e-2026-08-25", None, "The August 25 proposal through adoption on November 19",
         "The amendment effective December 8"),
        ("/7.35.3/history/changes.html", None, "Heard with this amendment on October 2, 2026",
         "How 7.35.3 NMAC was made"),
    ]),
]

# The call to action between the groups and the Documents dropdown.
CTA = None
