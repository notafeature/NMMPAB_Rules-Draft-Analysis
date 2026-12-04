"""Part 7.35.3 data for tools/sync-record.py. Executed into that tool's namespace by
tools/partlib.py; the tool holds the code, this file holds what is true of the Part."""



# ---------------------------------------------------------------------------
# The register. Newest first. `file` is None where the site cites a document it
# does not publish. `status` is one of current, superseded, record; a superseded
# document always names the document that superseded it. `chain` marks the four
# documents of the drafting line, each superseding the one before it;
# tools/sync-provenance.py reads them from here rather than keeping its own copy.
# ---------------------------------------------------------------------------

DOCUMENTS = [
    {
        "slug": "rules-7.35.3-adopted-2026-12-08-approved",
        "name": "The adopted rule, 7.35.3 NMAC",
        "file": "documents/rules-7.35.3-adopted-2026-12-08-approved.pdf",
        "cite": "7.35.3 NMAC Approved Rule, effective December 8, 2026, 20 pages",
        "date": "2026-12-08",
        "event": "e-2026-11-19",
        "what": "Patients, Practitioners, Facilitators, Healing Centers, Other Approved Locations, "
                "and Educational Programs, as adopted by the Secretary of Health on the revisions "
                "of the November 9 response, effective December 8, 2026; the adopted text",
        "status": "current",
        "chain": True,
        "notes": "20 pages. Sections 7.35.3.1 through .28, each with the history note N, 12/8/2026. "
                 "Posted on the department's rules page as \"7.35.3 NMAC Approved Rule\" and held "
                 "from it on November 30, 2026. As of that day it does not appear in the New Mexico "
                 "Register through Volume XXXVII, Issue 22. The rule page of this site still "
                 "typesets the August 25 text. Every difference from the August 25 text is in "
                 "analysis/2026-12-08-adopted-7.35.3-delta.md",
    },
    {
        "slug": "rules-7.35.2-amendments-adopted-2026-12-08-approved",
        "name": "The adopted amendment to 7.35.2 NMAC",
        "file": "documents/rules-7.35.2-amendments-adopted-2026-12-08-approved.pdf",
        "cite": "7.35.2 NMAC Approved Amendment, Sections 7, 10, and 24, effective December 8, 2026",
        "date": "2026-12-08",
        "event": "e-2026-11-19",
        "what": "The amendment to 7.35.2.7, .10, and .24 NMAC as adopted, effective December 8, "
                "2026: the definitions that 7.35.3.7 imports, with the certifying clinician removed",
        "status": "current",
        "notes": "6 pages, strike-and-add text against the rule adopted June 23, 2026. Identical to "
                 "the August 25 proposal except that the certifying clinician definition and its "
                 "references are removed, with minor corrections of wording. Posted on the "
                 "department's rules page as \"7.35.2 NMAC Approved Amendment\" and held from it on "
                 "November 30, 2026. The comparison is "
                 "analysis/2026-12-08-adopted-7.35.2-delta.md",
    },
    {
        "slug": "rules-7.35.3-statement-of-reasons-2026-11-19",
        "name": "Statement of Reasons for adoption",
        "file": "documents/rules-7.35.3-statement-of-reasons-2026-11-19.pdf",
        "cite": "Statement of Reasons for adoption of 7.35.3 NMAC and amendments to 7.35.2 NMAC, "
                "executed, dated November 19, 2026",
        "date": "2026-11-19",
        "event": "e-2026-11-19",
        "what": "The Secretary's findings adopting 7.35.3 NMAC and the amendments to 7.35.2.7, "
                "10, and 24 NMAC as revised in response to public comments, adopting the "
                "reasoning of the November 9 response and the hearing officer's recommendations",
        "status": "record",
        "notes": "5 pages, a scan with no text layer. Its text was taken by optical character "
                 "recognition and is in the repository at "
                 "source-text/rules-7.35.3-statement-of-reasons-2026-11-19.txt. The scan frames each "
                 "page so that lines at its edges are lost: the end of finding 2, the end of finding "
                 "7 and the start of finding 8, the end of finding 12, and the signature block. The "
                 "handwritten date on page 5 reads 11/19/2026. Posted on the department's rules page "
                 "as \"7.35.3 NMAC Statement of Reasons, Executed\"",
    },
    {
        "slug": "rules-7.35.3-hearing-officer-report-2026-11-13",
        "name": "Report of the hearing officer",
        "file": "documents/rules-7.35.3-hearing-officer-report-2026-11-13.pdf",
        "cite": "Report of Hearing Officer, rule hearing of October 2, 2026, Craig T. Erickson, "
                "November 13, 2026",
        "date": "2026-11-13",
        "event": "e-2026-11-13",
        "what": "The hearing officer's summary of the hearing, the written comments, and the "
                "November 9 response, with his analysis and recommendation to the Secretary",
        "status": "record",
        "notes": "66 pages. Recommends adopting 7.35.3 NMAC \"as set forth in DOH Exhibit 1 as "
                 "revised by the written Response of the Department found in DOH Exhibit 9\", and "
                 "the 7.35.2 amendments except the certifying clinician definition, p. 66. Posted "
                 "on the department's rules page and held from it on November 30, 2026",
    },
    {
        "slug": "rules-7.35.3-transmittal-letter-2026-11-13",
        "name": "The hearing officer's transmittal letter",
        "file": "documents/rules-7.35.3-transmittal-letter-2026-11-13.pdf",
        "cite": "Letter of Craig T. Erickson to Cabinet Secretary Gina DeBlassie, November 13, 2026",
        "date": "2026-11-13",
        "event": "e-2026-11-13",
        "what": "The letter transmitting the hearing officer's report and the official file of "
                "the hearing to the Secretary",
        "status": "record",
        "notes": "1 page. States that the original recording of the hearing is held by the "
                 "department's Office of General Counsel. Posted on the department's rules page as "
                 "\"Transmittal Letter to Secretary DeBlassie\"",
    },
    {
        "slug": "rules-7.35.3-response-to-comments-2026-11-09",
        "name": "The department's response to public comments",
        "file": "documents/rules-7.35.3-response-to-comments-2026-11-09.pdf",
        "cite": "Department of Health response to public comments on 7.35.3 NMAC, "
                "November 9, 2026",
        "date": "2026-11-09",
        "event": "e-2026-11-09",
        "what": "The office of general counsel's written responses to the substantive proposals "
                "in the public comments on 7.35.3 NMAC, organized by topic, stating the "
                "revisions the department proposes and the proposals it declines, with reasons",
        "status": "record",
        "notes": "10 pages, addressed to the hearing officer, Craig Erickson, and signed by the "
                 "department's Deputy General Counsel. It proposes revisions to the text heard "
                 "October 2; it is not adopted text. It addresses 7.35.3 NMAC only and does not "
                 "address the proposed amendments to 7.35.2 NMAC. Posted on the department's "
                 "rules page and held from it on November 15, 2026",
    },
    {
        "slug": "rules-7.35.3-exhibit-binder-2026-10-05",
        "name": "The final exhibit binder for the October 2 hearing",
        "file": "documents/rules-7.35.3-exhibit-binder-2026-10-05.pdf",
        "cite": "Department of Health exhibit binder, final, for the October 2, 2026 hearing on "
                "7.35.3 NMAC and the amendments to 7.35.2 NMAC, completed October 5, 2026",
        "date": "2026-10-05",
        "event": "e-2026-10-05",
        "what": "The department's final exhibit binder for the hearing, with the proposed texts "
                "and every written public comment received by the close of the hearing",
        "status": "record",
        "notes": "203 pages. Posted on the Sunshine Portal as \"0. 7.35.3 NMAC Exhibit Binder Final\" "
                 "(<a href=\"https://statenm.my.salesforce.com/sfc/p/#4100000137C2/a/UW00000BgXE9/y5xSY_gTinbYogo1hsTj5fy3sde8G6VoUhKzTLjSit8\" target=\"_blank\" rel=\"noopener\">on the portal</a>); the file's "
                 "metadata dates it October 5, 2026. Exhibit 8 runs 8.A through 8.XXX, 76 exhibits: "
                 "the 51 of the October 1 binder and 25 more, 8.ZZ through 8.XXX, the last sent "
                 "October 2 at 4:53 PM. Exhibit 8.MM, a second copy of the comment at 8.GG in the "
                 "October 1 binder, is marked withdrawn, leaving 75 written comments. The binder's "
                 "list of exhibits ends at 8.RRR; 8.SSS through 8.XXX are in the binder and not on "
                 "the list. Held from the portal on November 15, 2026",
    },
    {
        "slug": "recording-2026-10-02-hearing",
        "name": "Department recording of the October 2 rule hearing",
        "file": "",
        "cite": "Recording of the October 2, 2026 rule hearing on 7.35.3 NMAC and the 7.35.2 amendments, posted on the Sunshine Portal",
        "date": "2026-10-02",
        "event": "e-2026-10-02",
        "what": "The department's video recording of the rule hearing, posted with the hearing's record on the Sunshine Portal",
        "status": "record",
        "notes": "Posted as \"Medical Psilocybin Rules Hearing 10226 - Recording\", an MP4, in the Sunshine Portal's rule hearing record for 7.35.3 NMAC. "
                 "<a href=\"https://statenm.my.salesforce.com/sfc/p/#4100000137C2/a/j80000003o0H/E7HWX6gYGpsHosAJVdrlOAm_E_0QSkYRvmeF1CRYejw\" target=\"_blank\" rel=\"noopener\">On the Sunshine Portal</a>, not published on this site. "
                 "Found there on November 15, 2026. No transcript by the department is posted. A "
                 "machine transcript made from it on November 15, uncorrected and without speaker "
                 "labels, is in the repository at "
                 "source-text/hearing-2026-10-02-recording-machine-transcript.txt",
    },
    {
        "slug": "rules-7.35.3-exhibit-binder-2026-10-01",
        "name": "The exhibit binder for the October 2 hearing",
        "file": "documents/rules-7.35.3-exhibit-binder-2026-10-01.pdf",
        "cite": "Department of Health exhibits for the October 2, 2026 hearing on 7.35.3 NMAC "
                "and the amendments to 7.35.2 NMAC, published October 1, 2026",
        "date": "2026-10-01",
        "event": "e-2026-10-01",
        "what": "The department's exhibit binder for the hearing as posted the day before it, "
                "with the proposed texts and the written public comments received by then. "
                "Completed by the final binder of October 5",
        "status": "record",
        "notes": "153 pages. The department's exhibits for the October 2 hearing: Exhibit 1 the proposed 7.35.3 NMAC and Exhibit 2 the proposed amendments to 7.35.2 NMAC, each identical in its words to the August 25 publication; the notice; the affidavits of publication; the hearing officer's appointment; and, as Exhibit 8, 51 written public comments, 8.A through 8.YY. It lists no anticipated revisions",
    },
    {
        "slug": "rules-draft-2026-08-25-published",
        "name": "Revised proposed rule",
        "file": "documents/rules-draft-2026-08-25-published.pdf",
        "cite": "The revised proposed rule, August 25, 2026, 20 pages",
        "date": "2026-08-25",
        "event": "e-2026-08-25",
        "what": "The revised proposed rule as published August 25, with the October 2 hearing "
                "noticed the same day, heard October 2 and superseded by the adopted rule "
                "effective December 8, 2026. The site's rule page and content pages still cite it",
        "status": "superseded",
        "superseded_by": "rules-7.35.3-adopted-2026-12-08-approved",
        "chain": True,
        "notes": "20 pages. Sections 7.35.3.1 through .28, typeset on this site at "
                 "<a href=\"rule.html\">The published rule</a>",
    },
    {
        "slug": "rules-7.35.2-amendments-2026-08-25-published",
        "name": "Proposed amendments to 7.35.2 NMAC",
        "file": "documents/rules-7.35.2-amendments-2026-08-25-published.pdf",
        "cite": "Proposed amendments to 7.35.2.7, .10, and .24 NMAC, August 25, 2026",
        "date": "2026-08-25",
        "event": "e-2026-08-25",
        "what": "Proposed amendments to the adopted producer and laboratory rule: the "
                "program's definitions, producer sales to healing centers, and the "
                "transportation of psilocybin. Superseded by the amendment adopted effective "
                "December 8, 2026, which removes the certifying clinician",
        "status": "superseded",
        "superseded_by": "rules-7.35.2-amendments-adopted-2026-12-08-approved",
        "notes": "6 pages. Strike-and-add text for 7.35.2.7, 7.35.2.10, and 7.35.2.24; the "
                 "definitions that 7.35.3.7 imports, certifying clinician and practitioner "
                 "among them",
    },
    {
        "slug": "hearing-notice-2026-08-25",
        "name": "Notice of the rule hearing",
        "file": "documents/hearing-notice-2026-08-25.pdf",
        "cite": "The notice of the October 2, 2026 rule hearing",
        "date": "2026-08-25",
        "event": "e-2026-08-25",
        "what": "The notice fixing the rule hearing for October 2, 2026, 9:00 AM, in the "
                "Harold Runnels Building auditorium in Santa Fe, in person, by video "
                "conference, and by telephone",
        "status": "current",
        "notes": "2 pages. The hearing's official time, place, access, and written-comment "
                 "instructions",
    },
    {
        "slug": "recording-2026-08-21-committee",
        "name": "Department recording, Training and Education Committee",
        "file": "",
        "cite": "August 21 committee recording, automatic captions, no speaker labels",
        "date": "2026-08-21",
        "event": "e-2026-08-21",
        "what": "The department's recording of the meeting, published on its YouTube channel",
        "status": "record",
        "notes": "2 hours 6 minutes. <a href=\"https://www.youtube.com/watch?v=Wwpm3mb-6TA\" target=\"_blank\" "
                 "rel=\"noopener\">On the department's YouTube channel</a>, not published on this "
                 "site. Its automatic captions carry no speaker labels and are in the repository "
                 "at source-text/recordings/2026-08-21-tae-Wwpm3mb-6TA.txt",
    },
    {
        "slug": "recording-2026-08-14-board",
        "name": "Department recording, Advisory Board",
        "file": "",
        "cite": "August 14 board recording, automatic captions, no speaker labels",
        "date": "2026-08-14",
        "event": "e-2026-08-14",
        "what": "The department's recording of the meeting, published on its YouTube channel",
        "status": "record",
        "notes": "1 hour 8 minutes. <a href=\"https://www.youtube.com/watch?v=3wb4IZGzAZw\" target=\"_blank\" "
                 "rel=\"noopener\">On the department's YouTube channel</a>, not published on this "
                 "site. Its automatic captions carry no speaker labels and are in the repository "
                 "at source-text/recordings/2026-08-14-board-3wb4IZGzAZw.txt",
    },
    {
        "slug": "summary-recommended-rules",
        "name": "Summary of the recommended rules",
        "file": None,
        "date": "2026-07-27",
        "event": "e-2026-07-27",
        "what": "The Training and Education Committee's recommendation on the practicum and "
                "didactic hours, stated in plain language",
        "status": "current",
        "notes": "Five pages. Not published on this site; its figures are stated in full on "
                 "<a href=\"history/recommendation.html\">The committee recommendation</a>",
    },
    {
        "slug": "rules-draft-2026-07-23-published",
        "name": "Published proposed rule",
        "file": "documents/rules-draft-2026-07-23-published.pdf",
        "cite": "The published proposed rule, July 23, 2026, 19 pages",
        "date": "2026-07-23",
        "event": "e-2026-07-23",
        "what": "The proposed rule as published July 23, set aside with its August 28 "
                "hearing and superseded by the August 25 revision",
        "status": "superseded",
        "superseded_by": "rules-draft-2026-08-25-published",
        "chain": True,
        "notes": "19 pages. Sections 7.35.3.1 through .28. Stood as the last published text "
                 "from the set-aside, on the record by August 14, until the August 25 "
                 "publication",
    },
    {
        "slug": "nmmpab-2026-07-17-board-transcript",
        "name": "Advisory Board transcript",
        "file": "documents/NMMPAB-2026-07-17-board-transcript.pdf",
        "cite": "July 17 board transcript, unofficial, no speaker labels",
        "date": "2026-07-17",
        "event": "e-2026-07-17-am",
        "what": "The morning Advisory Board meeting, at which the hours went to committee and "
                "the controlled-substance number was kept",
        "status": "record",
        "notes": "23 pages. Unofficial. No speaker labels",
    },
    {
        "slug": "nmmpab-2026-07-17-committee-transcript",
        "name": "Training and Education Committee transcript",
        "file": "documents/NMMPAB-2026-07-17-committee-transcript.pdf",
        "cite": "July 17 committee transcript, unofficial, no speaker labels",
        "date": "2026-07-17",
        "event": "e-2026-07-17-pm",
        "what": "The afternoon committee session that took up the deferred hours",
        "status": "record",
        "notes": "23 pages. Unofficial. No speaker labels",
    },
    {
        "slug": "metz-recommendations-2026-07-17",
        "name": "Dr. Anne Metz's written recommendations",
        "file": "documents/metz-recommendations-2026-07-17.pdf",
        "cite": "Dr. Anne Metz's written recommendations, presented July 17",
        "date": "2026-07-17",
        "event": "e-2026-07-17-pm",
        "what": "The four recommendations presented to the committee, in writing",
        "status": "record",
        "notes": "6 pages",
    },
    {
        "slug": "metz-onepager-2026-07-17",
        "name": "Dr. Anne Metz's one-page summary",
        "file": "documents/metz-onepager-2026-07-17.pdf",
        "cite": "Dr. Anne Metz's one-page summary, July 17",
        "date": "2026-07-17",
        "event": "e-2026-07-17-pm",
        "what": "The same four recommendations on one page",
        "status": "record",
        "notes": "1 page",
    },
    {
        "slug": "metz-slides-2026-07-17",
        "name": "Dr. Anne Metz's slides",
        "file": "documents/metz-slides-2026-07-17.pptx",
        "cite": "Dr. Anne Metz's slides, July 17",
        "date": "2026-07-17",
        "event": "e-2026-07-17-pm",
        "what": "The slides shown with the presentation",
        "status": "record",
        "notes": "6 slides. PowerPoint, not PDF",
    },
    {
        "slug": "recording-2026-07-16-eolc",
        "name": "Department recording, End-of-Life Care committee",
        "file": "",
        "cite": "July 16 End-of-Life Care committee recording, automatic captions, no speaker labels",
        "date": "2026-07-16",
        "event": "e-2026-07-16",
        "what": "The department's recording of the meeting, published on its YouTube channel",
        "status": "record",
        "notes": "1 hour 41 minutes. <a href=\"https://www.youtube.com/watch?v=aNGCtJHUTSY\" target=\"_blank\" "
                 "rel=\"noopener\">On the department's YouTube channel</a>, not published on this "
                 "site. Its automatic captions carry no speaker labels and are in the repository "
                 "at source-text/recordings/2026-07-16-eolc-aNGCtJHUTSY.txt",
    },
    {
        "slug": "rules-draft-2026-07-09",
        "name": "Board-meeting draft",
        "file": "documents/rules-draft-2026-07-09.pdf",
        "cite": "The July 9 board-meeting draft, superseded",
        "date": "2026-07-09",
        "event": "e-2026-07-09",
        "what": "The draft the Advisory Board went through section by section on July 9",
        "status": "superseded",
        "superseded_by": "rules-draft-2026-07-23-published",
        "chain": True,
        "notes": "17 pages. Placeholder section numbers, shown as 7.35.3.X. Carried the older "
                 "waiver dates of December 31, 2026 and June 30, 2027, which the board extended "
                 "by vote that day without the text being updated",
    },
    {
        "slug": "nmmpab-2026-07-09-transcript",
        "name": "Advisory Board transcript",
        "file": "documents/NMMPAB-2026-07-09-transcript.pdf",
        "cite": "July 9 board transcript, unofficial, speaker-tagged",
        "date": "2026-07-09",
        "event": "e-2026-07-09",
        "what": "The Advisory Board meeting that resolved reciprocity and tabled the hours",
        "status": "record",
        "notes": "34 pages. Unofficial. Speaker-tagged",
    },
    {
        "slug": "recording-2026-06-26-board",
        "name": "Department recording, Advisory Board",
        "file": "",
        "cite": "June 26 board recording, automatic captions, no speaker labels",
        "date": "2026-06-26",
        "event": "e-2026-06-26",
        "what": "The department's recording of the meeting, published on its YouTube channel",
        "status": "record",
        "notes": "2 hours 21 minutes. <a href=\"https://www.youtube.com/watch?v=lfT4X5YObro\" target=\"_blank\" "
                 "rel=\"noopener\">On the department's YouTube channel</a>, not published on this "
                 "site. Its automatic captions carry no speaker labels and are in the repository "
                 "at source-text/recordings/2026-06-26-board-lfT4X5YObro.txt",
    },
    {
        "slug": "recording-2026-06-25-committee",
        "name": "Department recording, Training and Education Committee",
        "file": "",
        "cite": "June 25 committee recording, automatic captions, no speaker labels",
        "date": "2026-06-25",
        "event": "e-2026-06-25",
        "what": "The department's recording of the meeting, published on its YouTube channel",
        "status": "record",
        "notes": "2 hours 13 minutes. <a href=\"https://www.youtube.com/watch?v=ZrEJz6xaBpQ\" target=\"_blank\" "
                 "rel=\"noopener\">On the department's YouTube channel</a>, not published on this "
                 "site. Its automatic captions carry no speaker labels and are in the repository "
                 "at source-text/recordings/2026-06-25-tae-ZrEJz6xaBpQ.txt",
    },
    {
        "slug": "rules-draft-2026-06-25",
        "name": "Department draft",
        "file": "documents/rules-draft-2026-06-25.pdf",
        "cite": "The June 25 department draft, superseded",
        "date": "2026-06-25",
        "event": "e-2026-06-25",
        "what": "The department's first rules-style draft of the training subject",
        "status": "superseded",
        "superseded_by": "rules-draft-2026-07-09",
        "chain": True,
        "notes": "11 pages. Introduced the module test-out mechanism that every later draft "
                 "keeps, and the first reciprocity provision",
    },
    {
        "slug": "recommendation-2026-06-12",
        "name": "Committee recommendation",
        "file": "documents/recommendation-2026-06-12.pdf",
        "cite": "The June 12 committee recommendation, the origin document",
        "date": "2026-06-12",
        "event": "e-2026-06-12",
        "what": "The Training and Education Committee's own recommendation, the origin document "
                "of this rulemaking",
        "status": "record",
        "chain": True,
        "notes": "9 pages. Origin of the 100 and 120 practicum hours and the 20 supervisory "
                 "hours. Compared provision by provision on "
                 "<a href=\"history/changes.html\">Section by section</a>",
    },
    {
        "slug": "recording-2026-06-12-committee",
        "name": "Department recording, Training and Education Committee",
        "file": "",
        "cite": "June 12 committee recording, automatic captions, no speaker labels",
        "date": "2026-06-12",
        "event": "e-2026-06-12",
        "what": "The department's recording of the meeting, published on its YouTube channel",
        "status": "record",
        "notes": "2 hours 1 minute. <a href=\"https://www.youtube.com/watch?v=8-0m59laErY\" target=\"_blank\" "
                 "rel=\"noopener\">On the department's YouTube channel</a>, not published on this "
                 "site. Its automatic captions carry no speaker labels and are in the repository "
                 "at source-text/recordings/2026-06-12-tae-8-0m59laErY.txt",
    },
    {
        "slug": "recording-2026-05-22-committee",
        "name": "Department recording, Training and Education Committee, first 13 minutes",
        "file": "",
        "cite": "May 22 committee recording, first 13 minutes, automatic captions, no speaker labels",
        "date": "2026-05-22",
        "event": "e-2026-05-22",
        "what": "The department's recording of the meeting, published on its YouTube channel",
        "status": "record",
        "notes": "13 minutes, ending mid-sentence. Published under the title May 26, 2026. <a href=\"https://www.youtube.com/watch?v=gZJS4sPuacg\" target=\"_blank\" "
                 "rel=\"noopener\">On the department's YouTube channel</a>, not published on this "
                 "site. Its automatic captions carry no speaker labels and are in the repository "
                 "at source-text/recordings/2026-05-22-tae-gZJS4sPuacg.txt. The index beside it states the basis for the date",
    },
    {
        "slug": "medical-psilocybin-act-sb219-2025",
        "name": "The Medical Psilocybin Act",
        "file": "documents/medical-psilocybin-act-sb219-2025.pdf",
        "cite": "The Medical Psilocybin Act, Sections 26-2D-1 through 26-2D-11 NMSA 1978, as enacted in 2025",
        "date": "2025-06-20",
        "event": "e-2025-06-20",
        "what": "The enabling statute. It creates the program and the advisory board, defines "
                "the clinician and the qualified patient, lists the qualifying conditions, "
                "exempts clinicians and patients from penalty, and leaves clinician "
                "qualifications to department rulemaking",
        "status": "current",
        "notes": "18 pages. The enrolled bill, Senate Bill 219, 57th Legislature, first session, 2025, "
                 "enacted as Laws 2025, Chapter 73 and compiled as Sections 26-2D-1 through 26-2D-11 "
                 "NMSA 1978. The definitions the rulemaking imports are at 26-2D-3, the exemption from "
                 "criminal and civil penalties at 26-2D-5; the Schedule I carve-out is the bill's "
                 "Section 12, which amended 30-31-6 NMSA 1978. Section by section on "
                 "<a href=\"/statute/\">The statute</a>",
    },
]


# ---------------------------------------------------------------------------
# The gaps register. Every row names the event it belongs to, and every event it
# names carries the reciprocal absence line. `at_event` is the sentence the
# event shows; `means` is the sentence the register shows.
# ---------------------------------------------------------------------------

GAPS = [
    {
        "id": "gap-minutes",
        "name": "Official minutes, any meeting",
        "means": "Nothing on this site is official minutes. One consequence: the mover of the "
                 "June 26 motion is attributed from a meeting-note summary, because the "
                 "captions of the department's recording carry no speaker labels",
        "at_event": "No official minutes of this meeting is held on this site, and the mover of "
                    "the motion is attributed from a meeting-note summary.",
        "events": ["e-2026-06-26"],
    },
    {
        "id": "gap-may22",
        "name": "May 22 committee meeting, the full record",
        "means": "The department's recording of this meeting runs 13 minutes and ends "
                 "mid-sentence. It is published under the title May 26, 2026, and the "
                 "department's link to it is labeled May 29. The recording is in the register. "
                 "No record of the rest of the meeting is held",
        "at_event": "The department's recording of this meeting runs 13 minutes and ends "
                    "mid-sentence, and is published under the title May 26, 2026. No record of "
                    "the rest of the meeting is held.",
        "events": ["e-2026-05-22"],
    },
    {
        "id": "gap-aug14",
        "name": "The notice setting aside the July 23 publication",
        "means": "The department's announcement setting aside the July 23 publication and the "
                 "August 28 hearing is not held. The set-aside is sourced to how it was spoken "
                 "of at the August 14 board meeting, whose recording is in the register",
        "at_event": "No notice of the set-aside is held on this site.",
        "events": ["e-2026-08-14"],
    },
]


# ---------------------------------------------------------------------------
# The chain. Newest first. Each event is one meeting, publication, filing, or
# scheduled date.
#
#   id        e-YYYY-MM-DD, with -am or -pm where a day carries two events
#   kind      meeting, document, filing, scheduled, or anticipated; scheduled
#             belongs only to a meeting a public body set on its own record or
#             a hearing a published notice fixes, and anticipated to a date the
#             department has stated that no notice yet fixes
#   part      the mono line under the date, where a day carries two events
#   what      what happened, outcome first
#   changed   one state transition per line, each naming the page that owns it
#   said      what was said, where this page does not own the account
#   attached  document slugs, newest first within the event
#   absent    gap ids; the reciprocal of the gap row's `events`
#   deeper    the account that holds this event in full
# ---------------------------------------------------------------------------

EVENTS = [
    {
        "id": "e-2026-11-19",
        "date": "2026-11-19",
        "kind": "document",
        "what": "<b>The Secretary of Health adopted 7.35.3 NMAC and the amendments to 7.35.2.7, "
                ".10, and .24 NMAC</b>, each \"as revised in response to public comments\", by a "
                "Statement of Reasons in the name of Cabinet Secretary Gina DeBlassie whose "
                "handwritten date reads November 19, 2026. The Statement adopts the reasoning of the "
                "November 9 response and the hearing officer's recommendations (findings 11, 13, "
                "and 16, pp. 3 to 4). Both texts are effective December 8, 2026, 7.35.3.5, p. 1. "
                "The department posted the adopted texts, the Statement, the hearing officer's "
                "report, and his transmittal letter on its rules page; they were held from it on "
                "November 30, 2026. As of that day the adopted texts do not appear in the New Mexico "
                "Register through Volume XXXVII, Issue 22, November 17, 2026; the Register's 2026 "
                "schedule sets Issue 23 for December 8. On that day the rule page and the content pages "
                "of this site stated the August 25 text; they were revised to the adopted text on "
                "December 1, 2026. Every difference is in "
                "analysis/2026-12-08-adopted-7.35.3-delta.md, and the adopted text against the "
                "November 9 response in analysis/2026-12-08-response-commitments-vs-adopted.md.",
        "changed": [
            ("<b>The certifying clinician.</b> Removed from the rule and from the 7.35.2.7 "
             "definitions, with its controlled substance number, its module, its continuing "
             "education, and the in-person examination. The patient's practitioner submits the "
             "enrollment, 7.35.3.8, p. 1.",
             "rule.html#s8", "7.35.3.8"),
            ("<b>Screening and referral.</b> Before certifying a patient the practitioner uses the "
             "department screening tool, which must list 17 conditions, treatments, devices, and "
             "histories, and refers the patient to a medical provider where it indicates risk or "
             "the patient has not seen one in 12 months, 7.35.3.8 (B)(7) and (F), pp. 2 to 3. The "
             "November 9 response listed twelve.",
             "rule.html#s8", "7.35.3.8"),
            ("<b>Enrollment.</b> The department decides within 10 business days, 7.35.3.8 (C), p. 2.",
             "rule.html#s8", "7.35.3.8"),
            ("<b>Practitioner licenses.</b> A list of qualifying licenses, ending \"psychiatric nurse "
             "practitioner, or an advanced practice nurse practitioner with certification to "
             "conduct psychotherapy\", and a letter from a licensing body for any other, "
             "7.35.3.9 (D)(1), p. 4.",
             "eligibility.html", "Which licenses qualify"),
            ("<b>The landlord statement.</b> Replaced by an attestation that the applicant is aware "
             "of the legal risks concerning the property, 7.35.3.11 (A)(22)(b), p. 6, and (B)(10), "
             "p. 7.",
             "rule.html#s11", "7.35.3.11"),
            ("<b>Records.</b> Healing center and educational program record retention plans must "
             "require five years, 7.35.3.11 (A)(11), p. 6, and 7.35.3.12 (A)(9), p. 7. No five-year "
             "requirement for practitioners or facilitators appears, though the November 9 "
             "response proposed one.",
             "rule.html#s11", "7.35.3.11"),
            ("<b>Training.</b> \"suicidality response\" is added to the therapy module; the "
             "social, cultural, and historical topic and the SERT topic move into it from the New "
             "Mexico module, with the Native American wording unchanged, 7.35.3.18 (A) and (B)(1), "
             "p. 12. The practicum hours are unchanged.",
             "history/hours.html", "The training hours"),
            ("<b>The reciprocity practicum.</b> Two individual sessions and one group session, "
             "7.35.3.10 (D)(1), p. 5.",
             "history/deferred.html", "What a practicum change touches"),
            ("<b>Healing centers.</b> No person entering may possess firearms or other weapons, "
             "7.35.3.20 (B), p. 14. Staffing: one practitioner for every nine patients and one "
             "additional practitioner, facilitator, or qualified student for every three, "
             "7.35.3.20 (H)(5), p. 15.",
             "rule.html#s20", "7.35.3.20"),
            ("<b>Appeals.</b> The appellant bears the burden only on the denial of an initial "
             "application; in all other cases the department bears it, 7.35.3.27 (L), p. 19.",
             "rule.html#s27", "7.35.3.27"),
        ],
        "attached": ["rules-7.35.3-adopted-2026-12-08-approved",
                     "rules-7.35.2-amendments-adopted-2026-12-08-approved",
                     "rules-7.35.3-statement-of-reasons-2026-11-19"],
    },
    {
        "id": "e-2026-11-13",
        "date": "2026-11-13",
        "kind": "filing",
        "what": "<b>The hearing officer, Craig T. Erickson, reported to the Secretary</b>, "
                "recommending adoption of 7.35.3 NMAC as published, Exhibit 1, as revised by the "
                "department's November 9 response, Exhibit 9, and of the amendments to 7.35.2.7, "
                ".10, and .24 NMAC except the definition of certifying clinician. The report counts "
                "approximately 30 comments at the hearing and 80 written comments, p. 65. He sent "
                "the report and the official file of the hearing to the Secretary by letter the "
                "same day.",
        "attached": ["rules-7.35.3-hearing-officer-report-2026-11-13",
                     "rules-7.35.3-transmittal-letter-2026-11-13"],
    },
    {
        "id": "e-2026-11-09",
        "date": "2026-11-09",
        "kind": "filing",
        "what": "<b>The department's office of general counsel responded in writing to the "
                "substantive proposals in the public comments on 7.35.3 NMAC</b>, addressed to "
                "the hearing officer, organized in eleven topics, stating the revisions the "
                "department proposes to the text heard October 2 and the proposals it declines. "
                "The revisions were proposed here and adopted, with differences, on "
                "<a href=\"#e-2026-11-19\">November 19</a>. The response does not address the proposed "
                "amendments to 7.35.2 NMAC. What the comments asked for, beside the response, is "
                "on <a href=\"history/comments.html\">Comments and the response</a>.",
        "changed": [
            ("<b>The certifying clinician.</b> The department proposes to remove the certifying "
             "clinician from the rule, with its requirements at 7.35.3.18 (B) and its continuing "
             "education, and to have practitioners certify patients through a department "
             "screening tool and referral. The provider who certifies a patient would not "
             "be required to hold a controlled-substances registration. Response, pp. 2 to 3.",
             "rule.html#s9", "7.35.3.9"),
            ("<b>The in-person examination.</b> The department proposes to remove the in-person "
             "examination at 7.35.3.13 (A). A patient who has not seen a medical provider in "
             "the previous 12 months would be referred to one before certification, and the "
             "practitioner would attest to the screening, any referral, and a written plan "
             "for any identified medical risk. Response, pp. 2 to 3.",
             "rule.html#s13", "7.35.3.13"),
            ("<b>Patient enrollment.</b> The department proposes to reduce the 30-calendar-day "
             "processing period at 7.35.3.8 (C) to 10 business days and to restate the process "
             "as enrollment of a patient. Response, p. 1.",
             "rule.html#s8", "7.35.3.8"),
            ("<b>The landlord statement.</b> The department proposes to strike the landlord or "
             "property-owner statement at 7.35.3.11 (A) and (B) and to require instead that the "
             "applicant attest to owning the property or to awareness of the legal risk, and "
             "that the patient attest to having been informed of the legal status of "
             "psilocybin. Response, p. 4.",
             "rule.html#s11", "7.35.3.11"),
            ("<b>Staffing ratios.</b> The department proposes, at 7.35.3.20 (H), one practitioner "
             "and one additional practitioner or facilitator for an individual session, and for "
             "a group one practitioner for every nine patients and one additional practitioner, "
             "facilitator, or qualified student for every three, with the practitioner present "
             "in the building. Response, p. 5.",
             "rule.html#s20", "7.35.3.20"),
            ("<b>Practitioner eligibility.</b> The department proposes to list qualifying "
             "licenses at 7.35.3.9 (E)(1), with a provision for a letter from a licensing body "
             "stating that medical psilocybin is within the licensee's scope of practice. "
             "Response, pp. 5 to 6.",
             "eligibility.html", "Which licenses qualify"),
            ("<b>The reciprocity practicum.</b> The department identifies the conflict between "
             "7.35.3.10 (D)(1) and 7.35.3.19 (H)(4)(b) as a typographic error and proposes "
             "that both read one group session. Response, p. 7.",
             "history/deferred.html", "What a practicum change touches"),
            ("<b>The practicum hours.</b> The department declines to reduce them. Response, p. 6.",
             "history/hours.html", "The training hours"),
            ("<b>Appeals.</b> The department proposes that at 7.35.3.27 (L) the appellant bear "
             "the burden on the denial of an initial application and the department bear it on "
             "a suspension or revocation. Response, p. 10.",
             "rule.html#s27", "7.35.3.27"),
        ],
        "attached": ["rules-7.35.3-response-to-comments-2026-11-09"],
    },
    {
        "id": "e-2026-10-05",
        "date": "2026-10-05",
        "kind": "filing",
        "what": "<b>The department completed its final exhibit binder for the October 2 "
                "hearing</b>, posted on the Sunshine Portal: the exhibits of the October 1 binder "
                "and 25 written public comments received after it, 8.ZZ through 8.XXX, 75 written "
                "comments in all once Exhibit 8.MM is withdrawn. The hearing notice states that "
                "written comments \"will be published on the agency website ... within 3 days of "
                "receipt\"; as of November 15, 2026 the department's rules page links only \"7.35.3 "
                "Public Comment submitted by October 1, 2026\", and the 25 later comments appear "
                "only in this binder.",
        "attached": ["rules-7.35.3-exhibit-binder-2026-10-05"],
    },
    {
        "id": "e-2026-10-02",
        "date": "2026-10-02",
        "kind": "meeting",
        "what": "<b>The rule hearing on 7.35.3 NMAC and the 7.35.2 amendments, 9:00 AM, "
                "Harold Runnels Building auditorium, Santa Fe</b>, in person, by video "
                "conference, and by telephone, after a first setting of August 28 was set aside "
                "with the July 23 publication. Fixed by the <a href=\"#doc-hearing-notice-2026-08-25\">notice published "
                "August 25</a>; written comment was due by the close of the hearing. The department's recording is posted on the Sunshine Portal; no transcript by the department is posted. The department's written response to the comments on 7.35.3 NMAC followed on <a href=\"#e-2026-11-09\">November 9</a>, the hearing officer's report on <a href=\"#e-2026-11-13\">November 13</a>, and the adoption on <a href=\"#e-2026-11-19\">November 19</a>.",
        "attached": ["recording-2026-10-02-hearing"],
    },
    {
        "id": "e-2026-10-01",
        "date": "2026-10-01",
        "kind": "filing",
        "what": "<b>The department posted its exhibit binder for the October 2 hearing</b>: the "
                "proposed 7.35.3 NMAC and the proposed amendments to 7.35.2 NMAC as exhibited, "
                "each identical in its words to the August 25 publication, and 51 written "
                "public comments, 8.A through 8.YY. The binder lists no anticipated revisions. "
                "The department completed it with the <a href=\"#e-2026-10-05\">final binder of "
                "October 5</a>.",
        "attached": ["rules-7.35.3-exhibit-binder-2026-10-01"],
    },
    {
        "id": "e-2026-09-11",
        "date": "2026-09-11",
        "kind": "scheduled",
        "what": "<b>The full Advisory Board meets in the afternoon</b>, to take up the "
                "Training and Education Committee's work; the Research and Continuous "
                "Improvement Committee meets that morning. Scheduled at the August 14 board "
                "meeting.",
    },
    {
        "id": "e-2026-09-04",
        "date": "2026-09-04",
        "kind": "scheduled",
        "what": "<b>The Training and Education Committee meets, 9 to 11 AM.</b> Scheduled at "
                "the close of the August 21 meeting, after the September 11 and 18 mornings "
                "were found taken.",
    },
    {
        "id": "e-2026-08-25",
        "date": "2026-08-25",
        "kind": "document",
        "what": "<b>The department published the revised proposed rule for 7.35.3 NMAC, "
                "proposed amendments to 7.35.2 NMAC, and the notice of the October 2 rule "
                "hearing.</b> The revised rule, 20 pages, supersedes the set-aside July 23 "
                "text and follows the structure the department showed beside the committee's "
                "proposal on August 21. One hearing covers the new rule and the amendments.",
        "changed": [
            ("<b>The hearing.</b> Fixed by notice for October 2, 9:00 AM, in the Harold "
             "Runnels Building auditorium in Santa Fe, in person, by video conference, and "
             "by telephone, with written comment due by the close of the hearing. The date "
             "moves from the department's stated anticipation to a noticed setting.",
             None, None),
            ("<b>Didactic hours.</b> The practitioner and facilitator therapy module rises "
             "from 30 didactic hours to 65, at least one third in person, and the simulated "
             "patient requirement from 5 hours to 10, so the pre-certification module total "
             "moves from 40 hours to 80.",
             "rule.html#s18", "7.35.3.18"),
            ("<b>The curriculum.</b> Eleven topics added, informed consent, cultural "
             "competencies, and traditional and ceremonial practices among them, with no "
             "per-area hour minimums; a new waiver lets the department reduce the didactic "
             "requirements.",
             "rule.html#s18", "7.35.3.18"),
            ("<b>The practicum.</b> The 100 and 120 hour totals stand. New inside them: the "
             "first 20 administration-day hours are with low-risk patients, and the student "
             "must pass case presentations on two of their last four patients to complete "
             "the practicum.",
             "rule.html#s19", "7.35.3.19"),
            ("<b>The role names.</b> Certifying clinician and practitioner stand; medical "
             "screener and licensed provider appear nowhere in the published texts. The "
             "definitions now live in the amended 7.35.2.7, the certifying clinician's with "
             "the controlled-substance number inside it.",
             "history/cs-number.html", "The controlled-substance number"),
            ("<b>The adopted rule.</b> The amendments let producers sell to healing centers, "
             "extend psilocybin transportation to certified practitioners and healing "
             "centers, and add a chain-of-custody duty on the treatment side.",
             "history/changes.html", "Section by section"),
        ],
        "attached": ["rules-draft-2026-08-25-published",
                     "rules-7.35.2-amendments-2026-08-25-published",
                     "hearing-notice-2026-08-25"],
        "deeper": [("rule.html", "All twenty-eight sections, verbatim and annotated"),
                   ("history/changes.html", "What changed from the July 23 text, provision by provision"),
                   ("history/recommendation.html", "The recommendation beside the published text")],
    },
    {
        "id": "e-2026-08-21",
        "date": "2026-08-21",
        "kind": "meeting",
        "what": "<b>The Training and Education Committee reviewed its subcommittee's education "
                "and training proposal beside the department's, and took no vote.</b> The "
                "chair held a vote off deliberately, with the proposals close and the "
                "department's stated publication date the following Tuesday. The department "
                "restated the schedule: revised rules on August 25, and the rule hearing, "
                "whose first setting of August 28 was set aside with the July 23 publication, "
                "anticipated for October 2.",
        "changed": [
            ("<b>The schedule, as the department stated it.</b> Revised rules were placed "
             "on the following Tuesday, and the rule hearing, first set for August 28, was "
             "anticipated for October 2, with the final notice to fix the date. Stated "
             "dates in this rulemaking have moved before.",
             "index.html", "Where things stand"),
            ("<b>The hours question.</b> Both proposals now set 80 classroom hours in place "
             "of the published 40. The subcommittee's practicum stands at 114 hours for "
             "licensed providers and 102 for facilitators; the department's at 120 and 100, "
             "structured differently, with case presentation folded into the practicum "
             "rather than separate.",
             "index.html", "Where things stand"),
        ],
        "said": {
            "basis": "The account was written from a live auto-generated transcript with no "
                     "speaker labels; names are fixed by the surrounding text. The department's "
                     "recording is published and is in the register. The recommendation's "
                     "figures were checked against its captions on October 1, 2026; the "
                     "quotations below were not.",
            "lines": [
                "Dominic Zurlo said the current statute does not allow practicum work with "
                "individuals who do not have a qualifying condition, which is why the "
                "department's proposal carries no well-participants stage.",
                "Zurlo said the department's proposal permits trainee compensation after 50 "
                "practicum hours, and that its 10 post-graduation mentoring hours are an "
                "obligation on programs, optional for graduates.",
                "Anne Metz argued for hour minimums per content area as objective criteria; "
                "Zurlo said the department recommends content areas in the rule without "
                "per-area hours; no resolution was reached.",
                "Senator Jeff Steinborn asked how post-session adverse impact training, "
                "including hallucinogen persisting perception disorder, is ensured in the "
                "language; the chair suggested naming it.",
            ],
        },
        "attached": ["recording-2026-08-21-committee"],
    },
    {
        "id": "e-2026-08-14",
        "date": "2026-08-14",
        "kind": "meeting",
        "what": "<b>The full Advisory Board met, and the set-aside of the July 23 publication "
                "was on the record as an accomplished fact.</b> The department stated it would "
                "publish revised proposed rules on August 25 and placed the rule hearing at "
                "the end of September or early October. A pathway for the committee's work "
                "into the revised rules was arranged: the committee chair and Larry Leeman "
                "were to present the training and education recommendations to the department "
                "the following week, for potential incorporation before publication.",
        "changed": [
            ("<b>The published text.</b> The July 23 publication and its August 28 hearing "
             "were set aside; the July 23 text stood as the last published text of this "
             "rulemaking until the August 25 revision.",
             "rule.html", "The adopted rule"),
            ("<b>The schedule, as the department stated it.</b> Revised rules were placed "
             "at the end of the month, and the rule hearing at the end of September or "
             "early October. The full board meets September 11, afternoon, on the "
             "committee's work.",
             "index.html", "Where things stand"),
        ],
        "said": {
            "basis": "The account was written from a live auto-generated transcript with no "
                     "speaker labels; names are fixed by the surrounding text. The department's "
                     "recording is published and is in the register. The quotations below have "
                     "not been checked against its captions.",
            "lines": [
                "Larry Leeman, on the set-aside: \"one of the reasons why I think the regs "
                "were postponed is because there had been a commitment to the training "
                "committee to be able to work on them.\" No department statement of the "
                "reason appears in the transcript.",
                "Dominic Zurlo said published rules are not set in stone: public comment and "
                "adjustments continue through the rule hearing and after it.",
                "Zurlo stated the program's goal of first patients seen by December, with "
                "rulemaking continuing beyond it.",
            ],
        },
        "attached": ["recording-2026-08-14-board"],
        "absent": ["gap-aug14"],
        "deeper": [],
    },
    {
        "id": "e-2026-07-27",
        "date": "2026-07-27",
        "kind": "filing",
        "what": "<b>The committee recommendation was submitted to the department</b> as a "
                "plain-language summary of the recommended rules, resolving the practicum and "
                "didactic hours the board sent to committee on July 17.",
        "changed": [
            ("<b>Didactic hours.</b> The recommendation sets one standard of 80 hours for both "
             "permits, with minimum hours in nine content areas, where the published text sets "
             "40. Certifying clinicians complete 8.",
             "history/recommendation.html", "The committee recommendation"),
            ("<b>Practicum, facilitator.</b> The recommendation reduces it from 100 hours to "
             "60, staged from well participants onward.",
             "history/recommendation.html", "The committee recommendation"),
            ("<b>Practicum, practitioner.</b> The recommendation reduces it from 120 hours to "
             "70, staged the same way.",
             "history/recommendation.html", "The committee recommendation"),
            ("<b>Hours after the practicum.</b> The published 10 hours of mentoring become 20 "
             "hours of case presentation and consultation, on two cases the student personally "
             "provided.",
             "history/recommendation.html", "The committee recommendation"),
            ("<b>The permit name.</b> \"Practitioner\" becomes \"Licensed Provider\".",
             "history/recommendation.html", "The committee recommendation"),
            ("<b>The transition pathway.</b> Applicants who complete their didactic "
             "requirements by December 31, 2027 may satisfy a reduced practicum of 40 contact "
             "hours, or an approved out-of-state practicum.",
             "history/recommendation.html", "The committee recommendation"),
        ],
        "attached": ["summary-recommended-rules"],
        "deeper": [("history/recommendation.html",
                    "The recommended figures beside the published text")],
    },
    {
        "id": "e-2026-07-23",
        "date": "2026-07-23",
        "kind": "document",
        "what": "<b>The department published the proposed rule</b>, 19 pages, and the hearing "
                "was set for August 28. This is the first version with final section numbering, "
                "7.35.3.1 through .28.",
        "changed": [
            ("<b>Practicum hours.</b> Published unchanged at 100 hours for facilitators and 120 "
             "for practitioners, six days after the board voted to send them to committee.",
             "rule.html#s19", "7.35.3.19"),
            ("<b>The shared didactic module.</b> Raised from 25 hours to 30, adding "
             "trauma-informed care, dosing, and non-ordinary states of consciousness.",
             "rule.html#s18", "7.35.3.18"),
            ("<b>Both practicum waiver deadlines.</b> Written as December 31, 2027 at "
             "7.35.3.10 (D)(1) and 7.35.3.19 (G), where the July 9 draft carried December 31, "
             "2026 and June 30, 2027.",
             "rule.html#s10", "7.35.3.10 (D)"),
            ("<b>Certifying-clinician exam pathways.</b> The three ways to meet the in-person "
             "requirement, read into the record on July 17, appear in the published text.",
             "history/cs-number.html#update", "The controlled-substance number"),
            ("<b>When the practicum may begin.</b> New in the published text: it may not begin "
             "until half the didactic requirements and all the simulated-patient requirements "
             "are complete.",
             "rule.html#s19", "7.35.3.19 (A)"),
            ("<b>The healing-center staffing ratio.</b> New in the published text: a student "
             "registered with a certified educational program who has completed at least 50 "
             "practicum hours counts as qualified.",
             "rule.html#s20", "7.35.3.20"),
        ],
        "attached": ["rules-draft-2026-07-23-published"],
        "deeper": [("rule.html", "All twenty-eight sections, verbatim and annotated"),
                   ("history/changes.html", "What changed, provision by provision")],
    },
    {
        "id": "e-2026-07-17-pm",
        "date": "2026-07-17",
        "part": "Afternoon",
        "kind": "meeting",
        "what": "<b>The Training and Education Committee took up the hours the board had "
                "deferred that morning.</b> Dr. Anne Metz, a clinical facilitator who has "
                "worked in the Oregon and Colorado programs, presented four recommendations: "
                "retitle \"practitioner,\" a single 84-hour didactic standard, a four-step "
                "scaffolded practicum of roughly 62 to 72 hours, and consultation sign-off tied "
                "to two presented cases.",
        "changed": [
            ("<b>The deferred hours.</b> The committee took them up the same day the board sent "
             "them, and its recommendation reached the department on July 27.",
             "history/recommendation.html", "The committee recommendation"),
            ("<b>Dr. Anne Metz's figures.</b> In the submission the 84 didactic hours became "
             "80, the 62 to 72 practicum hours became 60 and 70, and the 20 to 30 consultation "
             "hours became 20.",
             "history/recommendation.html", "The committee recommendation"),
        ],
        "said": {
            "basis": "The committee transcript carries no speaker labels. The names below are "
                     "fixed by the surrounding text, not by a label.",
            "lines": [
                "Denali Wilson asked that substance use disorder, end-of-life, suicidality, and "
                "PTSD be added as didactic requirements, and raised whether students could "
                "count toward the staffing ratio.",
                "Chris Caldwell argued for 19 or more live end-of-life instruction hours, and "
                "Larry Leeman supported roughly 10 to 15 in the core curriculum.",
                "Several participants asked for a legacy practitioner pathway.",
                "Dominic Zurlo told the committee the department \"really need[s] them sooner "
                "rather than later,\" with no deadline given.",
            ],
        },
        "attached": ["nmmpab-2026-07-17-committee-transcript", "metz-recommendations-2026-07-17",
                     "metz-onepager-2026-07-17", "metz-slides-2026-07-17"],
        "deeper": [("history/training-hours-record.html#july17",
                    "The July 17 committee session in full, with benchmarks and cost")],
    },
    {
        "id": "e-2026-07-17-am",
        "date": "2026-07-17",
        "part": "Morning",
        "kind": "meeting",
        "what": "<b>The Advisory Board voted 7-0</b> to send the practicum and didactic hours, "
                "with the definitions, to the Training and Education Committee.",
        "changed": [
            ("<b>Practicum and didactic hours.</b> Sent to the Training and Education Committee "
             "by a 7-0 vote, with the definitions.",
             "history/recommendation.html", "The committee recommendation"),
            ("<b>The certifying-clinician controlled-substance number.</b> Kept in the rule the "
             "department puts forward, after the department took the earlier concerns to the "
             "Secretary of Health and its attorneys. The board did not vote to remove it.",
             "history/cs-number.html#update", "The controlled-substance number"),
            ("<b>Certifying-clinician exam language.</b> The department read in revised "
             "language with three ways to meet the in-person requirement.",
             "history/cs-number.html#update", "The controlled-substance number"),
            ("<b>A question to the department.</b> The board asked how many New Mexico "
             "providers hold prescriptive authority without the state controlled-substance "
             "number.",
             "history/cs-number.html", "The controlled-substance number"),
        ],
        "said": {
            "basis": "The board transcript carries no speaker labels. The names below are fixed "
                     "by the surrounding text, not by a label.",
            "lines": [
                "Dominic Zurlo said that after taking the earlier concerns to the Secretary of "
                "Health and the department's attorneys, the certifying-clinician "
                "controlled-substance number stays in the rule the department puts forward.",
                "Chris Peskuski restated his objection that the requirement is an access "
                "bottleneck placing liability on a clinician who is not in the room.",
                "Larry Leeman noted that federal rescheduling to Schedule III, which he "
                "considers likely by mid-2027, could reopen the requirement.",
            ],
        },
        "attached": ["nmmpab-2026-07-17-board-transcript"],
        "deeper": [("history/cs-number.html#update",
                    "The controlled-substance number, through July 23, with the verbatim exam "
                    "language")],
    },
    {
        "id": "e-2026-07-16",
        "date": "2026-07-16",
        "kind": "meeting",
        "what": "<b>The End-of-Life Care committee raised specialization</b> as an endorsement "
                "layered on a core permit, with end-of-life care as the worked example.",
        "changed": [
            ("<b>Specialization.</b> Raised as a proposal. Nothing in the published rule "
             "creates one.",
             "history/specialization.html", "Specialized domains"),
        ],
        "attached": ["recording-2026-07-16-eolc"],
        "deeper": [("history/specialization.html",
                    "The proposal, its hour ranges, and who raised what")],
    },
    {
        "id": "e-2026-07-09",
        "date": "2026-07-09",
        "kind": "meeting",
        "what": "<b>The Advisory Board resolved reciprocity</b> without objection, extending "
                "both waiver deadlines to December 31, 2027, and voted to table the practicum "
                "and didactic hours for the committee. The controlled-substance number was sent "
                "back to the department to weigh alternatives.",
        "changed": [
            ("<b>Both practicum waiver deadlines.</b> Extended to December 31, 2027 by vote, "
             "without the draft text being updated that day; it carried December 31, 2026 and "
             "June 30, 2027.",
             "rule.html#s10", "7.35.3.10 (D)"),
            ("<b>Practicum and didactic hours.</b> Tabled for the Training and Education "
             "Committee.",
             "history/hours.html", "The training hours"),
            ("<b>The controlled-substance number.</b> Sent back to the department to weigh "
             "alternatives.",
             "history/cs-number.html#record", "The controlled-substance number"),
            ("<b>The role name.</b> \"Diagnostic clinician\" became \"certifying clinician\" "
             "throughout the draft.",
             "history/cs-number.html", "The controlled-substance number"),
            ("<b>Individual training certifications.</b> AED certification was added alongside "
             "BLS and CPR.",
             "rule.html#s9", "7.35.3.9 (E), (F)"),
            ("<b>Outdoor locations.</b> EMT certification was added as a staffing alternative.",
             "rule.html#s11", "7.35.3.11"),
            ("<b>The board's Medicaid seat.</b> Keenan Ryan appeared as the new member.",
             None, None),
        ],
        "attached": ["rules-draft-2026-07-09", "nmmpab-2026-07-09-transcript"],
        "deeper": [("history/cs-number.html#record",
                    "The full July 9 record on the controlled-substance number, by speaker"),
                   ("history/training-hours-record.html#record",
                    "The July 9 record on the hours")],
    },
    {
        "id": "e-2026-06-26",
        "date": "2026-06-26",
        "kind": "meeting",
        "what": "<b>The Advisory Board voted 3-2 to accept the committee recommendation</b> and "
                "submit it to the department, setting aside the controlled-substance number, "
                "the practicum and didactic hours, and the reciprocity timeline.",
        "changed": [
            ("<b>The June 12 committee recommendation.</b> Accepted 3-2 and sent to the "
             "department, with three items set aside.",
             "history/changes.html", "Section by section"),
        ],
        "said": {
            "basis": "The account below comes from a meeting-note summary. No official minutes "
                     "of this meeting is held. The department's recording is in the register; "
                     "its captions carry no speaker labels, and the account has not been "
                     "checked against them.",
            "lines": [
                "Only Larry Leeman's \"reluctant yes\" is named on the record. The two votes "
                "against are not.",
            ],
        },
        "attached": ["recording-2026-06-26-board"],
        "absent": ["gap-minutes"],
    },
    {
        "id": "e-2026-06-25",
        "date": "2026-06-25",
        "kind": "document",
        "what": "<b>The department presented a rules-style draft</b> of the training subject to "
                "the Training and Education Committee. The July 9 board-meeting draft "
                "superseded it two weeks later.",
        "changed": [
            ("<b>The module test-out.</b> Introduced here, and kept by every later draft. The "
             "June 12 recommendation did not contain it.",
             "rule.html#s17", "7.35.3.17 (B)"),
            ("<b>Reciprocity.</b> The first reciprocity provision appears here. The June 12 "
             "recommendation did not contain one.",
             "rule.html#s10", "7.35.3.10"),
        ],
        "attached": ["rules-draft-2026-06-25", "recording-2026-06-25-committee"],
    },
    {
        "id": "e-2026-06-12",
        "date": "2026-06-12",
        "kind": "document",
        "what": "<b>The Training and Education Committee issued its recommendation</b>, the "
                "origin document of this rulemaking: permit qualifications by role, curriculum "
                "modules, the 100 and 120 practicum hours with 20 supervisory hours, mentoring, "
                "record-keeping, and continuing education.",
        "changed": [
            ("<b>The 100 and 120 practicum hours, with 20 supervisory hours.</b> They originate "
             "in this document, and they stand in the published text.",
             "rule.html#s19", "7.35.3.19"),
        ],
        "attached": ["recommendation-2026-06-12", "recording-2026-06-12-committee"],
        "deeper": [("history/changes.html",
                    "This recommendation against the department drafts, provision by provision")],
    },
    {
        "id": "e-2026-05-22",
        "date": "2026-05-22",
        "kind": "meeting",
        "what": "<b>The Training and Education Committee met</b>, the last of the five meetings "
                "that developed the recommendation it issued on June 12.",
        "attached": ["recording-2026-05-22-committee"],
        "absent": ["gap-may22"],
    },
    {
        "id": "e-2026-05-08",
        "date": "2026-05-08",
        "kind": "meeting",
        "what": "<b>The Training and Education Committee met jointly with the End-of-Life Care "
                "committee</b>, developing the recommendation it issued on June 12.",
    },
    {
        "id": "e-2026-04-10",
        "date": "2026-04-10",
        "kind": "meeting",
        "what": "<b>The Training and Education Committee met</b>, developing the recommendation "
                "it issued on June 12.",
    },
    {
        "id": "e-2026-03-06",
        "date": "2026-03-06",
        "kind": "meeting",
        "what": "<b>The Training and Education Committee met</b>, developing the recommendation "
                "it issued on June 12.",
    },
    {
        "id": "e-2026-01-23",
        "date": "2026-01-23",
        "kind": "meeting",
        "what": "<b>The Training and Education Committee met</b>, the first of the five "
                "meetings that developed the recommendation it issued on June 12.",
    },
    {
        "id": "e-2025-06-20",
        "date": "2025-06-20",
        "kind": "document",
        "what": "<b>The Medical Psilocybin Act took effect</b>, enacted as Senate Bill 219 of "
                "the 2025 regular session, Laws 2025, Chapter 73, compiled as Sections 26-2D-1 through 26-2D-11 NMSA 1978. The Act creates the medical psilocybin program and "
                "the advisory board, sets the two-part patient test, keeps psilocybin in "
                "Schedule I with a carve-out for the program, and delegates the rest to "
                "department rulemaking. It is the authority every rule in this record is "
                "written under.",
        "attached": ["medical-psilocybin-act-sb219-2025"],
    },
]


# The prose that introduces each generated section. Held here so the section and
# the data it introduces cannot drift apart.
CHAIN_NOTE = (
    "Every meeting, publication, filing, and scheduled or anticipated date is one event with "
    "its own address, "
    "so another page can cite the day rather than restate it. Three pages from before this "
    "site's redesign hold deeper accounts, and each is linked from the events it covers. They "
    "keep their earlier design until their content is fully absorbed here."
)
REGISTER_NOTE = (
    "Every document this site holds or cites, what it is, when it landed, and whether it is "
    "current. The date in each row opens the event the document belongs to."
)
GAPS_NOTE = (
    "Named here so the gaps are visible rather than silent, each beside the event it belongs "
    "to."
)
