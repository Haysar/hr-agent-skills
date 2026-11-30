#!/usr/bin/env python3
"""Validate a .docx/.dotx as a Personio document template.

Usage:
    python3 validate_template.py template.docx [--json] [--inventory]

Checks the placeholder syntax documented by Personio (double curly brackets,
text blocks, gender variables, date formats, signature placeholders) plus the
structural things that commonly make an upload fail. Exit code 1 if errors.

The script never prints document text beyond short snippets of the offending
placeholder, so it is safe to run on documents that were cleared for processing.
"""
import json
import re
import sys
import zipfile
from collections import Counter, defaultdict

from lxml import etree

W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
NS = {"w": W}

# Predefined system placeholders (Personio help center, "Create Document Templates - Placeholders")
SYSTEM = {
    "first_name", "last_name", "preferred_name", "email", "position", "department",
    "team_id", "gender", "status", "employment_type", "hire_date", "probation_period",
    "probation_period_custom", "contract_end_date", "termination_type",
    "termination_reason", "termination_date", "last_working_day", "document_date",
    "full_time_weekly_working_hours", "children", "supervisor", "supervisor_position",
    "office_id", "subcompany", "fix_salary", "hourly_salary", "fte", "last_login",
    "cost_centers", "date_of_birth",
}
DATE_FIELDS = {
    "hire_date", "termination_date", "last_working_day", "contract_end_date",
    "document_date", "probation_period_custom", "date_of_birth", "last_login",
}
DATE_TOKENS = set("djSDlFMmnYy")
BAD_SIG_CHARS = set("\"';`…•") | set("äöüÄÖÜß")
DUMMY_PATTERNS = [
    r"\bMuster(mann|frau)?\b", r"\bMax Mustermann\b", r"\bJohn Doe\b", r"\bJane Doe\b",
    r"\bLorem ipsum\b", r"\bXXX+\b", r"\bTBD\b", r"\bTODO\b",
]


class Report:
    def __init__(self):
        self.errors, self.warnings, self.info = [], [], []

    def err(self, msg):
        self.errors.append(msg)

    def warn(self, msg):
        self.warnings.append(msg)

    def note(self, msg):
        self.info.append(msg)


def snippet(s, n=60):
    s = s.replace("\n", " ")
    return s if len(s) <= n else s[: n - 1] + "…"


def para_text(p):
    out = []
    for el in p.iter():
        tag = etree.QName(el).localname
        if tag == "t":
            out.append(el.text or "")
        elif tag == "tab":
            out.append("\t")
        elif tag == "br":
            out.append("\n")
    return "".join(out)


def load_parts(path):
    z = zipfile.ZipFile(path)
    names = z.namelist()
    parts = {}
    for n in names:
        if re.match(r"word/(document|header\d*|footer\d*)\.xml$", n):
            parts[n] = etree.fromstring(z.read(n))
    return z, names, parts


def collect_paragraphs(parts):
    """Return list of dicts: part kind, text, element, flags."""
    paras = []
    for name, root in parts.items():
        kind = "body" if name.endswith("document.xml") else ("header" if "header" in name else "footer")
        for p in root.iter("{%s}p" % W):
            anc = [etree.QName(a).localname for a in p.iterancestors()]
            paras.append({
                "kind": kind,
                "part": name,
                "text": para_text(p),
                "el": p,
                "in_table": "tc" in anc,
                "in_textbox": "txbxContent" in anc,
            })
    return paras


def mask_braces(text):
    """Replace '|' inside {{ }} so date formats do not look like gender variables."""
    return re.sub(r"\{\{.*?\}\}", lambda m: m.group(0).replace("|", "¦"), text)


def run_spans(p):
    """List of (start, end) char spans for every w:r that carries text in paragraph p."""
    spans, pos = [], 0
    for r in p.iter("{%s}r" % W):
        t = "".join((e.text or "") for e in r.iter("{%s}t" % W))
        if t:
            spans.append((pos, pos + len(t)))
            pos += len(t)
    return spans


def crosses_runs(spans, a, b):
    hit = [i for i, (s, e) in enumerate(spans) if s < b and e > a]
    return len(hit) > 1


def parse_blocks(text, rep):
    """Parse [[Block name[Option: text][Option: text]]] constructs. Returns list of blocks."""
    blocks, i, n = [], 0, len(text)
    while i < n:
        if text.startswith("]]", i):
            rep.err("Stray ']]' without matching '[[' near: %r" % snippet(text[max(0, i - 30): i + 10]))
            i += 2
            continue
        if not text.startswith("[[", i):
            i += 1
            continue
        start = i
        i += 2
        j = i
        while j < n and text[j] not in "[\n" and not text.startswith("]]", j):
            j += 1
        name = text[i:j].strip()
        i = j
        opts, closed, stray = [], False, False
        while i < n:
            if text.startswith("[[", i):
                rep.err("Block '%s': nested '[[' inside a text block." % name)
                i += 2
            elif text[i] == "[":
                k = i + 1
                while k < n and text[k] != "]":
                    if text[k] == "[":
                        rep.err("Block '%s': square bracket inside option text near %r (options must not contain '[')." % (name, snippet(text[i:k + 10])))
                    k += 1
                if k >= n:
                    rep.err("Block '%s': option opened with '[' is never closed." % name)
                    i = n
                    break
                opts.append(text[i + 1:k])
                i = k + 1
            elif text.startswith("]]", i):
                i += 2
                closed = True
                break
            elif text[i] == "]":
                rep.err("Block '%s': stray single ']' near %r" % (name, snippet(text[max(0, i - 30): i + 10])))
                i += 1
            else:
                if not text[i].isspace():
                    stray = True
                i += 1
        if not closed:
            rep.err("Text block '%s' is not closed with ']]'." % (name or snippet(text[start:start + 40])))
        if stray:
            rep.warn("Block '%s': text sits between options (outside any [Option: ...]); it will not belong to any option." % name)
        if not name:
            rep.err("Text block without a name near %r" % snippet(text[start:start + 40]))
        if not opts:
            rep.err("Text block '%s' has no options." % name)
        labels = []
        for o in opts:
            if ":" not in o:
                rep.warn("Block '%s': option %r has no 'Label:' prefix." % (name, snippet(o, 40)))
                labels.append(o.strip())
            else:
                labels.append(o.split(":", 1)[0].strip())
        dup = [l for l, c in Counter(labels).items() if c > 1]
        if dup:
            rep.warn("Block '%s': duplicate option labels: %s" % (name, ", ".join(dup)))
        blocks.append({"name": name, "labels": labels})
    return blocks


def validate(path):
    rep = Report()
    inv = {"predefined": Counter(), "other": Counter(), "blocks": [], "gender_vars": 0,
           "signatures": [], "date_formats": Counter()}

    if not re.search(r"\.(docx|dotx)$", path, re.I):
        rep.err("Personio accepts DOCX/DOTX/ODT/OTT. This tool validates DOCX/DOTX only.")
    try:
        z, names, parts = load_parts(path)
    except Exception as e:  # noqa: BLE001
        rep.err("File could not be opened as a Word document: %s" % e)
        return rep, inv
    if "word/document.xml" not in parts:
        rep.err("word/document.xml missing: not a valid Word file.")
        return rep, inv
    if any(n.endswith("vbaProject.bin") for n in names):
        rep.err("Document contains macros (.docm content). Save as plain .docx.")

    doc_xml = etree.tostring(parts["word/document.xml"]).decode("utf8", "ignore")
    if "<w:ins " in doc_xml or "<w:del " in doc_xml:
        rep.err("Tracked changes present. Accept or reject all changes before uploading.")
    if "word/comments.xml" in names:
        rep.warn("Document contains comments. Remove them before uploading.")
    for pname, proot in parts.items():
        for sdt in proot.iter("{%s}sdt" % W):
            pr = sdt.find("{%s}sdtPr" % W)
            kind = None
            if pr is not None:
                for k in ("dropDownList", "comboBox", "date", "text", "richText", "picture"):
                    if pr.find("{%s}%s" % (W, k)) is not None:
                        kind = k
                        break
                if pr.find("{http://schemas.microsoft.com/office/word/2010/wordml}checkbox") is not None:
                    kind = "checkbox"
            alias_el = pr.find("{%s}alias" % W) if pr is not None else None
            alias = alias_el.get("{%s}val" % W) if alias_el is not None else "?"
            cur = "".join((t.text or "") for t in sdt.iter("{%s}t" % W))
            inner = para_text(sdt)
            if kind in ("dropDownList", "comboBox"):
                rep.err("Dropdown field '%s' (current value %r): Personio freezes it at this value in EVERY generated "
                        "document. Flatten it (templatize.py --flatten-dropdowns) or replace it with a placeholder/text block." % (alias, snippet(cur, 30)))
            elif any(x in inner for x in ("{{", "@@", "||", "[[")):
                rep.warn("Placeholder inside a content control ('%s'). Convert the control to plain text so Personio reads it." % alias)
            else:
                rep.note("Content control '%s' (%s) present; it is not a Personio field and will be printed as is." % (alias, kind or "plain"))
    media = [n for n in names if n.startswith("word/media/")]
    hdr_ftr = [n for n in parts if "header" in n or "footer" in n]
    hf_text = any(para_text(p).strip() for n in hdr_ftr for p in parts[n].iter("{%s}p" % W))
    if media or hf_text or any("drawing" in n for n in names):
        rep.note("Headers/footers/images present (%d image file(s)). Personio's troubleshooting guide lists "
                 "these as possible upload-failure causes. If the upload fails, remove them one at a time to find the culprit." % len(media))
    if doc_xml.count("<w:tbl>") + doc_xml.count("<w:tbl ") > 0:
        rep.note("Document contains table(s). Keep placeholders inside tables on one line (no wrapping).")

    paras = collect_paragraphs(parts)
    body = [p for p in paras if p["kind"] == "body"]

    # ---- {{ }} placeholders ------------------------------------------------
    for pr in paras:
        t = pr["text"]
        if t.count("{{") != t.count("}}"):
            rep.err("Unbalanced '{{' / '}}' in a paragraph near: %r" % snippet(t))
        spans = run_spans(pr["el"])
        for m in re.finditer(r"\{\{(.*?)\}\}", t):
            raw = m.group(1)
            if "{{" in raw:
                rep.err("Nested '{{' inside placeholder: %r" % snippet(m.group(0)))
            name, _, fmt = raw.partition("|")
            if raw != raw.strip() or name != name.strip():
                rep.warn("Whitespace inside braces: %r (use {{name}} without spaces next to the braces)." % snippet(m.group(0)))
            name = name.strip()
            if not name:
                rep.err("Empty placeholder %r" % m.group(0))
                continue
            if name[0].isdigit():
                rep.err("Placeholder %r starts with a number; the template will fail." % snippet(m.group(0)))
            if "&" in name:
                rep.err("Placeholder %r contains '&', which Personio cannot process (renders empty)." % snippet(m.group(0)))
            if any(c in name for c in "\"';`"):
                rep.err("Placeholder %r contains an incompatible character (quote, semicolon, backtick)." % snippet(m.group(0)))
            low = name.lower().replace(" ", "_")
            if name in SYSTEM:
                inv["predefined"][name] += 1
            else:
                inv["other"][name] += 1
                if low in SYSTEM:
                    rep.warn("Placeholder %r looks like predefined '%s' but spelling/case differs. Predefined names are lowercase with underscores." % (name, low))
            if "|" in raw:
                inv["date_formats"][fmt] += 1
                bad = sorted({c for c in fmt if c.isalpha() and c not in DATE_TOKENS})
                if bad:
                    rep.warn("Date format %r uses letters outside Personio's documented tokens (%s): %s"
                             % (fmt, "d j S D l F M m n Y y", "".join(bad)))
                if name in SYSTEM and name not in DATE_FIELDS:
                    rep.warn("Format %r on non-date attribute '%s' has no documented effect." % (fmt, name))
            if pr["kind"] != "body" and name in ("document_date",):
                pass
            if crosses_runs(spans, m.start(), m.end()):
                rep.warn("Placeholder %r is split across several Word runs (formatting/spell-check artefact). "
                         "Retype it in one go or run templatize.py --normalize." % snippet(m.group(0)))
            if pr["in_textbox"]:
                rep.warn("Placeholder %r is inside a text box; Personio may not read it. Move it into normal text." % snippet(m.group(0)))

    # ---- gender variables --------------------------------------------------
    short_gender = []
    for pr in paras:
        t = mask_braces(pr["text"])
        if t.count("||") % 2:
            rep.err("Odd number of '||' (unclosed gender variable) near: %r" % snippet(pr["text"], 80))
        for m in re.finditer(r"\|\|(.*?)\|\|", t):
            opts = m.group(1).split("|")
            inv["gender_vars"] += 1
            if len(opts) < 2:
                rep.err("Gender variable %r has only one option. Syntax is ||male|female|diverse|undefined||." % snippet(m.group(0)))
            elif len(opts) > 4:
                rep.err("Gender variable %r has %d options; Personio has 4 genders (male, female, diverse, undefined)." % (snippet(m.group(0)), len(opts)))
            elif len(opts) in (2, 3):
                short_gender.append(snippet(m.group(0), 30))

    if short_gender:
        rep.note("%d gender variable(s) give only 2-3 options (e.g. %s). Personio documents 4 "
                 "(male|female|diverse|undefined); what happens for the missing genders is not documented. "
                 "Add all four if diverse/undefined employees may be affected." % (len(short_gender), short_gender[0]))

    # ---- text blocks (whole body, paragraphs joined) -----------------------
    full_body = "\n".join(p["text"] for p in body)
    blocks = parse_blocks(full_body, rep)
    inv["blocks"] = blocks
    names = [b["name"] for b in blocks]
    for nme, c in Counter(names).items():
        if c > 1:
            rep.warn("Text block name '%s' is used %d times." % (nme, c))
    for pr in paras:
        if pr["kind"] != "body" and ("[[" in pr["text"]):
            rep.warn("Text block syntax in a %s. Personio reads blocks in the body only." % pr["kind"])

    # ---- signature placeholders -------------------------------------------
    sigs = []
    for idx, pr in enumerate(paras):
        t = pr["text"]
        if t.count("@@") % 2:
            rep.err("Odd number of '@@' near: %r" % snippet(t))
        for m in re.finditer(r"@@(.*?)@@", t):
            raw = m.group(1)
            base, _, suffix = raw.partition("##")
            sigs.append((base, suffix, pr, idx))
            if pr["kind"] != "body":
                rep.err("Signature placeholder %r is in the %s. It must be in the document body." % (m.group(0), pr["kind"]))
            if not base:
                rep.err("Empty signature designation in %r" % m.group(0))
            if " " in raw or "\t" in raw:
                rep.err("Signature placeholder %r contains a space. Use e.g. @@HRBusinessPartner@@." % m.group(0))
            if base[:1].isdigit():
                rep.err("Signature placeholder %r starts with a number." % m.group(0))
            bad = sorted({c for c in raw if c in BAD_SIG_CHARS or ord(c) > 127})
            if bad:
                rep.err("Signature placeholder %r contains characters Personio rejects: %s (use ae/oe/ue)." % (m.group(0), " ".join(bad)))
            if "##" in raw and suffix not in ("city", "date"):
                rep.err("Signature placeholder %r: suffix must be exactly ##city or ##date (lowercase, one suffix per placeholder)." % m.group(0))
            if pr["in_table"]:
                rep.warn("Signature placeholder %r is inside a table; make sure the cell is wide enough so it does not wrap." % m.group(0))
            spans = run_spans(pr["el"])
            if crosses_runs(spans, m.start(), m.end()):
                rep.warn("Signature placeholder %r is split across Word runs." % m.group(0))
    designations = [b for b, s, _, _ in sigs if s == ""]
    lower = defaultdict(set)
    for b, _, _, _ in sigs:
        lower[b.lower()].add(b)
    for k, v in lower.items():
        if len(v) > 1:
            rep.err("Signature designation used with different capitalisation: %s (it is case-sensitive)." % ", ".join(sorted(v)))
    for b, s, _, _ in sigs:
        if s and b not in designations:
            rep.warn("@@%s##%s@@ has no matching @@%s@@ signature placeholder; without it nobody can sign." % (b, s, b))
    if len(set(designations)) > 25:
        rep.err("More than 25 signature placeholders (Personio limit).")
    inv["signatures"] = sorted(set(designations))
    for b, s, pr, idx in sigs:
        if s == "" and not pr["in_table"] and pr["kind"] == "body":
            blanks = 0
            for nxt in paras[idx + 1:]:
                if nxt["kind"] != "body":
                    break
                if nxt["text"].strip():
                    break
                blanks += 1
            if blanks < 2:
                rep.warn("@@%s@@ is followed by %d blank line(s); Personio recommends at least two so the signature field has room." % (b, blanks))

    # ---- content hygiene ---------------------------------------------------
    alltext = "\n".join(p["text"] for p in paras)
    for pat in DUMMY_PATTERNS:
        for m in set(re.findall(pat, alltext)):
            pass
        hit = re.search(pat, alltext)
        if hit:
            rep.warn("Possible hard-coded sample value left in the template: %r (should it be a placeholder?)." % hit.group(0))
    if "—" in alltext:
        rep.warn("Em dash found (%d x). House style: no em dashes in created content." % alltext.count("—"))
    if "ß" in alltext:
        n = alltext.count("ß")
        rep.warn("'ß' found (%d x). Swiss German writes 'ss' (e.g. 'ausserhalb')." % n)
    if re.search(r"\{\{[^}]*[“”‘’][^}]*\}\}", alltext):
        rep.err("Typographic quotes inside a {{placeholder}}. Use plain text only.")

    return rep, inv


def print_report(path, rep, inv, show_inventory):
    print("Datei:", path)
    for label, items in (("ERRORS", rep.errors), ("WARNINGS", rep.warnings), ("INFO", rep.info)):
        print("\n%s (%d)" % (label, len(items)))
        for m in items:
            print("  - " + m)
    if show_inventory:
        print("\nINVENTORY (what Personio will fill or ask for)")
        print("  predefined (auto-filled):", dict(inv["predefined"]) or "-")
        print("  custom attribute or free placeholder (check names!):", dict(inv["other"]) or "-")
        print("  gender variables:", inv["gender_vars"])
        print("  date formats:", dict(inv["date_formats"]) or "-")
        print("  signature placeholders:", inv["signatures"] or "-")
        for b in inv["blocks"]:
            print("  text block '%s': %s" % (b["name"], " | ".join(b["labels"])))
    print("\nResult:", "FAIL" if rep.errors else "OK", "(%d errors, %d warnings)" % (len(rep.errors), len(rep.warnings)))


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        print(__doc__)
        sys.exit(2)
    rep, inv = validate(args[0])
    if "--json" in sys.argv:
        print(json.dumps({
            "errors": rep.errors, "warnings": rep.warnings, "info": rep.info,
            "inventory": {**inv, "predefined": dict(inv["predefined"]), "other": dict(inv["other"]),
                          "date_formats": dict(inv["date_formats"])},
        }, ensure_ascii=False, indent=2))
    else:
        print_report(args[0], rep, inv, "--inventory" in sys.argv)
    sys.exit(1 if rep.errors else 0)


if __name__ == "__main__":
    main()
