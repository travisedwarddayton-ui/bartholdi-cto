#!/usr/bin/env python3
"""Render one A4 status page per project as a PDF.

Input:  projects.py  (PROJECTS list of dicts)
Output: ../<NN>_<Slug>.pdf  plus an index page.

House style: Bartholdi Labs brand faces (Instrument Serif / Instrument Sans).
Copy rule: no em dashes, no vertical bars.
"""
import html
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.abspath(os.path.join(HERE, ".."))
sys.path.insert(0, HERE)
from projects import PROJECTS, REPORT_DATE, PREPARED_BY  # noqa: E402

HEALTH_COLOR = {
    "Green": "#1c6b45",
    "Amber": "#9a6206",
    "Red": "#9c2b2b",
    "Grey": "#5b6472",
}

CSS = """
@page {
  size: A4;
  margin: 11mm 12mm 11mm 12mm;
  @bottom-left { content: "Bartholdi Labs \u00b7 CTO portfolio status \u00b7 %(date)s"; font-family: "Instrument Sans"; font-size: 6.6pt; color: #8b93a1; }
  @bottom-right { content: "%(prepared)s"; font-family: "Instrument Sans"; font-size: 6.6pt; color: #8b93a1; }
}
* { box-sizing: border-box; }
section { break-after: page; }
section:last-of-type { break-after: auto; }
body { font-family: "Instrument Sans", "Liberation Sans", sans-serif; font-size: %(base)spt; line-height: 1.36; color: #14181f; margin: 0; }
.masthead { border-bottom: 1.6pt solid #14181f; padding-bottom: 2.4mm; margin-bottom: 3.4mm; }
.brand { font-size: .87em; letter-spacing: .16em; text-transform: uppercase; color: #5b6472; }
.brand .seq { float: right; letter-spacing: .08em; }
h1 { font-family: "Instrument Serif", "Liberation Serif", serif; font-size: 2.72em; line-height: 1.05; font-weight: 400; margin: 1.8mm 0 1.2mm 0; }
.subtitle { font-size: 1.08em; color: #414c5c; }
.pill { display: inline-block; border: .8pt solid; border-radius: 2pt; padding: .5mm 1.6mm; font-size: .84em; letter-spacing: .1em; text-transform: uppercase; font-weight: 600; vertical-align: 1.2pt; }
.facts { width: 100%%; border-collapse: collapse; margin: 0 0 3.6mm 0; }
.facts td { border-top: .6pt solid #d9dee6; border-bottom: .6pt solid #d9dee6; padding: 1.5mm 2.4mm 1.5mm 0; vertical-align: top; width: 20%%; }
.facts .lab { font-size: .82em; letter-spacing: .12em; text-transform: uppercase; color: #77808f; display: block; margin-bottom: .6mm; }
.facts .val { font-size: 1em; font-weight: 600; }
.cols { width: 100%%; border-collapse: collapse; }
.cols > tbody > tr > td { vertical-align: top; }
.colL { width: 60%%; padding-right: 5mm; border-right: .6pt solid #e3e7ed; }
.colR { width: 40%%; padding-left: 5mm; }
h2 { font-size: .84em; letter-spacing: .14em; text-transform: uppercase; color: #14181f; font-weight: 700; margin: 0 0 1.4mm 0; padding-bottom: .9mm; border-bottom: .6pt solid #14181f; }
.block { margin-bottom: 3.8mm; }
p { margin: 0 0 1.4mm 0; }
ul { margin: 0; padding-left: 3.4mm; list-style: none; }
li { margin-bottom: 1.1mm; position: relative; }
li::before { content: "\u25aa"; color: #9aa3b1; position: absolute; left: -3.4mm; font-size: .72em; top: .2pt; }
.tl { width: 100%%; border-collapse: collapse; }
.tl td { padding: .7mm 0; vertical-align: top; }
.tl .d { width: 22mm; color: #5b6472; font-variant-numeric: tabular-nums; font-size: .95em; white-space: nowrap; }
.tl .m { font-size: .98em; }
.tl tr.done .d { font-weight: 600; color: #14181f; }
.money { font-size: 1.02em; }
.money b { font-size: 1.12em; }
.ev { font-size: .86em; color: #5b6472; font-family: "DejaVu Sans Mono", monospace; word-break: break-all; }
.ev li::before { content: "\u00b7"; }
.note { font-size: .87em; color: #77808f; font-style: italic; margin-top: 1.8mm; }
.idx { width: 100%%; border-collapse: collapse; font-size: .92em; }
.idx th { text-align: left; font-size: .8em; letter-spacing: .12em; text-transform: uppercase; color: #77808f; border-bottom: .8pt solid #14181f; padding: 0 2mm 1mm 0; font-weight: 600; }
.idx td { border-bottom: .5pt solid #e6eaef; padding: 1.05mm 2mm 1.05mm 0; vertical-align: top; }
.idx .n { width: 7mm; color: #8b93a1; font-variant-numeric: tabular-nums; }
.idx .st { width: 20mm; font-weight: 600; }
.idx .rv { width: 32mm; }
.idx .ct { width: 27mm; color: #5b6472; }
"""


def esc(t):
    return html.escape(str(t), quote=False)


def ul(items, cls=""):
    if not items:
        return ""
    c = ' class="%s"' % cls if cls else ""
    return "<ul%s>%s</ul>" % (c, "".join("<li>%s</li>" % esc(i) for i in items))


def timeline(rows):
    out = []
    for date, milestone, done in rows:
        out.append(
            '<tr class="%s"><td class="d">%s</td><td class="m">%s</td></tr>'
            % ("done" if done else "open", esc(date), esc(milestone))
        )
    return '<table class="tl"><tbody>%s</tbody></table>' % "".join(out)


def page(p, seq, total):
    colour = HEALTH_COLOR.get(p["health"], "#5b6472")
    facts = [
        ("Client / owner", p["client"]),
        ("Engagement", p["category"]),
        ("Started", p["started"]),
        ("Last activity", p["last_activity"]),
        ("Commercial", p["revenue_tag"]),
    ]
    fact_cells = "".join(
        '<td><span class="lab">%s</span><span class="val">%s</span></td>' % (esc(a), esc(b))
        for a, b in facts
    )
    left = []
    left.append('<div class="block"><h2>Status</h2><p>%s</p></div>' % esc(p["summary"]))
    left.append('<div class="block"><h2>Latest update</h2><p>%s</p></div>' % esc(p["update"]))
    left.append('<div class="block"><h2>Deliverables</h2>%s</div>' % ul(p["deliverables"]))
    left.append('<div class="block"><h2>Timeline</h2>%s</div>' % timeline(p["timeline"]))
    right = []
    right.append(
        '<div class="block"><h2>Revenue and commercials</h2><div class="money">%s</div></div>'
        % p["revenue"]
    )
    right.append('<div class="block"><h2>Risks and blockers</h2>%s</div>' % ul(p["risks"]))
    right.append('<div class="block"><h2>Next actions</h2>%s</div>' % ul(p["next"]))
    right.append(
        '<div class="block"><h2>Evidence</h2>%s<div class="note">%s</div></div>'
        % (ul(p["evidence"], "ev"), esc(p.get("note", "Every figure on this page is read from the named repository, service or table.")))
    )
    return """
<section>
  <div class="masthead">
    <div class="brand">Bartholdi Labs · Project status report<span class="seq">%(seq)02d of %(total)02d · %(date)s</span></div>
    <h1>%(name)s</h1>
    <div class="subtitle">%(strap)s &nbsp;<span class="pill" style="color:%(colour)s;border-color:%(colour)s">%(status)s</span></div>
  </div>
  <table class="facts"><tbody><tr>%(facts)s</tr></tbody></table>
  <table class="cols"><tbody><tr>
    <td class="colL">%(left)s</td>
    <td class="colR">%(right)s</td>
  </tr></tbody></table>
</section>
""" % {
        "seq": seq,
        "total": total,
        "date": REPORT_DATE,
        "name": esc(p["name"]),
        "strap": esc(p["strap"]),
        "colour": colour,
        "status": esc(p["status"]),
        "facts": fact_cells,
        "left": "".join(left),
        "right": "".join(right),
    }


def index_page(projects):
    def rows_for(chunk, offset):
        out = []
        for j, p in enumerate(chunk, offset + 1):
            colour = HEALTH_COLOR.get(p["health"], "#5b6472")
            out.append(
                '<tr><td class="n">%02d</td><td>%s</td>'
                '<td class="st" style="color:%s">%s</td><td class="rv">%s</td></tr>'
                % (j, esc(p["name"]), colour, esc(p["status"]), esc(p["revenue_tag"]))
            )
        return "".join(out)

    half = (len(projects) + 1) // 2
    head = ('<thead><tr><th></th><th>Project</th><th>Status</th>'
            '<th>Commercial</th></tr></thead>')
    tbl = lambda body: '<table class="idx">%s<tbody>%s</tbody></table>' % (head, body)
    return """
<section>
  <div class="masthead">
    <div class="brand">Bartholdi Labs \u00b7 CTO portfolio status<span class="seq">Index \u00b7 %(date)s</span></div>
    <h1>Portfolio index</h1>
    <div class="subtitle">%(n)d projects and client engagements, alphabetical. One page follows for each.</div>
  </div>
  <table class="cols"><tbody><tr>
    <td class="colL" style="width:50%%;padding-right:4mm;border-right:none">%(a)s</td>
    <td class="colR" style="width:50%%;padding-left:4mm">%(b)s</td>
  </tr></tbody></table>
</section>
""" % {
        "date": REPORT_DATE,
        "n": len(projects),
        "a": tbl(rows_for(projects[:half], 0)),
        "b": tbl(rows_for(projects[half:], half)),
    }


def slug(name):
    s = re.sub(r"[^A-Za-z0-9]+", "-", name).strip("-")
    return s[:52]


SIZES = [10.4, 10.0, 9.6, 9.2, 8.8, 8.4, 8.0, 7.6, 7.2, 6.8, 6.4]


def render_at(doc_html, path, base):
    full = "<html><head><meta charset='utf-8'><style>%s</style></head><body>%s</body></html>" % (
        CSS % {"date": REPORT_DATE, "prepared": PREPARED_BY, "base": base},
        doc_html,
    )
    hp = path.replace(".pdf", ".html")
    with open(hp, "w") as f:
        f.write(full)
    subprocess.run(["weasyprint", "-q", hp, path], check=True)
    os.remove(hp)


def pagecount(path):
    out = subprocess.run(["pdfinfo", path], capture_output=True, text=True).stdout
    for line in out.splitlines():
        if line.startswith("Pages:"):
            return int(line.split()[1])
    return 99


def build(doc_html, path):
    """Render at the largest type size that still fits on a single page."""
    for base in SIZES:
        render_at(doc_html, path, base)
        if pagecount(path) == 1:
            return base
    return SIZES[-1]


def main():
    projects = sorted(PROJECTS, key=lambda p: p["name"].lower())
    total = len(projects)
    os.makedirs(OUT, exist_ok=True)
    for old in os.listdir(OUT):
        if re.match(r"^(\d\d_.*|ALL_Project_Status_Reports)\.(pdf|html)$", old):
            os.remove(os.path.join(OUT, old))
    files = []
    idx = os.path.join(OUT, "00_Portfolio_Index.pdf")
    b = build(index_page(projects), idx)
    files.append(idx)
    print("  index @ %.1fpt" % b)
    for i, p in enumerate(projects, 1):
        path = os.path.join(OUT, "%02d_%s.pdf" % (i, slug(p["name"])))
        b = build(page(p, i, total), path)
        files.append(path)
        print("  %02d %-46s %.1fpt" % (i, p["name"][:46], b))
    combined = os.path.join(OUT, "ALL_Project_Status_Reports.pdf")
    subprocess.run(["pdfunite"] + files + [combined], check=True)
    print("rendered %d project pages + index -> %s" % (total, combined))


if __name__ == "__main__":
    main()
