#!/usr/bin/env python3
"""Dead-end audit, step 1: reads every page (sidebar, top bar and help left out) and writes
docs/flow-audit/pages.json with, for each page: code, title, fields (label, type, options, value,
section, sheet), tables (headers + first column values), sheets (pop-ups), links and plain text.

usage: python tools/flow-extract.py
"""
import json, pathlib, re, sys
from html.parser import HTMLParser

sys.stdout.reconfigure(encoding="utf-8")
ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "docs" / "flow-audit"
SKIP_DIRS = {".git", "docs", "tools", "js", "css", "assets", "PMS_Claude_Code_Build_Prompts", "dev-tools", ".claude", ".vscode"}
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}
DROP_BLOCK = {"script", "style", "svg", "template"}


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []          # (tag, attrs)
        self.drop = 0            # depth inside a block we ignore
        self.text = []
        self.fields, self.tables, self.sheets, self.links, self.buttons = [], [], [], [], []
        self.head = ""           # last heading
        self.sheet = ""          # current pop-up id
        self.sheet_stack = []
        self.label_buf = None
        self.label_depth = 0
        self.label_control = None
        self.labels_for = {}
        self.pending = []
        self.sel = None
        self.opt = None
        self.ta = None
        self.tbl = None
        self.cell = None
        self.hbuf = None
        self.a = None
        self.title = ""
        self.intitle = False
        self.ids = set()

    # helpers ------------------------------------------------------------------
    def in_nav(self, a):
        c = a.get("class", "")
        return (
            ("sidebar" in c.split() and True)
            or "topbar" in c.split()
            or "help-drawer" in c
            or "app-help" in c
            or a.get("id") in ("cmdk", "help", "help-panel")
        )

    def handle_starttag(self, tag, attrs):
        a = {k: (v or "") for k, v in attrs}
        if self.drop:
            if tag not in VOID:
                self.drop += 1
            return
        if tag in DROP_BLOCK or self.in_nav(a):
            if tag not in VOID:
                self.drop = 1
            return
        if tag == "title":
            self.intitle = True
        if a.get("id"):
            self.ids.add(a["id"])
        cls = a.get("class", "")
        is_sheet = tag == "dialog" or any(x in cls.split() for x in ("modal", "sheet", "offcanvas", "drawer", "popup", "pop"))
        if tag not in VOID:
            self.stack.append((tag, a, is_sheet))
        if is_sheet and a.get("id"):
            self.sheet_stack.append(a["id"])
            self.sheet = a["id"]
            self.sheets.append({"id": a["id"], "title": ""})
        if tag in ("h1", "h2", "h3", "h4", "h5", "legend"):
            self.hbuf = []
        if tag == "label":
            self.label_buf = []
            self.label_depth = len(self.stack)
            self.label_control = None
            if a.get("for"):
                self.label_for = a["for"]
            else:
                self.label_for = None
        if tag in ("input", "select", "textarea"):
            typ = a.get("type", "text") if tag == "input" else tag
            f = {
                "label": a.get("aria-label", "") or a.get("title", ""),
                "type": typ,
                "name": a.get("name", ""),
                "id": a.get("id", ""),
                "value": a.get("value", ""),
                "ph": a.get("placeholder", ""),
                "checked": "checked" in a,
                "section": self.head,
                "sheet": self.sheet,
                "options": [],
            }
            if typ not in ("hidden",):
                self.fields.append(f)
                if self.label_buf is not None:
                    self.label_control = f
            if tag == "select":
                self.sel = f
            if tag == "textarea":
                self.ta = f
                f["_t"] = []
        if tag == "option":
            self.opt = []
        if tag == "table":
            self.tbl = {"headers": [], "first": [], "rows": 0, "section": self.head, "sheet": self.sheet, "cls": cls, "cells": []}
            self.tables.append(self.tbl)
        if tag == "tr" and self.tbl is not None:
            self.row = []
        if tag in ("th", "td") and self.tbl is not None:
            self.cell = []
        if tag == "a":
            self.a = {"href": a.get("href", ""), "t": [], "sheet": self.sheet, "disabled": "aria-disabled" in a}
            self.links.append(self.a)
        if tag == "button":
            self.buttons.append({"t": a.get("aria-label", ""), "type": a.get("type", ""), "sheet": self.sheet, "formaction": a.get("formaction", ""), "disabled": "disabled" in a})
            self._btn = self.buttons[-1]
            self._btn_t = []
        if tag in VOID and tag == "input":
            pass

    def handle_endtag(self, tag):
        if self.drop:
            if tag not in VOID:
                self.drop -= 1
            return
        if tag == "title":
            self.intitle = False
        if tag in ("h1", "h2", "h3", "h4", "h5", "legend") and self.hbuf is not None:
            self.head = norm(" ".join(self.hbuf))
            if self.sheet and self.sheets and not self.sheets[-1]["title"]:
                self.sheets[-1]["title"] = self.head
            self.hbuf = None
        if tag == "label" and self.label_buf is not None:
            t = norm(" ".join(self.label_buf))
            if self.label_control is not None and t:
                self.label_control["label"] = t
            elif getattr(self, "label_for", None) and t:
                self.labels_for[self.label_for] = t
            self.label_buf = None
            self.label_control = None
        if tag == "option" and self.opt is not None:
            if self.sel is not None:
                self.sel["options"].append(norm(" ".join(self.opt)))
            self.opt = None
        if tag == "select":
            self.sel = None
        if tag == "textarea" and self.ta is not None:
            self.ta["value"] = norm(" ".join(self.ta.pop("_t")))
            self.ta = None
        if tag in ("th", "td") and self.tbl is not None and self.cell is not None:
            t = norm(" ".join(self.cell))
            if tag == "th" and not self.tbl["rows"]:
                self.tbl["headers"].append(t)
            else:
                self.row.append(t)
            self.cell = None
        if tag == "tr" and self.tbl is not None and getattr(self, "row", None):
            self.tbl["rows"] += 1
            self.tbl["first"].append(self.row[0])
            self.tbl["cells"].append(self.row)
            self.row = []
        if tag == "table":
            self.tbl = None
        if tag == "a" and self.a is not None:
            self.a["t"] = norm(" ".join(self.a["t"]))
            self.a = None
        if tag == "button" and getattr(self, "_btn", None) is not None:
            self._btn["t"] = self._btn["t"] or norm(" ".join(self._btn_t))
            self._btn = None
        # pop
        while self.stack:
            t, a, sh = self.stack.pop()
            if sh and a.get("id") and self.sheet_stack and self.sheet_stack[-1] == a["id"]:
                self.sheet_stack.pop()
                self.sheet = self.sheet_stack[-1] if self.sheet_stack else ""
            if t == tag:
                break

    def handle_data(self, d):
        if self.drop:
            return
        if self.intitle:
            self.title += d
            return
        s = d.strip()
        if not s:
            return
        self.text.append(s)
        if self.hbuf is not None:
            self.hbuf.append(s)
        if self.label_buf is not None:
            self.label_buf.append(s)
        if self.opt is not None:
            self.opt.append(s)
        if self.ta is not None:
            self.ta["_t"].append(s)
        if self.cell is not None:
            self.cell.append(s)
        if self.a is not None:
            self.a["t"].append(s)
        if getattr(self, "_btn", None) is not None:
            self._btn_t.append(s)


def parse(path):
    raw = path.read_text(encoding="utf-8", errors="replace")
    p = P()
    try:
        p.feed(raw)
    except Exception as e:  # keep going, report it
        print("PARSE", path, e)
    for f in p.fields:
        if not f["label"] and f["id"] in p.labels_for:
            f["label"] = p.labels_for[f["id"]]
        f.pop("_t", None)
    m = re.search(r'<body[^>]*data-screen="([^"]+)"', raw)
    m2 = re.search(r'<main[^>]*data-code="([^"]+)"', raw)
    rel = path.relative_to(ROOT).as_posix()
    return {
        "path": rel,
        "module": rel.split("/")[0],
        "screen": rel.split("/")[1] if rel.count("/") > 1 else "",
        "code": (m2 or m).group(1) if (m2 or m) else "",
        "title": norm(p.title),
        "fields": p.fields,
        "tables": p.tables,
        "sheets": p.sheets,
        "links": [l for l in p.links],
        "buttons": p.buttons,
        "ids": sorted(p.ids),
        "text": norm(" ".join(p.text)),
    }


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    pages = []
    for f in sorted(ROOT.rglob("*.html")):
        rel = f.relative_to(ROOT).parts
        if rel[0] in SKIP_DIRS or len(rel) < 2:
            continue
        pages.append(parse(f))
    (OUT / "pages.json").write_text(json.dumps(pages, ensure_ascii=False), encoding="utf-8")
    print(len(pages), "pages;", sum(len(p["fields"]) for p in pages), "fields;", sum(len(p["tables"]) for p in pages), "tables;", sum(len(p["sheets"]) for p in pages), "sheets")


if __name__ == "__main__":
    main()
