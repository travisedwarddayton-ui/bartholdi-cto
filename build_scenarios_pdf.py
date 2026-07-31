#!/usr/bin/env python3
"""Revised CTO terms, three scenarios, in the proposal's own theme.

Requested by Francois: three scenarios to review and approve.

INVOICED, not salaried. That one word removes the whole employment apparatus: no
gross figures, no social charges, no January review, no bonus on the same basis as
other officers. A contract of services and a share, nothing else. It also removes
their loaded cost counter, since an invoice is the number they pay.

Fixed and identical in every column, so none can be traded away by choosing one:
  6,000 due at signing
  6,000 a month to start
  2.5% of what the book collects

The only thing that moves between columns is how fast the monthly figure climbs to
10,000. One axis, and the choice says what they believe about the backlog.

Steps count in MONTHS FROM START, never named calendar months. The earlier draft said
"August to November", so any delay in signing quietly shortened the bridge or pushed
the step, in their favour, with neither side deciding to.

Theme lifted from cto_proposal.html: full bleed navy cover, then A4 single column per
Butterick, margins 24mm 46mm 26mm 26mm, 138mm measure, notes in the wide right margin.
The bank panel is the same block as the sent proposal.

Copy rule: no em dashes, no pipes, no hyphens in any visible text.
"""
from __future__ import annotations

import base64
import pathlib
import re
import subprocess

HERE = pathlib.Path(__file__).parent
HTML = HERE / "cto_scenarios.html"
PDF = HERE / "Travis_Dayton_CTO_Scenarios_Bartholdi.pdf"
PORTRAIT = base64.b64encode((HERE / "portrait.jpeg").read_bytes()).decode()

# Bank details are read from the sent proposal rather than retyped here, so the account
# identifiers live in exactly one place and cannot drift between the two documents.
_src = (HERE / "cto_proposal.html").read_text()
BANK = re.search(r'<div class="bank">.*?</div>', _src, re.S).group(0)

SC = [
    dict(k="A", name="Deferred", tone="",
         ramp=[("6,000", "months 1 to 6"), ("8,000", "months 7 to 12"),
               ("10,000", "from the 13th")], six="24,000"),
    dict(k="B", name="Even", tone="",
         ramp=[("6,000", "months 1 to 4"), ("8,500", "months 5 to 9"),
               ("10,000", "from the 10th")], six="19,000"),
    dict(k="C", name="Certain", tone="two",
         ramp=[("6,000", "months 1 to 2"), ("10,000", "from the 3rd")], six="8,000"),
]

heads = "".join(f'<th class="o {s["tone"]}"><span>{s["name"]}</span>{s["k"]}</th>' for s in SC)
ramp = "".join(
    "<td>" + "".join(f'<span class="st"><b>{a}</b><i>{w}</i></span>' for a, w in s["ramp"])
    + "</td>" for s in SC)
six = "".join(f'<td class="hi"><b>{s["six"]}</b></td>' for s in SC)
same = lambda v: "".join(f'<td class="hi"><b>{v}</b></td>' for _ in SC)

html = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<title>Chief Technology Officer, Bartholdi Tech. Three scenarios.</title>
<style>
:root{{
  --navy:#1b2a4a; --navy2:#243656; --gold:#d4a843;
  --paper:#fff; --grey:#6b7280; --hair:#e5e7eb;
  --serif:"Instrument Serif",Georgia,"Times New Roman",serif;
  --sans:"Instrument Sans","Helvetica Neue",Arial,sans-serif;
}}
*{{box-sizing:border-box}}
html,body{{margin:0}}
body{{background:#e9ebef;font-family:var(--sans);color:var(--navy2)}}
@page{{size:A4;margin:0}}
.sheet{{width:210mm;height:297mm;margin:22px auto;background:var(--paper);
  position:relative;overflow:hidden;padding:24mm 46mm 26mm 26mm;
  box-shadow:0 1px 2px rgba(27,42,74,.06),0 20px 55px rgba(27,42,74,.15)}}
@media print{{.sheet{{margin:0;box-shadow:none;page-break-after:always}}
  .sheet:last-child{{page-break-after:auto}}}}

.cover{{padding:0;background:var(--navy);color:#fff;
  display:flex;flex-direction:column;justify-content:space-between}}
.cover .portrait{{position:absolute;right:30mm;top:104mm;width:44mm;height:44mm;
  border-radius:50%;object-fit:cover;display:block;
  box-shadow:0 0 0 1px rgba(212,168,67,.55),0 0 0 7px rgba(255,255,255,.045)}}
.cover .inner{{padding:34mm 30mm 26mm}}
.cover .top{{border-top:2px solid var(--gold);padding-top:11px}}
.cover .kick{{font-size:10px;letter-spacing:.26em;text-transform:uppercase;
  color:var(--gold);font-weight:600;margin:0}}
.cover h1{{font-family:var(--serif);font-weight:400;font-size:52px;line-height:1.05;
  letter-spacing:-.01em;margin:44mm 0 0;color:#fff}}
.cover .org{{font-size:12px;letter-spacing:.3em;text-transform:uppercase;
  color:#fff;font-weight:600;margin:18px 0 0}}
.cover .said{{font-family:var(--serif);font-style:italic;font-size:24px;
  line-height:1.35;color:var(--gold);margin:26px 0 0;max-width:22ch}}
.cover .foot{{display:grid;grid-template-columns:1fr 1fr;gap:26px;
  border-top:1px solid #ffffff26;padding-top:16px;margin:0 30mm 30mm}}
.cover .foot .l{{font-size:9px;letter-spacing:.2em;text-transform:uppercase;
  color:#ffffff73;font-weight:600;margin:0 0 6px}}
.cover .foot .v{{font-size:12.5px;line-height:1.5;color:#fff;margin:0}}
.cover .foot .v span{{color:#ffffffb3}}

.folio{{position:absolute;left:26mm;right:46mm;bottom:13mm;
  display:flex;justify-content:space-between;align-items:baseline;
  border-top:1px solid var(--hair);padding-top:7px;
  font-size:8.6px;letter-spacing:.13em;text-transform:uppercase;color:var(--grey)}}
.folio b{{color:var(--navy);font-weight:600}}

.snum{{font-size:9.5px;letter-spacing:.24em;text-transform:uppercase;
  color:var(--gold);font-weight:700;margin:0 0 9px}}
h2{{font-family:var(--serif);font-weight:400;font-size:27px;line-height:1.15;
  letter-spacing:-.008em;color:var(--navy);margin:0 0 3px}}
h2 em{{font-style:italic;color:var(--gold)}}
.under{{width:46px;height:2px;background:var(--gold);margin:12px 0 17px}}
p{{margin:0;font-size:14.6px;line-height:1.55;color:var(--navy2)}}
b,strong{{color:var(--navy);font-weight:600}}

.disp{{margin:18px 0 0;padding-top:11px;border-top:1px solid var(--gold)}}
.disp p{{font-family:var(--serif);font-size:21px;line-height:1.32;color:var(--navy);margin:0}}
.disp p em{{font-style:italic;color:var(--gold)}}

.note{{float:right;width:33mm;margin-right:-39mm;margin-top:4px;margin-bottom:8px;
  font-size:9.4px;line-height:1.5;color:var(--grey);font-style:italic}}
.note b{{display:block;font-style:normal;font-weight:700;color:var(--navy);
  font-size:8px;letter-spacing:.14em;text-transform:uppercase;margin-top:6px}}

table.opt{{width:100%;border-collapse:collapse;margin-top:6px}}
table.opt th{{font-size:8.6px;letter-spacing:.15em;text-transform:uppercase;font-weight:700;
  text-align:left;padding:0 12px 8px 0;color:var(--grey);vertical-align:bottom}}
table.opt th.o{{color:var(--navy);border-bottom:2px solid var(--navy);width:24%}}
table.opt th.o span{{display:block;font-family:var(--serif);font-size:17px;letter-spacing:0;
  text-transform:none;font-weight:400;color:var(--navy);margin-bottom:4px}}
table.opt th.o.two span{{color:var(--gold)}}
table.opt td{{font-size:12.6px;line-height:1.5;color:var(--navy2);padding:11px 12px 11px 0;
  border-top:1px solid var(--hair);vertical-align:top}}
table.opt td:last-child{{padding-right:0}}
table.opt td.k{{color:var(--navy);font-weight:700;font-size:11.6px;width:28%}}
table.opt td.k i{{display:block;font-style:normal;font-weight:400;font-size:10px;
  color:var(--grey);margin-top:2px}}
table.opt td b{{color:var(--navy);font-weight:700}}
table.opt td.hi b{{font-family:var(--serif);font-size:20px;color:var(--navy);
  font-weight:400;line-height:1.1}}
table.opt td .st{{display:block;margin-bottom:9px}}
table.opt td .st:last-child{{margin-bottom:0}}
table.opt td .st b{{display:block;font-family:var(--serif);font-weight:400;font-size:17px;
  color:var(--navy);line-height:1.1}}
table.opt td .st i{{display:block;font-style:normal;font-size:9.6px;color:var(--grey);
  letter-spacing:.03em;margin-top:2px}}
table.opt tr.fix td{{background:#fafbfc}}
table.opt tr.tot td{{border-top:2px solid var(--navy);border-bottom:1px solid var(--hair)}}
table.opt tr.tot td.hi b{{color:var(--gold)}}

table.sched{{width:100%;border-collapse:collapse;margin-top:10px}}
table.sched td{{padding:11px 14px 11px 0;border-top:1px solid var(--hair);
  vertical-align:baseline;font-size:12.8px;line-height:1.5;color:var(--navy2)}}
table.sched td:last-child{{padding-right:0}}
table.sched td.d{{width:31mm;white-space:nowrap;font-family:var(--serif);font-size:15px;
  color:var(--gold);line-height:1.2}}
table.sched td b{{color:var(--navy);font-weight:700}}
table.sched td a.ev{{color:var(--gold);font-weight:700;text-decoration:none;
  border-bottom:1px solid rgba(212,168,67,.45);white-space:nowrap}}
.terms{{margin-top:18px;padding-top:12px;border-top:1px solid var(--hair);
  font-size:11.4px;line-height:1.6;color:var(--grey)}}
.terms b{{color:var(--navy2);font-weight:700}}
.rl{{margin-top:13px;padding-left:26px;text-indent:-26px;font-size:13.4px;
  line-height:1.5;color:var(--navy2)}}
.rl .n{{font-family:var(--serif);font-size:15px;color:var(--gold);margin-right:10px}}
.rl b{{color:var(--navy);font-weight:700}}

.bank{{margin-top:10px;border-top:1px solid var(--hair);border-bottom:1px solid var(--hair);
  padding:12px 0;display:grid;grid-template-columns:auto 1fr;column-gap:20px;row-gap:7px}}
.bank .bl{{font-size:8.4px;letter-spacing:.14em;text-transform:uppercase;color:var(--grey);
  font-weight:700;padding-top:3px;white-space:nowrap}}
.bank .bv{{font-size:11.8px;color:var(--navy);font-weight:600;line-height:1.4}}
.sign{{margin-top:20px;padding-top:10px;border-top:1px solid var(--hair);
  font-size:13.6px;color:var(--navy)}}
</style></head><body>

<div class="sheet cover">
  <img class="portrait" alt="Travis Dayton" src="data:image/jpeg;base64,{PORTRAIT}">
  <div class="inner">
    <div class="top"><p class="kick">Revised terms for the role of</p></div>
    <h1>Chief Technology<br>Officer</h1>
    <p class="org">Bartholdi Tech</p>
    <p class="said">Three scenarios. One floor.</p>
  </div>
  <div class="foot">
    <div><p class="l">Prepared for</p>
      <p class="v">Fran&ccedil;ois Hoehlinger<br><span>Founder, Bartholdi Labs</span></p></div>
    <div><p class="l">Prepared by</p>
      <p class="v">Travis Dayton<br><span>Barcelona</span><br>
        <span>30 July 2026 &middot; Confidential</span></p></div>
  </div>
</div>

<div class="sheet">
  <p class="snum">01 What is already on the table</p>
  <h2>Three live cases, <em>one pattern</em></h2>
  <div class="under"></div>

  <p>Three things are in front of us this month. Any one of them can be built.</p>

  <table class="sched">
    <tr><td class="d">Planet Fitness</td>
      <td>Transport and installation costed by hand, the history scattered across chats
        and PDFs. Needs the quotes made queryable, then an agent that collects carrier
        prices on its own so pricing runs off the market and not off memory.
        <b>One and a half to two weeks, on the estimate I gave Rafael.</b></td></tr>
    <tr><td class="d">Alejandro<br>10 August</td>
      <td>Signals from several sources, per postcode, per square metre, per building
        type, landing in something that supports a buy decision rather than describing
        the past. <b>Built, and running against a live corpus:</b>
        <a class="ev" href="https://bri.realtimedata.ai/login">bri.realtimedata.ai</a></td></tr>
    <tr><td class="d">Qytos</td>
      <td>The India subcontract ends and the work has to land somewhere that clears a
        European procurement review. <b>That is a subprocessor and transfer problem
        before it is an engineering one.</b></td></tr>
  </table>

  <div class="disp"><p>Three patterns cover all three. Grounded answers over a document
    estate. An agent that acts and <em>stops when it is unsure</em>. Reconciliation
    across systems that disagree.</p></div>

  <div class="folio"><span><b>Travis Dayton</b> &middot; Chief Technology Officer,
    Bartholdi Tech</span><span>01</span></div>
</div>

<div class="sheet">
  <p class="snum">02 The terms</p>
  <h2>Three scenarios, <em>one floor</em></h2>
  <div class="under"></div>

  <p class="note">Three rows are fixed in every column, so none of them can be traded
    away by choosing one.<b>What does not move</b></p>

  <p>Three rows are the same in every column. Only the climb to 10,000 moves, and with it how much of the full rate I hold back while the backlog converts.</p>

  <table class="opt">
    <tr><th></th>{heads}</tr>
    <tr class="fix"><td class="k">Due at signing</td>{same("6,000")}</tr>
    <tr><td class="k">Invoiced monthly<i>counted in months from start</i></td>{ramp}</tr>
    <tr class="fix"><td class="k">Share of what the book collects<i>existing backlog included</i></td>{same("2.5%")}</tr>
    <tr class="tot"><td class="k">What I carry<i>against the full rate, first six months</i></td>{six}</tr>
  </table>


  <p class="terms">Invoiced monthly in advance. If a month is not paid, work pauses;
    nothing accrues and nothing is chased. Steps count in months from start, not in
    calendar months. The share is on cash collected, not on contract value, and covers
    engagements I sourced or worked on before the start date. A statement each month
    shows what collected and how the figure was reached.</p>

  <div class="folio"><span><b>Travis Dayton</b> &middot; Chief Technology Officer,
    Bartholdi Tech</span><span>02</span></div>
</div>


<div class="sheet">
  <p class="snum">03 Payment</p>
  <h2>Where it <em>settles</em></h2>
  <div class="under"></div>

  <p class="note">An ordinary SEPA transfer at your end, in euro, no correspondent bank
    and no foreign exchange.<b>Nothing unusual</b></p>

  <p>Invoiced in euro and paid to a Belgian account.</p>

  {BANK}

  <div class="folio"><span><b>Travis Dayton</b> &middot; Chief Technology Officer,
    Bartholdi Tech</span><span>03</span></div>
</div>

</body></html>"""

HTML.write_text(html)
subprocess.run([
    "/usr/bin/google-chrome", "--headless", "--disable-gpu", "--no-sandbox",
    "--no-pdf-header-footer", f"--print-to-pdf={PDF}", f"file://{HTML}",
], check=True, capture_output=True)
print(f"wrote {HTML.name} and {PDF.name}")
