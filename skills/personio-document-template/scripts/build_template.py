#!/usr/bin/env python3
"""Build a Personio template (.docx) from scratch out of a JSON spec.

Usage:
    python3 build_template.py spec.json output.docx [--base letterhead.docx]

--base keeps styles, page setup, header, footer and fonts of an existing document (for example
the company's own letterhead document) and replaces only
its body.

spec.json:
{
  "font": "Arial", "size": 11,                      # ignored with --base unless given
  "blocks": [
    {"type": "heading", "text": "Employment confirmation", "level": 1},
    {"type": "paragraph", "text": "Dear ||Mr.|Ms.|Mx.|Mx.|| {{last_name}},", "bold": false, "align": "left"},
    {"type": "bullets", "items": ["first", "second"]},
    {"type": "table", "rows": [["Position", "{{position}}"], ["Start", "{{hire_date|j. F Y}}"]], "header": false},
    {"type": "text_block", "name": "Overall Performance", "options": [
        {"label": "Outstanding", "paragraphs": ["Text A."]},
        {"label": "Meets Expectations", "paragraphs": ["Text B part 1.", "Text B part 2."]}]},
    {"type": "free_list", "name": "Task", "max": 5, "prefix": "- "},
    {"type": "signature", "designations": ["Employee", "HRManager"], "location_date": true},
    {"type": "page_break"}
  ]
}
Raw Personio syntax inside "text" is passed through untouched, so inline text blocks and gender
variables can be typed directly. The output is validated at the end.
"""
import json
import os
import sys

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml.ns import qn
from docx.shared import Cm, Pt

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ALIGN = {"left": WD_ALIGN_PARAGRAPH.LEFT, "center": WD_ALIGN_PARAGRAPH.CENTER,
         "right": WD_ALIGN_PARAGRAPH.RIGHT, "justify": WD_ALIGN_PARAGRAPH.JUSTIFY}


def clear_body(doc):
    body = doc.element.body
    for child in list(body):
        if child.tag != qn("w:sectPr"):
            body.remove(child)


def para(doc, text="", bold=False, italic=False, align=None, size=None, space_after=None, style=None):
    p = doc.add_paragraph(style=style) if style else doc.add_paragraph()
    if text:
        r = p.add_run(text)
        r.bold = bold or None
        r.italic = italic or None
        if size:
            r.font.size = Pt(size)
    if align:
        p.alignment = ALIGN[align]
    if space_after is not None:
        p.paragraph_format.space_after = Pt(space_after)
    return p


def add_block(doc, b, base_given):
    t = b["type"]
    if t == "heading":
        size = {1: 16, 2: 13, 3: 11}.get(b.get("level", 1), 12)
        para(doc, b["text"], bold=True, size=size, space_after=8)
    elif t == "paragraph":
        para(doc, b["text"], bold=b.get("bold", False), italic=b.get("italic", False),
             align=b.get("align"), space_after=b.get("space_after", 6))
    elif t == "bullets":
        for item in b["items"]:
            try:
                para(doc, item, style="List Bullet", space_after=2)
            except KeyError:
                para(doc, "• " + item, space_after=2)
    elif t == "table":
        rows = b["rows"]
        tbl = doc.add_table(rows=len(rows), cols=len(rows[0]))
        try:
            tbl.style = "Table Grid"
        except KeyError:
            pass
        for i, row in enumerate(rows):
            for j, val in enumerate(row):
                cell = tbl.cell(i, j)
                cell.text = val
                if b.get("header") and i == 0:
                    for r in cell.paragraphs[0].runs:
                        r.bold = True
        para(doc, "")
    elif t == "text_block":
        # [[Name
        # [Label: first paragraph ...
        # ... last paragraph]
        # ]]
        para(doc, "[[" + b["name"], space_after=0)
        for opt in b["options"]:
            paras = opt["paragraphs"]
            for k, txt in enumerate(paras):
                lead = "[%s: " % opt["label"] if k == 0 else ""
                tail = "]" if k == len(paras) - 1 else ""
                para(doc, lead + txt + tail, space_after=0)
        para(doc, "]]", space_after=6)
    elif t == "free_list":
        for i in range(1, b.get("max", 5) + 1):
            para(doc, "%s{{%s %d}}" % (b.get("prefix", ""), b["name"], i), space_after=2)
    elif t == "signature":
        for d in b["designations"]:
            if b.get("location_date"):
                para(doc, "@@%s##city@@, @@%s##date@@" % (d, d), space_after=0)
            para(doc, "")
            para(doc, "@@%s@@" % d, space_after=0)
            para(doc, "")
            para(doc, "")
    elif t == "page_break":
        doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
    else:
        raise ValueError("unknown block type %r" % t)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    base = None
    if "--base" in sys.argv:
        i = sys.argv.index("--base")
        base = sys.argv[i + 1]
        args = [a for a in args if a != base]
    if len(args) != 2:
        print(__doc__)
        sys.exit(2)
    spec = json.load(open(args[0], encoding="utf8"))
    doc = Document(base) if base else Document()
    if base:
        clear_body(doc)
    else:
        st = doc.styles["Normal"]
        st.font.name = spec.get("font", "Arial")
        st.font.size = Pt(spec.get("size", 11))
        for s in doc.sections:
            s.left_margin = s.right_margin = Cm(2.5)
            s.top_margin = s.bottom_margin = Cm(2.5)
    for b in spec["blocks"]:
        add_block(doc, b, bool(base))
    doc.save(args[1])
    print("saved", args[1])
    from validate_template import validate, print_report
    rep, inv = validate(args[1])
    print()
    print_report(args[1], rep, inv, True)
    sys.exit(1 if rep.errors else 0)


if __name__ == "__main__":
    main()
