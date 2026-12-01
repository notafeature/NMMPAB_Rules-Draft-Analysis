"""Part 7.35.3 data for tools/sync-pathways.py. Executed into that tool's namespace by
tools/partlib.py; the tool holds the code, this file holds what is true of the Part."""

# The adopted rule and the adopted amendment to 7.35.2 NMAC, cited by page.
# Every step's citation is built from one of these.
J7 = "/documents/rules-7.35.3-adopted-2026-12-08-approved.pdf#page="
J72 = "/documents/rules-7.35.2-amendments-adopted-2026-12-08-approved.pdf#page="


def L(text, href):
    """A citation link, opening the source in a new tab."""
    return f'<a href="{href}" target="_blank">{text}</a>'


def R(cite, page):
    """A citation to the adopted 7.35.3 NMAC: subsection and PDF page."""
    return L(f"7.35.3.{cite}, p. {page}", J7 + str(page))


# ---------------------------------------------------------------------------
# The four routes. A step's keys:
#
#   t      the requirement, as the reader meets it
#   s      set | open: set is what the adopted rule requires; open is a point
#          the adopted rule leaves silent or unclear, with the question for the
#          department stated in `why`
#   flag   the word on the status pill, on open steps only
#   why    what the adopted text does and does not say about the step
#   src    the citation, built with R() or L(): subsection and adopted PDF page
#   model  1 where the step states hours the working model on hours.html exists
#          to move
#
# `dot` is a per-permit colour the page has never rendered. It is kept because
# it is data the page carried, not because anything reads it.
# ---------------------------------------------------------------------------

# Steps the practitioner and facilitator routes share, word for word.
TRAININGS = {"t": "Hold current <b>basic life support</b>, or <b>CPR and AED</b> certification, or "
                  "New Mexico <b>emergency medical technician</b> licensure, and <b>HIPAA</b> "
                  "certification completed within the preceding two years.",
             "s": "set",
             "src": R("18 (E)", 13)}
ATTEST = {"t": "<b>Attest</b>, in the application, that you are not registered in any jurisdiction "
               "as a sex offender and that you are aware of the legal status of psilocybin and the "
               "potential consequences of utilizing it as part of your practice.",
          "s": "set",
          "src": R("9 (C)(5)(c) and (d)", 4)}
NM_MODULE = {"t": "Complete the <b>New Mexico module</b>: the Medical Psilocybin Act, an overview of "
                  "psilocybin in a medical and therapeutic model in New Mexico, and a competency "
                  "evaluation. Every practitioner and facilitator completes it before applying, "
                  "those certified by reciprocity included.",
             "s": "set",
             "why": "The rule sets no hours for this module. It is the one module a student cannot "
                    "test out of: an educational program must offer an evaluation-only option for "
                    "every other module, at no more than one fourth of its price.",
             "src": R("18 (A)", 12) + " &middot; " + R("17 (B)", 11)}
APPLY = {"t": "<b>Apply</b> through the department&rsquo;s electronic system. The department decides a "
              "completed application within <b>30 calendar days</b>, and certification runs "
              "<b>two years</b> from the date of notice.",
         "s": "set",
         "why": "A denied applicant may re-apply within six months; after a second denial, not for "
                "six months. A denial may be appealed. The rule sets no application or "
                "certification fee.",
         "src": R("9 (A)", 3)}
MENTOR = {"t": "Mentoring: <b>10 hours</b> from your educational program after graduation and after "
               "the practicum, at no added charge, usable for 12 months.",
          "s": "set",
          "src": R("17 (A)", 11)}
RENEW = {"t": "<b>Renew</b> every two years, filing no more than 60 and no less than 30 calendar days "
              "before expiry. Continuing education: <b>20 hours every two years</b> specific to "
              "psychedelic therapy and practice, and keep life support or EMT credentials current.",
         "s": "set",
         "src": R("9 (B)", 3) + " &middot; " + R("18 (F)", 13)}

PERMITS = {
    "recip": {
        "name": "Reciprocity",
        "dot": "#5A4A88",
        "steps": [
            {"t": "Trained outside New Mexico. Your program qualifies if it is a government-approved "
                  "psilocybin program from another jurisdiction, Oregon and Colorado programs "
                  "approved as of December 31, 2027 included, a program developed with a higher "
                  "education institution or a government-approved psychedelic research study, or a "
                  "program already on the department&rsquo;s list. Show that the curriculum is "
                  "equivalent to New Mexico&rsquo;s didactic requirements.",
             "s": "set",
             "why": "From January 1, 2028 the first two kinds also need a third-party evaluation of "
                    "the curriculum demonstrating equivalency. A program enters the department list "
                    "when an applicant is approved on it, and stays two years.",
             "src": R("10 (A)", 4) + " &middot; " + R("10 (B)(2)", 5)},
            {"t": "Submit everything a practitioner or facilitator submits under 7.35.3.9: for a "
                  "practitioner, the professional license; for either, the trainings and the "
                  "attestations.",
             "s": "set",
             "src": R("10 (B)(1)", 5) + " &middot; " + R("9 (C) to (E)", 3)},
            {"t": "Complete the <b>New Mexico module</b>.",
             "s": "set",
             "src": R("10 (B)(3)", 5) + " &middot; " + R("18 (A)", 12)},
            {"t": "If the department receives your application by <b>December 31, 2027</b>, show at "
                  "least <b>40 hours of contact time</b>, with at least two separate individual "
                  "sessions and one group session for preparation, administration, and integration, "
                  "in place of the full practicum.",
             "s": "set",
             "why": "After that date the full practicum applies unless the department waives, "
                    "suspends, or reduces it, which it may do for applicants trained by other "
                    "government-approved programs.",
             "src": R("10 (D)", 5) + " &middot; " + R("19 (G)", 14)},
            {"t": "The department decides the application; certification runs <b>two years</b>. "
                  "A denial may be appealed.",
             "s": "set",
             "src": R("10 (C)", 5)},
        ],
    },
    "prac": {
        "name": "Practitioner",
        "dot": "#5A4A88",
        "steps": [
            {"t": "Hold a current New Mexico license <b>to practice therapy, counseling, or "
                  "behavioral services</b>. The rule names eleven: licensed therapist, licensed "
                  "professional clinical counselor, licensed mental health counselor, licensed "
                  "alcohol and drug abuse counselor, licensed independent social worker, licensed "
                  "clinical social worker, licensed master social worker, licensed psychologist, "
                  "psychiatrist, psychiatric nurse practitioner, and advanced practice nurse "
                  "practitioner with certification to conduct psychotherapy.",
             "s": "set",
             "src": R("9 (D)(1)(a)", 4)},
            {"t": "If your license is not on that list, submit a <b>letter from your licensing "
                  "body</b> indicating that the utilization of medical psilocybin is within your "
                  "professional scope of practice.",
             "s": "open", "flag": "Ask the department",
             "why": "The rule does not say whether a license offered with the letter must also "
                    "authorize therapy, counseling, or behavioral services, as the opening words of "
                    "Paragraph (1) require. The question for the department is whether the letter "
                    "is enough on its own.",
             "src": R("9 (D)(1)(b)", 4)},
            TRAININGS,
            NM_MODULE,
            {"t": "The <b>therapy module</b>: at least 65 didactic hours, at least one third in "
                  "person, and 10 hours of simulated patient experience, at least five in person; "
                  "then a 5-hour module on psychedelic and psilocybin therapeutic approaches, "
                  "including how to supervise and work as part of a care team.",
             "s": "set",
             "why": "The department may waive, suspend, or reduce the didactic hours and topics.",
             "src": R("18 (B)", 12) + " &middot; " + R("18 (D)", 13) + " &middot; "
                    + R("18 (G)", 13),
             "model": 1},
            {"t": "The <b>practicum</b>: at least <b>120 hours</b> at a healing center or other "
                  "approved location, begun after half the didactic hours and all the simulated "
                  "patient hours, with at least 80 hours of administration day sessions and 20 of "
                  "preparation and integration sessions, and two case presentations with a passing "
                  "grade.",
             "s": "set",
             "why": "An applicant who applies and finishes the didactic requirements by December 31, "
                    "2027, from a program certified or listed by then, shows at least 40 hours of "
                    "contact time in its place.",
             "src": R("19 (A) to (C)", 13) + " &middot; " + R("19 (E)", 14) + " &middot; "
                    + R("19 (H)", 14),
             "model": 1},
            {"t": "At least <b>20 hours supervising facilitators</b> during in-person administration "
                  "day sessions, with at least two patients in individual sessions and one group "
                  "of four or more.",
             "s": "set",
             "src": R("19 (D)", 14)},
            ATTEST,
            {"t": "Submit the practitioner items: the license, the trainings, and a completed W-9.",
             "s": "set",
             "src": R("9 (D)", 4)},
            APPLY,
            MENTOR,
            {"t": "Once certified, you certify your own patients. Before certifying, use the "
                  "department&rsquo;s most current <b>screening tool</b>; refer a patient with any "
                  "listed condition, treatment, device, or history to a medical provider with the "
                  "appropriate scope of practice, and do not certify unless you determine, after "
                  "consultation with that provider, that the patient is medically appropriate.",
             "s": "set",
             "why": "The tool lists seventeen items, among them cardiovascular disease, seizure "
                    "disorder, hypertension, psychosis or risk of psychosis, medication "
                    "contraindications, and history of suicide attempt. You also attest to a "
                    "referral where the patient has not seen a medical provider within 12 months.",
             "src": R("8 (B)(7)", 2) + " &middot; " + R("8 (F)", 2)},
            RENEW,
        ],
    },
    "fac": {
        "name": "Facilitator",
        "dot": "#3E8E6E",
        "steps": [
            {"t": "<b>No professional license required.</b> A facilitator works under the direct "
                  "supervision of a practitioner, giving peer support to patients and logistical "
                  "and administrative support, and performs no patient care beyond that unless "
                  "another license the facilitator holds permits it.",
             "s": "set",
             "src": R("9 (E)", 4) + " &middot; " + R("13 (A)", 8)},
            TRAININGS,
            NM_MODULE,
            {"t": "The <b>therapy module</b>: at least 65 didactic hours, at least one third in "
                  "person, and 10 hours of simulated patient experience, at least five in person; "
                  "then a 5-hour facilitator module covering peer facilitation ethics, working as "
                  "part of a care team, and being present with a patient.",
             "s": "set",
             "why": "The department may waive, suspend, or reduce the didactic hours and topics.",
             "src": R("18 (B)", 12) + " &middot; " + R("18 (C)", 13) + " &middot; "
                    + R("18 (G)", 13),
             "model": 1},
            {"t": "The <b>practicum</b>: at least <b>100 hours</b> at a healing center or other "
                  "approved location, begun after half the didactic hours and all the simulated "
                  "patient hours, with at least 80 hours of administration day sessions and 20 of "
                  "preparation and integration sessions, and two case presentations with a passing "
                  "grade.",
             "s": "set",
             "why": "Past 50 practicum hours, a student registered with a certified educational "
                    "program counts as a facilitator in staffing, billing included. An applicant who "
                    "applies and finishes the didactic requirements by December 31, 2027, from a "
                    "program certified or listed by then, shows at least 40 hours of contact time in "
                    "place of the full practicum.",
             "src": R("19 (A) to (C)", 13) + " &middot; " + R("20 (H)(5)", 15) + " &middot; "
                    + R("19 (H)", 14),
             "model": 1},
            ATTEST,
            {"t": "Submit the facilitator items: the trainings, and a W-9 as applicable.",
             "s": "set",
             "src": R("9 (E)", 4)},
            APPLY,
            MENTOR,
            RENEW,
        ],
    },
    "hc": {
        "name": "Healing Center",
        "dot": "#1F7A5A",
        "steps": [
            {"t": "<b>No license, training, or examination is required of the applicant.</b> "
                  "&ldquo;Person&rdquo; is defined to include a natural person as well as a "
                  "corporation, partnership, or limited liability company, so an individual may hold "
                  "the certification. The center is certified; the people who work in it are "
                  "certified separately.",
             "s": "set",
             "src": R("11 (A)", 5) + " &middot; "
                    + L("7.35.2.7 (P)(5), p. 3", J72 + "3")},
            {"t": "<b>Stand up the business.</b> Register with the New Mexico secretary of state and "
                  "with taxation and revenue, and obtain any business licenses your city or county "
                  "requires.",
             "s": "set",
             "src": R("11 (A)(4) to (6)", 6)},
            {"t": "<b>Secure the premises.</b> A certificate of occupancy for each New Mexico "
                  "location, and an attestation that you are aware of the legal risks concerning the "
                  "property.",
             "s": "set",
             "why": "The application asks for no proof of ownership and no statement from the "
                    "property owner.",
             "src": R("11 (A)(7)", 6) + " &middot; " + R("11 (A)(22)(b)", 6)},
            {"t": "<b>Make the location safe and reachable.</b> Proof of compliance with disability "
                  "access law, proof of a working communication device that reliably reaches "
                  "emergency medical services, a plan for secured storage of the psilocybin, and a "
                  "plan for wastage of what is not used.",
             "s": "set",
             "src": R("11 (A)(8), (15), (16), (19)", 6)},
            {"t": "<b>Write the operating plans.</b> Record retention keeping patient and treatment "
                  "records <b>at least five years</b>; patient confidentiality, which the list asks "
                  "for twice, at items (12) and (17); a safety and emergency response plan covering "
                  "adverse health event response and reporting; complaint and grievance procedures "
                  "available to patients; and transparency and disclosure of fees to patients.",
             "s": "set",
             "src": R("11 (A)(11) to (14), (17), (18)", 6)},
            {"t": "<b>If sessions will happen outdoors</b>, add a detailed description of the outdoor "
                  "area identifying safe entrances and exits and verifying it is free of hazards, an "
                  "emergency safety and response plan, and proof that emergency medical services can "
                  "be contacted from the location and can respond to it.",
             "s": "set",
             "why": "Once running, a natural-environment setting 15 minutes or more from emergency "
                    "services needs a first aid kit, an AED, and two people present who are not "
                    "receiving treatment and hold wilderness first aid, wilderness first responder, "
                    "or New Mexico emergency medical technician credentials.",
             "src": R("11 (A)(20)", 6) + " &middot; " + R("20 (K)", 15)},
            {"t": "<b>Name everyone.</b> An organizational chart of governance and operations, a list "
                  "of all owners or board members with contact information, the primary program "
                  "contact, a list of all other employees by legal name, and the contact details of "
                  "any affiliated practitioners or facilitators.",
             "s": "set",
             "src": R("11 (A)(2), (3), (9), (10), (21)", 6)},
            {"t": "<b>Sign the affirmations.</b> Consent to publication of the center&rsquo;s contact "
                  "information if certified, the property attestation, an affirmation that everything "
                  "submitted is true and accurate, an attestation that no person associated with the "
                  "applicant is registered as a sex offender in any jurisdiction, and the authorized "
                  "representative&rsquo;s signature and date.",
             "s": "set",
             "src": R("11 (A)(22), (23)", 6)},
            {"t": "<b>Submit and wait.</b> The application goes through the department&rsquo;s "
                  "electronic system. The rule sets no application or certification fee. "
                  "Certification takes effect the day the department issues it and runs "
                  "<b>two years</b>.",
             "s": "set",
             "why": "If the application is denied the department gives notice within 30 calendar "
                    "days; the applicant may re-apply within six months, and after a second denial "
                    "not for six months. A denial may be appealed.",
             "src": R("11 (D)", 7)},
            {"t": "<b>Staff every session.</b> An individual session needs at least one practitioner "
                  "and one more practitioner or facilitator. A group session needs at least one "
                  "practitioner for every nine patients and one more practitioner, facilitator, or "
                  "qualified student for every three.",
             "s": "set",
             "why": "Being present means at least one certified individual stays in proximity to the "
                    "patients and the others are in the building, where they can be called into the "
                    "room. The department may waive or adjust the ratio where it presents a barrier "
                    "for patients and safety concerns are otherwise alleviated.",
             "src": R("20 (H)(5)", 15)},
            {"t": "<b>Then the operating duties</b>, in 7.35.3.20 rather than the application section: "
                  "a list of qualified patients and a daily log, no firearms or other weapons on the "
                  "premises by anyone who enters, consumption only on the premises, limits on who may "
                  "be present, the certification displayed publicly, specified information given to "
                  "patients, the safety plan maintained and given to everyone who uses the location, "
                  "locked storage, adverse health event reports within two calendar days, and record "
                  "access for the department.",
             "s": "set",
             "src": R("20", 14) + " &middot; " + L("pp. 15 to 16", J7 + "15")},
            {"t": "<b>Renew every two years</b>, filing the renewal packet no more than 60 and no "
                  "less than 30 calendar days before the certification expires.",
             "s": "set",
             "src": R("11 (C)", 7)},
            {"t": "<b>One ownership rule.</b> A certificant, or a person who owns part of one, may "
                  "not hold an ownership interest in a permittee, which means a psilocybin producer "
                  "or a testing laboratory.",
             "s": "open", "flag": "Ask the department",
             "why": "The rule does not say whether a practitioner or facilitator may own a healing "
                    "center, or whether a practitioner may certify a patient into a center the "
                    "practitioner holds an interest in. Both are questions for the department.",
             "src": R("23", 16)},
        ],
    },
}

# ---------------------------------------------------------------------------
# The starting licenses, in the order the picker offers them. `elig` is the
# band on eligibility.html whose rows this profile summarizes. Routes are
# listed in the order they are shown, and the first route that is not a dead
# end is the one whose steps open. The ids are addresses other pages link to
# (pathways.html#start=<id>); they are kept when a title changes.
# ---------------------------------------------------------------------------

HC_LINE = ("Open. No license is required of the applicant, and holding one adds nothing to this "
           "application.")
LETTER = ("A license not on the list at 7.35.3.9 (D)(1)(a) may be offered with a letter from the "
          "licensing body that the utilization of medical psilocybin is within its scope of "
          "practice, 7.35.3.9 (D)(1)(b).")

STARTS = [
    {"elig": "band-community", "id": "none", "title": "No health license",
     "ex": "Community, peer, lived experience, chaplain, hospice, spiritual care, end-of-life doula "
           "(death doula), traditional healer.",
     "routes": [
         {"permit": "prac", "state": "nopath",
          "line": "Needs a New Mexico professional license, 7.35.3.9 (D)(1)."},
         {"permit": "fac", "state": "open",
          "line": "No professional license required. An end-of-life doula enters here, on the same "
                  "terms as any other applicant. The rule gives a doula no certification of its "
                  "own; any other individual may be present at an administration session on each "
                  "patient's prior written consent, 7.35.3.20 (D)."},
         {"permit": "hc", "state": "open",
          "line": "Open to anyone. The rule sets no license, training, or examination for the "
                  "applicant; the center is certified, and the people who work in it are certified "
                  "separately."},
     ]},
    {"elig": "band-behavioral", "id": "therapy", "title": "Therapy or counseling license",
     "ex": "Psychologist, clinical or independent social worker, professional clinical or mental "
           "health counselor, alcohol and drug abuse counselor, psychiatric nurse practitioner.",
     "routes": [
         {"permit": "prac", "state": "open",
          "line": "Direct route for a license named at 7.35.3.9 (D)(1)(a). " + LETTER},
         {"permit": "fac", "state": "open", "line": "Also open. No license is needed for this one."},
         {"permit": "hc", "state": "open", "line": HC_LINE},
     ]},
    {"elig": "band-medical", "id": "diagnose", "title": "Medical or prescribing license",
     "ex": "Physician (MD/DO), psychiatrist, nurse practitioner, physician assistant.",
     "routes": [
         {"permit": "prac", "state": "part",
          "line": "A psychiatrist, a psychiatric nurse practitioner, and an advanced practice nurse "
                  "practitioner certified to conduct psychotherapy are named at 7.35.3.9 (D)(1)(a). "
                  "Another medical license is not. " + LETTER},
         {"permit": "fac", "state": "open", "line": "Also open."},
         {"permit": "hc", "state": "open", "line": HC_LINE},
     ]},
    {"elig": "band-otherhealth", "id": "otherhealth", "title": "Other health license",
     "ex": "Registered nurse, pharmacist, licensed massage therapist. No therapy scope.",
     "routes": [
         {"permit": "prac", "state": "part",
          "line": "Not named at 7.35.3.9 (D)(1)(a). " + LETTER},
         {"permit": "fac", "state": "open", "line": "Direct route."},
         {"permit": "hc", "state": "open", "line": HC_LINE},
     ]},
    {"elig": "endoflife-roles", "id": "palliative", "title": "A specialty rather than a license",
     "ex": "Palliative care specialist, hospice clinician, and anyone whose field of practice is not "
           "itself a New Mexico license.",
     "routes": [
         {"permit": "prac", "state": "part",
          "line": "Set by the license held. A palliative care social worker holding a clinical or "
                  "independent social work license is named at 7.35.3.9 (D)(1)(a); a hospice "
                  "physician is not, and may offer the license with a letter from the licensing "
                  "body, 7.35.3.9 (D)(1)(b)."},
         {"permit": "fac", "state": "open",
          "line": "Open whatever license is held, because this route turns on no license. It is the "
                  "one route the whole palliative care team shares."},
         {"permit": "hc", "state": "open", "line": HC_LINE},
     ]},
    {"elig": "band-outofstate", "id": "elsewhere", "title": "Trained outside New Mexico",
     "ex": "Out-of-state, international, or Tribal, Pueblo, and Nation programs the department "
           "approves.",
     "routes": [
         {"permit": "recip", "state": "recip",
          "line": "Enter by reciprocity, as practitioner or facilitator, 7.35.3.10."},
         {"permit": "hc", "state": "open",
          "line": "Open. No New Mexico license is required of the applicant, but the location must "
                  "be in New Mexico and carry a certificate of occupancy."},
     ]},
]

STATE = {
    "open": {"tag": "open", "cls": "isopen", "lab": "Open"},
    "part": {"tag": "part", "cls": "part", "lab": "Partial"},
    "recip": {"tag": "recip", "cls": "recip", "lab": "By reciprocity"},
    "nopath": {"tag": "nopath", "cls": "nopath", "lab": "No current path"},
}
