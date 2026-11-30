#!/usr/bin/env python3
"""Turn a cleared Word document into a Personio template by applying an edit spec.

Usage:
    python3 templatize.py input.docx spec.json output.docx [--normalize] [--flatten-dropdowns]

--flatten-dropdowns turns Word dropdown/combo-box content controls into "◻ A  ◻ B" checkbox
text (also via "flatten_dropdowns": true in the spec). Needed for forms: Personio freezes a
dropdown at its preselected value in every generated document.

spec.json:
{
  "ops": [
    {"op": "replace", "find": "Max Mustermann", "with": "{{first_name}} {{last_name}}"},
    {"op": "replace", "find": "\\\\b\\\\d{1,2}\\\\. [A-Z][a-z]+ 20\\\\d\\\\d", "regex": true,
     "with": "{{document_date|j. F Y}}", "expect": 1},
    {"op": "paragraph", "match": "Gute Leistung", "action": "prepend", "text": "[[Rating[Good: "},
    {"op": "paragraph", "match": "Gute Leistung", "action": "append", "text": "]"},
    {"op": "paragraph", "match": "Gute Leistung", "action": "insert_after", "text": "[Poor: ...]"}
  ]
}
 op "replace": text replacement that works across Word runs and keeps the formatting of the
               run where the match starts. Keys: find, with, regex (bool), ignore_case (bool),
               expect (min matches, default 1), optional (bool, allow 0 matches),
               scope ("all" default | "body").
 op "paragraph": paragraph-level edits. action = prepend | append | insert_before |
               insert_after | delete | set_text. "match" is a substring (or regex if "regex": true),
               "occurrence": "first" (default) | "all".
 op "cell": write into a table cell, also when it is empty (forms!). Keys: table, row, col
               (0-based, as shown by inspect_docx.py --dump: body/table0.r3c1 = table 0, row 3,
               col 1), paragraph (default 0), action = set_text (default) | append | prepend, text.
Optional top-level "placeholder_style": {"size": 9, "font": "Open Sans", "clear_shading": true}
gives every run with a {{placeholder}} or gender variable one consistent look (forms!).
Ops run in file order on the current state. Every op reports how often it matched; an op that
matches fewer times than expected makes the script exit with code 1 (silent misses are the
failure mode this is built to prevent). The result is validated at the end.
"""
import copy
import json
import os
import re
import sys

from docx import Document
from docx.oxml.ns import qn

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from inspect_docx import iter_paras  # noqa: E402


def text_runs(p):
    """Runs we may edit: direct w:r children without drawings/fields/breaks-only content."""
    out = []
    for r in p.runs:
        el = r._r
        if el.findall(qn("w:drawing")) or el.findall(qn("w:pict")) or el.findall(qn("w:fldChar")):
            out.append((r, False))
        else:
            out.append((r, True))
    return out


def replace_in_paragraph(p, pattern, repl):
    """Replace all matches of compiled pattern in paragraph p. Returns number of replacements."""
    count = 0
    while True:
        runs = text_runs(p)
        texts = [r.text if ok else "" for r, ok in runs]
        full = "".join(texts)
        # always take the LAST remaining match so earlier offsets stay valid
        matches = list(pattern.finditer(full))
        if not matches:
            return count
        m = matches[-1]
        if m.end() == m.start():
            return count
        # locate runs
        pos, s_i, s_off, e_i, e_off = 0, None, 0, None, 0
        for i, t in enumerate(texts):
            if s_i is None and m.start() < pos + len(t):
                s_i, s_off = i, m.start() - pos
            if m.end() <= pos + len(t) and s_i is not None:
                e_i, e_off = i, m.end() - pos
                break
            pos += len(t)
        if s_i is None or e_i is None:
            return count
        rep = m.expand(repl) if pattern.groups else repl
        if s_i == e_i:
            runs[s_i][0].text = texts[s_i][:s_off] + rep + texts[s_i][e_off:]
        else:
            runs[s_i][0].text = texts[s_i][:s_off] + rep
            for k in range(s_i + 1, e_i):
                if runs[k][1]:
                    runs[k][0].text = ""
            runs[e_i][0].text = texts[e_i][e_off:]
        count += 1
        # guard against infinite loops when the replacement still matches the pattern
        if pattern.search(rep):
            return count


def compile_pattern(op, key):
    raw = op[key]
    pat = raw if op.get("regex") else re.escape(raw)
    return re.compile(pat, re.I if op.get("ignore_case") else 0)


def set_paragraph_text(p, text):
    runs = text_runs(p)
    editable = [r for r, ok in runs if ok]
    if editable:
        editable[0].text = text
        for r in editable[1:]:
            r.text = ""
    else:
        p.add_run(text)


def clone_paragraph(p, text):
    new = copy.deepcopy(p._p)
    for child in list(new):
        if child.tag != qn("w:pPr"):
            new.remove(child)
    first = p._p.find(qn("w:r"))
    r = copy.deepcopy(first) if first is not None else None
    if r is not None:
        for child in list(r):
            if child.tag != qn("w:rPr"):
                r.remove(child)
        new.append(r)
    return new, text


def apply_paragraph_op(p, action, text):
    if action == "prepend":
        runs = [r for r, ok in text_runs(p) if ok]
        if runs:
            runs[0].text = text + runs[0].text
        else:
            p.add_run(text)
    elif action == "append":
        runs = [r for r, ok in text_runs(p) if ok]
        if runs:
            runs[-1].text = runs[-1].text + text
        else:
            p.add_run(text)
    elif action in ("insert_before", "insert_after"):
        new, t = clone_paragraph(p, text)
        if action == "insert_before":
            p._p.addprevious(new)
        else:
            p._p.addnext(new)
        from docx.text.paragraph import Paragraph
        np_ = Paragraph(new, p._parent)
        if np_.runs:
            np_.runs[0].text = t
        else:
            np_.add_run(t)
    elif action == "delete":
        p._p.getparent().remove(p._p)
    elif action == "set_text":
        set_paragraph_text(p, text)
    else:
        raise ValueError("unknown paragraph action: %s" % action)


def apply_cell_text(p, action, text):
    """Write into a (possibly empty) table-cell paragraph. An empty paragraph gets a run that
    inherits the paragraph-mark formatting, so the font matches the rest of the form."""
    runs = [r for r, ok in text_runs(p) if ok]
    if runs and action != "set_text":
        apply_paragraph_op(p, action, text)
        return
    if runs:
        set_paragraph_text(p, text)
        return
    r = p.add_run(text)
    ppr = p._p.find(qn("w:pPr"))
    mark = ppr.find(qn("w:rPr")) if ppr is not None else None
    if mark is not None:
        new_rpr = copy.deepcopy(mark)
        new_rpr.tag = qn("w:rPr")
        old = r._r.find(qn("w:rPr"))
        if old is not None:
            r._r.remove(old)
        r._r.insert(0, new_rpr)


def style_placeholder_runs(doc, style):
    """Give every run holding a {{placeholder}} or ||gender|| variable one consistent look, so
    values filled into a form match the form. style: {"size": 9, "font": "Open Sans",
    "clear_shading": true}. Signature placeholders are left alone."""
    from docx.shared import Pt
    n = 0
    for _, _, p in iter_paras(doc):
        for r, ok in text_runs(p):
            if not ok or not ("{{" in r.text or "||" in r.text):
                continue
            if "size" in style:
                r.font.size = Pt(style["size"])
            if "font" in style:
                r.font.name = style["font"]
            if style.get("clear_shading", True):
                rpr = r._r.find(qn("w:rPr"))
                if rpr is not None:
                    for tag in ("w:shd", "w:highlight"):
                        for el in rpr.findall(qn(tag)):
                            rpr.remove(el)
            n += 1
    return n


def _strip_odd_fonts(run_el):
    """Dropdowns often carry an emoji/symbol font for their arrow glyph; plain text in that font
    renders garbled. Drop such rFonts so the run falls back to the document's normal font."""
    rpr = run_el.find(qn("w:rPr"))
    if rpr is None:
        return
    for rf in rpr.findall(qn("w:rFonts")):
        vals = " ".join(v for v in rf.attrib.values())
        if any(k in vals for k in ("Emoji", "Symbol", "Wingdings", "Webdings", "Dingbat")):
            rpr.remove(rf)


def flatten_dropdowns(doc):
    """Replace Word dropdown/combo-box content controls by a plain checkbox list ("◻ A  ◻ B").
    In a document Personio generates, a dropdown freezes at its preselected value, so every
    employee would get the same (wrong) answer. Returns list of (alias, items)."""
    import re as _re
    done = []
    root_parts = [doc.element.body]
    for s in doc.sections:
        for part in (s.header, s.footer):
            if part is not None and not part.is_linked_to_previous:
                root_parts.append(part._element)
    for root in root_parts:
        for sdt in list(root.iter(qn("w:sdt"))):
            pr = sdt.find(qn("w:sdtPr"))
            if pr is None:
                continue
            lst = pr.find(qn("w:dropDownList"))
            if lst is None:
                lst = pr.find(qn("w:comboBox"))
            if lst is None:
                continue
            items = [li.get(qn("w:displayText")) or li.get(qn("w:value")) for li in lst.findall(qn("w:listItem"))]
            items = [i.replace("\xa0", " ").strip() for i in items if i and not _re.match(r"^(Option|Element|Choose an item)\W?\s*\d*$", i.replace("\xa0", " ").strip(), _re.I)]
            text = "  ".join("◻ " + i for i in items)
            alias = pr.find(qn("w:alias"))
            alias = alias.get(qn("w:val")) if alias is not None else "?"
            content = sdt.find(qn("w:sdtContent"))
            parent = sdt.getparent()
            idx = list(parent).index(sdt)
            runs = content.findall(qn("w:r")) if content is not None else []
            paras = content.findall(qn("w:p")) if content is not None else []
            if runs or not paras:  # inline control
                r = copy.deepcopy(runs[0]) if runs else None
                if r is None:
                    from docx.oxml import OxmlElement
                    r = OxmlElement("w:r")
                for c in list(r):
                    if c.tag != qn("w:rPr"):
                        r.remove(c)
                _strip_odd_fonts(r)
                t = r.makeelement(qn("w:t"), {})
                t.text = text
                t.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
                r.append(t)
                parent.remove(sdt)
                parent.insert(idx, r)
            else:  # block-level control: keep its paragraphs, rewrite the first one
                first = paras[0]
                rs = first.findall(qn("w:r"))
                for extra in rs[1:]:
                    first.remove(extra)
                if rs:
                    for c in list(rs[0]):
                        if c.tag != qn("w:rPr"):
                            rs[0].remove(c)
                    _strip_odd_fonts(rs[0])
                    t = rs[0].makeelement(qn("w:t"), {})
                    t.text = text
                    rs[0].append(t)
                parent.remove(sdt)
                for k, p in enumerate(paras[:1]):
                    parent.insert(idx + k, p)
            done.append((alias, items))
    return done


def normalize_runs(doc):
    """Merge adjacent plain-text runs that carry identical formatting (heals split placeholders)."""
    merged = 0
    for _, _, p in iter_paras(doc):
        prev = None
        for r in list(p._p.findall(qn("w:r"))):
            simple = all(c.tag in (qn("w:rPr"), qn("w:t")) for c in r)
            if not simple:
                prev = None
                continue
            rpr = r.find(qn("w:rPr"))
            key = b"" if rpr is None else __import__("lxml.etree", fromlist=["x"]).tostring(rpr)
            if prev is not None and prev[1] == key and prev[0].getnext() is r:
                t_prev = prev[0].findall(qn("w:t"))
                t_cur = r.findall(qn("w:t"))
                if t_prev and t_cur:
                    t_prev[-1].text = (t_prev[-1].text or "") + "".join((t.text or "") for t in t_cur)
                    t_prev[-1].set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
                    r.getparent().remove(r)
                    merged += 1
                    continue
            prev = (r, key)
    return merged


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) != 3:
        print(__doc__)
        sys.exit(2)
    src, spec_path, dst = args
    spec = json.load(open(spec_path, encoding="utf8"))
    doc = Document(src)
    failed = False

    if "--normalize" in sys.argv:
        print("normalize: merged %d run(s)" % normalize_runs(doc))
    if "--flatten-dropdowns" in sys.argv or spec.get("flatten_dropdowns"):
        for alias, items in flatten_dropdowns(doc):
            print("flatten dropdown %r -> %s" % (alias, " / ".join(items)))

    for n, op in enumerate(spec.get("ops", []), 1):
        kind = op.get("op")
        total = 0
        if kind == "replace":
            pat = compile_pattern(op, "find")
            for label, _, p in list(iter_paras(doc)):
                if op.get("scope") == "body" and not label.startswith("body"):
                    continue
                total += replace_in_paragraph(p, pat, op["with"])
            need = 0 if op.get("optional") else op.get("expect", 1)
            ok = total >= need
            print("[%d] replace %r -> %r: %d match(es)%s" % (n, op["find"][:40], op["with"][:40], total, "" if ok else "  <-- NOT FOUND (expected >= %d)" % need))
        elif kind == "paragraph":
            pat = compile_pattern(op, "match")
            action, text = op["action"], op.get("text", "")
            for label, _, p in list(iter_paras(doc)):
                if pat.search(p.text):
                    apply_paragraph_op(p, action, text)
                    total += 1
                    if op.get("occurrence", "first") == "first":
                        break
            need = 0 if op.get("optional") else 1
            ok = total >= need
            print("[%d] paragraph %s on %r: %d paragraph(s)%s" % (n, action, op["match"][:40], total, "" if ok else "  <-- NOT FOUND"))
        elif kind == "cell":
            try:
                cell = doc.tables[op["table"]].cell(op["row"], op["col"])
                p = cell.paragraphs[op.get("paragraph", 0)]
                apply_cell_text(p, op.get("action", "set_text"), op.get("text", ""))
                total, ok = 1, True
            except (IndexError, KeyError) as e:
                total, ok = 0, False
                print("[%d] cell op failed: %s" % (n, e))
            print("[%d] cell t%d r%d c%d %s %r%s" % (n, op.get("table", -1), op.get("row", -1), op.get("col", -1),
                                                    op.get("action", "set_text"), op.get("text", "")[:40], "" if ok else "  <-- FAILED"))
        else:
            print("[%d] unknown op %r" % (n, kind))
            ok = False
        failed |= not ok

    style = spec.get("placeholder_style")
    if style:
        n_styled = style_placeholder_runs(doc, style)
        print("placeholder_style: %d run(s) set to %s" % (n_styled, style))

    doc.save(dst)
    print("saved", dst)
    from validate_template import validate, print_report
    rep, inv = validate(dst)
    print()
    print_report(dst, rep, inv, True)
    sys.exit(1 if failed or rep.errors else 0)


if __name__ == "__main__":
    main()
