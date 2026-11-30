#!/usr/bin/env python3
"""Screen and dump a Word document before turning it into a Personio template.

Usage:
    python3 inspect_docx.py --screen file.docx     # STEP 0: data-policy screen, prints counts only
    python3 inspect_docx.py --dump   file.docx     # numbered paragraphs + variable-part candidates

--screen never prints the matched values, only categories and counts, so it can be run
before deciding whether the document may be processed at all. Exit code 3 = signals found.
--dump is for documents that passed the screen.
"""
import os
import re
import sys

from docx import Document
from docx.oxml.ns import qn

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def ptext(p):
    """Paragraph text including runs inside content controls (python-docx's p.text skips them)."""
    out = []
    for el in p._p.iter():
        if el.tag == qn("w:t"):
            out.append(el.text or "")
        elif el.tag == qn("w:tab"):
            out.append("\t")
    return "".join(out)

SIGNALS = {
    "Swiss AHV/social-security number (756.xxxx.xxxx.xx)": r"\b756[.\s]?\d{4}[.\s]?\d{4}[.\s]?\d{2}\b",
    "IBAN": r"\b[A-Z]{2}\d{2}[ ]?(?:[A-Z0-9]{4}[ ]?){3,7}[A-Z0-9]{1,4}\b",
    "e-mail address (check: business or private)": r"[\w.+-]+@[\w-]+\.[\w.]+",
    "phone number": r"(?<!\d)(?:\+|00)\d{2}[\s\d]{8,14}\d|\b0\d{2}[ ]?\d{3}[ ]?\d{2}[ ]?\d{2}\b",
    "full date (possible birth/employment date)": r"\b\d{1,2}\.\d{1,2}\.(?:19|20)\d{2}\b",
    "monetary amount (possible salary/bank data)": r"\b(?:CHF|EUR|PLN|Fr\.)\s?\d[\d'’.,]*\b|\b\d[\d'’.,]*\s?(?:CHF|EUR|PLN)\b",
    "Swiss postcode + city (possible address)": r"\b[1-9]\d{3}\s+[A-ZÄÖÜ][a-zäöüé-]+",
    "street + house number (possible address)": r"\b[A-ZÄÖÜ][a-zäöüß-]+(?:strasse|gasse|weg|platz|str\.)\s+\d+[a-z]?\b",
    "health/medical wording": r"\b(?:Diagnose|Krankheit|Arztzeugnis|Krankmeldung|Unfall|Schwangerschaft|Therapie|Medikament)\w*\b",
    "credential wording": r"\b(?:password|passwort|kennwort|api[_ -]?key|secret|token|private key)\b",
    "name after salutation (Herr/Frau + Name)": r"\b(?:Herrn?|Frau|Mr\.?|Ms\.?|Mrs\.?)\s+[A-ZÄÖÜ][a-zäöüé]+(?:\s+[A-ZÄÖÜ][a-zäöüé]+)?",
}
CANDIDATES = {
    "date": r"\b\d{1,2}\.\s?(?:\d{1,2}|[A-Za-zäöü]{3,9})\.?\s?(?:19|20)\d{2}\b",
    "amount": r"\b(?:CHF|EUR|PLN)\s?\d[\d'’.,]*\b",
    "e-mail": r"[\w.+-]+@[\w-]+\.[\w.]+",
    "salutation+name": r"\b(?:Herrn?|Frau|Mr\.?|Ms\.?|Mrs\.?|Dear)\s+[A-ZÄÖÜ][a-zäöüé]+(?:\s+[A-ZÄÖÜ][a-zäöüé]+)?",
    "gendered pronoun/title": r"\b(?:er|sie|ihm|ihr|ihn|seine[mnrs]?|ihre[mnrs]?|he|she|his|her|him)\b",
    "already a placeholder": r"\{\{.*?\}\}|\[\[|\|\|.*?\|\||@@.*?@@",
}


def iter_paras(doc):
    def from_container(container, label):
        for i, p in enumerate(container.paragraphs):
            yield label, i, p
        for ti, t in enumerate(container.tables):
            for ri, row in enumerate(t.rows):
                seen = set()
                for ci, cell in enumerate(row.cells):
                    if id(cell._tc) in seen:
                        continue
                    seen.add(id(cell._tc))
                    yield from from_container(cell, "%s/table%d.r%dc%d" % (label, ti, ri, ci))

    yield from from_container(doc, "body")
    for si, s in enumerate(doc.sections):
        for kind, part in (("header", s.header), ("footer", s.footer),
                           ("first_header", s.first_page_header), ("first_footer", s.first_page_footer)):
            if part is not None and not part.is_linked_to_previous:
                yield from from_container(part, "s%d.%s" % (si, kind))


def screen(path):
    # read the raw XML of body, headers and footers so text in content controls,
    # text boxes and block-level controls is screened too
    from validate_template import load_parts, collect_paragraphs
    _, _, parts = load_parts(path)
    text = "\n".join(p["text"] for p in collect_paragraphs(parts))
    doc = Document(path)
    found = []
    for label, pat in SIGNALS.items():
        n = len(re.findall(pat, text, flags=re.I if "wording" in label else 0))
        if n:
            found.append((label, n))
    print("SCREEN RESULT for", path)
    print("paragraphs:", sum(1 for _ in iter_paras(doc)), "| characters:", len(text))
    if not found:
        print("No automatic signals for personal/confidential data. Still read the document type: "
              "health or salary documents are not permitted even without these patterns.")
        return 0
    for label, n in found:
        print("  signal: %-55s x%d" % (label, n))
    print("These are signals, not verdicts. Judge each: a placeholder-style or fictional sample value is fine, "
          "a real person/company-linked value is not (see SKILL.md, Step 1).")
    return 3


def dump(path):
    doc = Document(path)
    print("DUMP of", path)
    for label, i, p in iter_paras(doc):
        t = ptext(p)
        runs = len(p.runs)
        style = p.style.name if p.style is not None else "-"
        tag = "" if t.strip() else "  (empty)"
        print("[%s #%d | %s | %d run%s]%s %s" % (label, i, style, runs, "" if runs == 1 else "s", tag, t))
    ctrls = []
    for sdt in doc.element.body.iter(qn("w:sdt")):
        pr = sdt.find(qn("w:sdtPr"))
        alias = pr.find(qn("w:alias")) if pr is not None else None
        kind = next((k for k in ("dropDownList", "comboBox", "date", "text", "richText") if pr is not None and pr.find(qn("w:" + k)) is not None), "other")
        cur = "".join((t.text or "") for t in sdt.iter(qn("w:t")))
        ctrls.append("%s '%s' = %r" % (kind, alias.get(qn("w:val")) if alias is not None else "?", cur[:40]))
    if ctrls:
        print("\nCONTENT CONTROLS (dropdowns freeze at their current value in Personio documents!)")
        for c in ctrls:
            print("  " + c)
    print("\nVARIABLE-PART CANDIDATES (heuristic, check each by hand)")
    for label, pat in CANDIDATES.items():
        hits = []
        for _, _, p in iter_paras(doc):
            hits += [m if isinstance(m, str) else m for m in re.findall(pat, ptext(p))]
        uniq = sorted(set(hits))
        if uniq:
            print("  %-22s %s" % (label, "; ".join(uniq[:12]) + (" ..." if len(uniq) > 12 else "")))


def main():
    if len(sys.argv) != 3 or sys.argv[1] not in ("--screen", "--dump"):
        print(__doc__)
        sys.exit(2)
    sys.exit(screen(sys.argv[2]) if sys.argv[1] == "--screen" else dump(sys.argv[2]) or 0)


if __name__ == "__main__":
    main()
