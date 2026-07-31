#!/usr/bin/env python3
"""PFG current state data architecture, drawn as a diagnostic.

Every box, line and defect on this page is taken from the corpus in
Bartholdi.project_documents. Authority for the systems and the named flows is
IT_PFG_Synthese_2.pdf (Cartographie SI, functional and infrastructure). Authority for
the defects is the Pareto audit's five transversal irritants plus the twelve
departmental audits. Velocity comes from the DSI statement that flows are handled
natively inside each application and aggregated a posteriori in Power BI, and from the
measured J+10 to J+15 reporting latency.

The diagram is a diagnostic rather than a portrait: defects are numbered and pinned to
the stage where they occur, so the reader can see WHERE the architecture fails rather
than reading a list of complaints detached from it.

Copy rule: no em dashes, no pipes, no hyphens in any visible text.
"""
from __future__ import annotations

import pathlib
import subprocess

HERE = pathlib.Path(__file__).parent
HTML = HERE / "pfg_architecture.html"
PDF = HERE / "PFG_Current_State_Architecture.pdf"

NAVY, DEEP, GOLD = "#1b2a4a", "#243656", "#d4a843"
OFF, HAIR, GREY, RED = "#f8f8fa", "#e5e7eb", "#6b7280", "#b3392f"

# stage, y, label, sublabel
STAGES = [
    (0, "01 Origination", "where data is created"),
    (1, "02 Systems of record", "where it is kept"),
    (2, "03 Integration", "how it moves"),
    (3, "04 Aggregation", "where it is joined"),
    (4, "05 Consumption", "who decides on it"),
]

# x, stage, w, label, note, tone
BOX = [
    # 01 origination
    (40, 0, 150, "Public sites", "planetfitnessgroup.com<tspan x='0' dy='11'>lesmills.fr and .it, jobifit.com</tspan>", "n"),
    (205, 0, 150, "Client space", "planet-fitness.com, fitness.fr<tspan x='0' dy='11'>mon-compte.planet-fitness.com</tspan>", "n"),
    (370, 0, 130, "FITEX events", "fitex-event.com<tspan x='0' dy='11'>Eventmaker</tspan>", "n"),
    (515, 0, 175, "Field and inbox", "quotes, chats, PDFs<tspan x='0' dy='11'>never enters a system</tspan>", "r"),
    # 02 systems of record
    (40, 1, 150, "Salesforce", "Sales and Marketing Cloud<tspan x='0' dy='11'>CRM, the centre of the SI</tspan>", "n"),
    (205, 1, 150, "Sage 100C", "accounting, gestion co., ACS<tspan x='0' dy='11'>hosted internally on RDS</tspan>", "n"),
    (370, 1, 130, "APPLI PFG", "HBX 3.0 FR and BE<tspan x='0' dy='11'>PLANET CAMPUS, ACS</tspan>", "n"),
    (515, 1, 175, "Microsoft 365", "SharePoint, OneDrive, Teams<tspan x='0' dy='11'>Wrike, Zoho Books, Vimeo OTT</tspan>", "n"),
    # 03 integration
    (40, 2, 315, "Connector 4CAD and OTDRM", "Sage to Salesforce, no manual re entry", "n"),
    (370, 2, 320, "HUB, four named flows", "Articles, Clients, Commandes, Abonnements", "n"),
    # 04 aggregation
    (40, 3, 320, "Power BI", "the de facto warehouse<tspan x='0' dy='11'>aggregation a posteriori, not a store</tspan>", "r"),
    (370, 3, 320, "Shadow spreadsheets", "Excel outside the CRM<tspan x='0' dy='11'>pipelines, training, Aqua forecasts</tspan>", "r"),
    # 05 consumption
    (40, 4, 205, "Executive committee", "reports at J+10 to J+15", "r"),
    (260, 4, 205, "Twelve departments", "twelve audits, all irritants", "n"),
    (480, 4, 210, "Individual AI use", "personal ChatGPT, prompts unshared", "r"),
]

# from_index, to_index, label, dashed
LINK = [
    (0, 4, "leads", 0), (1, 4, "accounts", 0), (2, 4, "contacts", 0),
    (1, 6, "subscriptions", 0), (2, 7, "events", 0),
    (4, 8, "", 0), (5, 8, "", 0), (6, 9, "", 0), (7, 9, "", 0),
    (8, 10, "batch", 1), (9, 10, "batch", 1),
    (4, 11, "export", 1), (5, 11, "export", 1),
    (10, 12, "J+10 to J+15", 1), (10, 13, "", 1), (11, 13, "", 1), (11, 12, "", 1),
    (3, 11, "by hand", 1),
    (13, 14, "", 1),
]

DEFECT = [
    ("1", "Double entry, systematically", "The same information keyed into Salesforce, Sage, Excel and SharePoint.", 1),
    ("2", "No persistence layer", "Flows are handled natively inside each application and joined only at render time. Nothing can be replayed, reconciled or fed to an agent.", 3),
    ("3", "Latency of indicators", "Reports arrive at J+10 to J+15. No tactical decision can be steered in real time.", 4),
    ("4", "Shadow spreadsheets", "Excel outside the CRM everywhere. No single reference anywhere.", 3),
    ("5", "Dark data", "Transport and installation quotes live in chats and PDFs and are costed by hand. The input to the flagship use case is not in any system.", 0),
    ("6", "No catalog, no lineage, no quality", "The DSI audit records a notable absence of formal data catalogue, lineage and quality management. There is no governance layer at all.", 2),
    ("7", "Ungoverned AI", "Individual ChatGPT accounts, prompts unshared, potentially sensitive data leaving to public models. GDPR exposure.", 4),
    ("8", "No data engineering capacity", "Five generalists in the DSI, no data engineer and no data scientist. The prior audit specified a stack for a 500 person company.", 2),
]

SW, LH, BH, TOP = 760, 118, 52, 46


def box_svg():
    out = []
    for i, (x, st, w, label, note, tone) in enumerate(BOX):
        y = TOP + st * LH
        stroke = RED if tone == "r" else "#c9d3e6"
        fill = "#fdf6f5" if tone == "r" else OFF
        out.append(
            f'<g transform="translate({x},{y})">'
            f'<rect width="{w}" height="{BH}" rx="6" fill="{fill}" stroke="{stroke}" stroke-width="1.2"/>'
            f'<text x="9" y="18" class="bl">{label}</text>'
            f'<text x="9" y="32" class="bn">{note}</text></g>')
    return "".join(out)


def centre(i):
    x, st, w, *_ = BOX[i]
    return x + w / 2, TOP + st * LH


def link_svg():
    out = []
    for a, b, lab, dash in LINK:
        ax, ay = centre(a)
        bx, by = centre(b)
        y1, y2 = ay + BH, by
        my = (y1 + y2) / 2
        d = f"M{ax},{y1} C{ax},{my} {bx},{my} {bx},{y2}"
        da = ' stroke-dasharray="5 4"' if dash else ""
        out.append(f'<path d="{d}" fill="none" stroke="#8fa0bd" stroke-width="1.1"{da}'
                   f' marker-end="url(#a)"/>')
        if lab:
            out.append(f'<text x="{(ax+bx)/2}" y="{my+3}" class="ln">{lab}</text>')
    return "".join(out)


def stage_svg():
    out = []
    for st, name, sub in STAGES:
        y = TOP + st * LH
        out.append(
            f'<text x="-14" y="{y+16}" class="st" text-anchor="end">{name}</text>'
            f'<text x="-14" y="{y+29}" class="ss" text-anchor="end">{sub}</text>'
            f'<line x1="-8" y1="{y-13}" x2="{SW}" y2="{y-13}" stroke="{HAIR}"/>')
    return "".join(out)


def pin_svg():
    out, byst = [], {}
    for n, _t, _d, st in DEFECT:
        byst.setdefault(st, []).append(n)
    for st, ns in byst.items():
        y = TOP + st * LH - 22
        for k, n in enumerate(ns):
            out.append(f'<g transform="translate({SW-18-k*26},{y})">'
                       f'<circle r="9" fill="{RED}"/>'
                       f'<text y="4" class="pn" text-anchor="middle">{n}</text></g>')
    return "".join(out)


defects = "".join(
    f'<tr><td class="dn">{n}</td><td class="dt"><b>{t}</b><i>{d}</i></td>'
    f'<td class="ds">{STAGES[st][1].split(" ",1)[1]}</td></tr>'
    for n, t, d, st in DEFECT)

html = f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<title>Planet Fitness Group, current state data architecture</title><style>
:root{{--navy:{NAVY};--deep:{DEEP};--gold:{GOLD};--off:{OFF};--hair:{HAIR};
--grey:{GREY};--red:{RED};
--serif:"Instrument Serif",Georgia,serif;--sans:"Instrument Sans",Arial,sans-serif}}
*{{box-sizing:border-box}}html,body{{margin:0}}
body{{background:#e9ebef;font-family:var(--sans);color:var(--deep)}}
@page{{size:A4 landscape;margin:0}}
.sheet{{width:297mm;height:210mm;margin:20px auto;background:#fff;position:relative;
 overflow:hidden;padding:14mm 14mm 12mm 30mm;box-shadow:0 20px 55px rgba(27,42,74,.15)}}
@media print{{.sheet{{margin:0;box-shadow:none;page-break-after:always}}
 .sheet:last-child{{page-break-after:auto}}}}
.snum{{font-size:9px;letter-spacing:.24em;text-transform:uppercase;color:var(--gold);
 font-weight:700;margin:0 0 6px}}
h1{{font-family:var(--serif);font-weight:400;font-size:25px;color:var(--navy);margin:0}}
h1 em{{font-style:italic;color:var(--gold)}}
.under{{width:44px;height:2px;background:var(--gold);margin:9px 0 4px}}
.lead{{font-size:11px;line-height:1.5;color:var(--deep);max-width:150mm;margin:6px 0 0}}
svg{{display:block;margin-top:4px}}
.bl{{font-size:10.5px;font-weight:700;fill:var(--navy)}}
.bn{{font-size:8.4px;fill:var(--grey)}}
.st{{font-size:9.4px;font-weight:700;fill:var(--navy)}}
.ss{{font-size:8px;fill:var(--grey);font-style:italic}}
.ln{{font-size:7.6px;fill:var(--grey);text-anchor:middle}}
.pn{{font-size:9px;font-weight:700;fill:#fff}}
table.d{{width:100%;border-collapse:collapse;margin-top:2px}}
table.d td{{padding:5px 8px 5px 0;border-top:1px solid var(--hair);vertical-align:top;
 font-size:9.6px;line-height:1.42}}
td.dn{{width:16px;color:#fff;font-weight:700;text-align:center}}
td.dn{{position:relative}}
td.dt b{{color:var(--navy);font-size:10px;display:block}}
td.dt i{{font-style:normal;color:var(--grey);font-size:9.2px}}
td.ds{{width:74px;color:var(--gold);font-weight:700;font-size:8.4px;text-transform:uppercase;
 letter-spacing:.1em;text-align:right}}
.pill{{display:inline-block;width:15px;height:15px;border-radius:50%;background:var(--red);
 color:#fff;text-align:center;line-height:15px;font-size:9px;font-weight:700}}
.legend{{margin-top:8px;font-size:8.6px;color:var(--grey);line-height:1.5}}
.legend b{{color:var(--navy)}}
</style></head><body>

<div class="sheet">
  <p class="snum">Planet Fitness Group</p>
  <h1>Current state data architecture, <em>with the defects pinned to it</em></h1>
  <div class="under"></div>
  <p class="lead">Read top to bottom. Solid lines carry data as an application moves it.
    Dashed lines are batch or manual. The numbered markers sit at the stage where each
    defect occurs, so the failure is visible in place rather than listed apart from it.</p>

  <svg width="760" height="640" viewBox="-104 0 880 640">
    <defs><marker id="a" markerWidth="7" markerHeight="7" refX="6" refY="3.5"
      orient="auto"><path d="M0,0 L7,3.5 L0,7 z" fill="#8fa0bd"/></marker></defs>
    {stage_svg()}
    {link_svg()}
    {box_svg()}
    {pin_svg()}
  </svg>

  <p class="legend"><b>Velocity.</b> No real time path exists anywhere in this estate.
    The connector removes manual re entry between Sage and Salesforce, the four named
    flows move inside the application layer, and everything reaching a decision maker is
    aggregated after the fact. Measured reporting latency is <b>J+10 to J+15</b>.</p>
</div>

<div class="sheet">
  <p class="snum">The diagnosis</p>
  <h1>Eight defects, and <em>where each one sits</em></h1>
  <div class="under"></div>
  <p class="lead">Five are transversal, confirmed across all twelve departmental audits.
    Three come from the IT department audit and its critical review.</p>
  <table class="d">{defects}</table>
  <p class="legend" style="margin-top:12px"><b>The one that causes the others.</b>
    Defect 2 is not one problem among eight. Double entry, latency, shadow spreadsheets
    and the absence of catalogue and lineage are all symptoms of the same missing thing:
    there is no place where data lands and is kept before it is looked at. Every other
    fix is cosmetic until something sits between the systems of record and the reporting
    layer.</p>
  <p class="legend"><b>What that means for the roadmap.</b> The flagship use case needs
    historical quotes made queryable before an agent can price anything, which is the
    same deposit. Build it once and defects 1, 2, 4 and 6 are addressed by the same
    asset. Build the agent first and it inherits all of them.</p>
</div>

</body></html>"""

HTML.write_text(html)
subprocess.run(["/usr/bin/google-chrome", "--headless", "--disable-gpu", "--no-sandbox",
                "--no-pdf-header-footer", f"--print-to-pdf={PDF}", f"file://{HTML}"],
               check=True, capture_output=True)
print(f"wrote {PDF.name}")
