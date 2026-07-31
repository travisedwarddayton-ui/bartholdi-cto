#!/usr/bin/env python3
"""CTO debrief, rendered A4 in Bartholdi's own visual system.

Content is derived from Bartholdi.project_documents: 53 documents and 1.15M characters
pulled out of the two Notion spaces and their attachments, cross read against the
conversations corpus. Every figure on these pages traces to a source document, and the
final page names what could not be seen rather than leaving it silent.

Theme lifted from cto_proposal.html: full bleed navy cover, then A4 single column per
Butterick, margins 24mm 46mm 26mm 26mm, a 138mm measure, notes in the wide right
margin, numbered sections with a gold rule, sched tables for dated rows.

Copy rule: no em dashes, no pipes, no hyphens in any visible text.
"""
from __future__ import annotations

import base64
import pathlib
import subprocess

HERE = pathlib.Path(__file__).parent
HTML = HERE / "cto_debrief.html"
PDF = HERE / "Bartholdi_CTO_Debrief_30Jul2026.pdf"
PORTRAIT = base64.b64encode((HERE / "portrait.jpeg").read_bytes()).decode()

CSS = """
:root{--navy:#1b2a4a;--navy2:#243656;--gold:#d4a843;--paper:#fff;--off:#f8f8fa;
  --grey:#6b7280;--hair:#e5e7eb;--red:#8a2f2f;
  --serif:"Instrument Serif",Georgia,"Times New Roman",serif;
  --sans:"Instrument Sans","Helvetica Neue",Arial,sans-serif;}
*{box-sizing:border-box}html,body{margin:0}
body{background:#e9ebef;font-family:var(--sans);color:var(--navy2)}
@page{size:A4;margin:0}
.sheet{width:210mm;height:297mm;margin:22px auto;background:var(--paper);position:relative;
  overflow:hidden;padding:24mm 46mm 26mm 26mm;box-shadow:0 20px 55px rgba(27,42,74,.15)}
@media print{.sheet{margin:0;box-shadow:none;page-break-after:always}
  .sheet:last-child{page-break-after:auto}}
.cover{padding:0;background:var(--navy);color:#fff;display:flex;flex-direction:column;
  justify-content:space-between}
.cover .portrait{position:absolute;right:30mm;top:104mm;width:44mm;height:44mm;
  border-radius:50%;object-fit:cover;box-shadow:0 0 0 1px rgba(212,168,67,.55),0 0 0 7px rgba(255,255,255,.045)}
.cover .inner{padding:34mm 30mm 26mm}
.cover .top{border-top:2px solid var(--gold);padding-top:11px}
.cover .kick{font-size:10px;letter-spacing:.26em;text-transform:uppercase;color:var(--gold);
  font-weight:600;margin:0}
.cover h1{font-family:var(--serif);font-weight:400;font-size:50px;line-height:1.06;
  margin:40mm 0 0;color:#fff}
.cover .org{font-size:12px;letter-spacing:.3em;text-transform:uppercase;color:#fff;
  font-weight:600;margin:18px 0 0}
.cover .said{font-family:var(--serif);font-style:italic;font-size:22px;line-height:1.35;
  color:var(--gold);margin:24px 0 0;max-width:24ch}
.cover .foot{display:grid;grid-template-columns:1fr 1fr;gap:26px;
  border-top:1px solid #ffffff26;padding-top:16px;margin:0 30mm 30mm}
.cover .foot .l{font-size:9px;letter-spacing:.2em;text-transform:uppercase;color:#ffffff73;
  font-weight:600;margin:0 0 6px}
.cover .foot .v{font-size:12.5px;line-height:1.5;color:#fff;margin:0}
.cover .foot .v span{color:#ffffffb3}
.folio{position:absolute;left:26mm;right:46mm;bottom:13mm;display:flex;
  justify-content:space-between;border-top:1px solid var(--hair);padding-top:7px;
  font-size:8.6px;letter-spacing:.13em;text-transform:uppercase;color:var(--grey)}
.folio b{color:var(--navy);font-weight:600}
.snum{font-size:9.5px;letter-spacing:.24em;text-transform:uppercase;color:var(--gold);
  font-weight:700;margin:0 0 9px}
h2{font-family:var(--serif);font-weight:400;font-size:26px;line-height:1.15;color:var(--navy);
  margin:0 0 3px}
h2 em{font-style:italic;color:var(--gold)}
.under{width:46px;height:2px;background:var(--gold);margin:11px 0 15px}
p{margin:0;font-size:13.6px;line-height:1.55;color:var(--navy2)}
p+p{margin-top:10px}
b,strong{color:var(--navy);font-weight:600}
h3{font-size:12.5px;font-weight:700;color:var(--navy);margin:17px 0 6px}
h3 span{color:var(--gold);font-family:var(--serif);font-weight:400;font-size:15px;margin-right:8px}
.disp{margin:14px 0;padding-top:10px;border-top:1px solid var(--gold)}
.disp p{font-family:var(--serif);font-size:19px;line-height:1.34;color:var(--navy)}
.disp p em{font-style:italic;color:var(--gold)}
.note{float:right;width:33mm;margin-right:-39mm;margin-top:4px;margin-bottom:8px;
  font-size:9.2px;line-height:1.5;color:var(--grey);font-style:italic}
.note b{display:block;font-style:normal;font-weight:700;color:var(--navy);font-size:8px;
  letter-spacing:.14em;text-transform:uppercase;margin-top:6px}
table.pay{width:100%;border-collapse:collapse;margin-top:12px}
table.pay td{font-size:12.4px;line-height:1.5;padding:8px 12px 8px 0;
  border-top:1px solid var(--hair);vertical-align:baseline}
table.pay td.k{color:var(--navy);font-weight:700;width:38%}
table.pay td.n{text-align:right;padding-right:0;white-space:nowrap;font-family:var(--serif);
  font-size:17px;color:var(--navy)}
table.pay tr.hot td{border-top:2px solid var(--red)}
table.pay tr.hot td.n,table.pay tr.hot td.k{color:var(--red)}
table.sched{width:100%;border-collapse:collapse;margin-top:8px}
table.sched td{padding:9px 12px 9px 0;border-top:1px solid var(--hair);vertical-align:baseline;
  font-size:12.4px;line-height:1.48}
table.sched td.d{width:30mm;white-space:nowrap;font-family:var(--serif);font-size:14px;
  color:var(--gold);line-height:1.2}
table.sched td b{color:var(--navy);font-weight:700}
.rl{margin-top:11px;padding-left:26px;text-indent:-26px;font-size:13px;line-height:1.5}
.rl .n{font-family:var(--serif);font-size:15px;color:var(--gold);margin-right:10px}
.rl b{color:var(--navy);font-weight:700}
.src{margin-top:14px;padding-top:9px;border-top:1px solid var(--hair);font-size:10px;
  color:var(--grey);line-height:1.5}
"""

def folio(n):
    return (f'<div class="folio"><span><b>CTO debrief</b> &middot; Bartholdi, '
            f'30 July 2026</span><span>{n:02d}</span></div>')

html = f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<title>CTO Debrief, Bartholdi, 30 July 2026</title><style>{CSS}</style></head><body>

<div class="sheet cover">
  <img class="portrait" alt="Travis Dayton" src="data:image/jpeg;base64,{PORTRAIT}">
  <div class="inner">
    <div class="top"><p class="kick">Incoming technology leadership</p></div>
    <h1>State of the<br>engagements</h1>
    <p class="org">Bartholdi Labs &middot; Letztec Group</p>
    <p class="said">What is committed, what is delivered, and what is now out of term.</p>
  </div>
  <div class="foot">
    <div><p class="l">Prepared by</p>
      <p class="v">Travis Dayton<br><span>Barcelona</span></p></div>
    <div><p class="l">As at</p>
      <p class="v">30 July 2026<br><span>Strictly confidential</span></p></div>
  </div>
</div>

<div class="sheet">
  <p class="snum">01 The contractual position</p>
  <h2>The flagship contract is <em>out of term</em></h2>
  <div class="under"></div>
  <p class="note">No signed extension appears anywhere in the corpus. Absence of evidence,
    not evidence of absence, but it is the first thing to establish.<b>Verify first</b></p>
  <p>Planet Fitness Group is the engagement. Letztec contracting from Luxembourg to a
    French client, reverse charge VAT, signed as a mission of financial structuring and
    process optimisation, version 2 dated 19 April 2026.</p>
  <table class="pay">
    <tr><td class="k">Fee, fixed</td><td class="n">60 000 &euro; HT</td></tr>
    <tr><td class="k">Expenses, capped</td><td class="n">5%</td></tr>
    <tr><td class="k">Duration, firm</td><td class="n">12 weeks</td></tr>
    <tr><td class="k">Start, conditional on deposit and data access</td><td class="n">4 May 2026</td></tr>
    <tr class="hot"><td class="k">Term ended</td><td class="n">27 July 2026</td></tr>
    <tr class="hot"><td class="k">Extension window closed</td><td class="n">12 July 2026</td></tr>
    <tr><td class="k">Additional days, Director then Mentor</td><td class="n">1 500 &euro; &middot; 1 200 &euro;</td></tr>
  </table>
  <p style="margin-top:12px">Extension required a written avenant at least fifteen days
    before expiry. On <b>24 July</b> the team was still chasing the client for steering
    committee availability, so the engagement has run past term with the extension
    mechanism already lapsed.</p>
  <p>Two further terms matter to anyone joining. Non solicitation binds both parties for
    <b>twenty four months</b> after the contract ends, with a penalty of twelve months of
    the person's gross remuneration. Deliverables transfer to the client conditionally,
    with pre existing elements expressly retained.</p>
  <div class="disp"><p>Establishing whether this is expired, extended or in tacit
    continuation is the <em>first decision</em>. Everything else depends on the answer.</p></div>
  {folio(1)}
</div>

<div class="sheet">
  <p class="snum">02 Delivery against the promise</p>
  <h2>Analysis is complete. <em>Production is not.</em></h2>
  <div class="under"></div>
  <p class="note">The production promise sits in the programme deck rather than in the
    contract, whose three deliverables are documents. That distinction matters before
    anyone renegotiates.<b>Deck versus contract</b></p>
  <p>The programme sold to the client committed to four sequenced deliverables and,
    explicitly, to one concrete deliverable <b>in production before the programme ended</b>.</p>
  <table class="sched">
    <tr><td class="d">J0 to J15</td><td><b>Awareness.</b> Two sessions, all staff and
      executive committee.</td></tr>
    <tr><td class="d">J15 to J45</td><td><b>Automation recommendations.</b> Fifteen days
      of interviews across Supply Chain and IT, and a prioritised plan.</td></tr>
    <tr><td class="d">J30 to J85</td><td><b>Into production.</b> One to two automations
      selected, designed, deployed and measured in a real environment.</td></tr>
    <tr><td class="d">J45 to J90</td><td><b>Target architecture.</b> Data, tooling and
      scale without incurring debt.</td></tr>
  </table>
  <h3><span>i</span>What was delivered, and it is substantial</h3>
  <p>Twelve departmental audits plus the IT department audit and a critical review of it.
    Twenty eight AI use cases mapped and benchmarked against sector players. A Pareto
    scoring across five axes reducing to six initiatives carrying eighty percent of the
    impact. The recommendation is a club concierge agent, pitched as replicable across
    2 500 clubs in 48 countries.</p>
  <h3><span>ii</span>Where it stopped</h3>
  <p>The two workstreams were <b>confirmed as priorities on 23 July</b>, four days before
    the term ended. On 24 July the team was preparing a criteria table to help the client
    choose a third. Nothing in the corpus shows anything running in production.</p>
  <div class="disp"><p>The gap is not analysis. It is the distance between a
    prioritised plan and <em>running code</em>.</p></div>
  {folio(2)}
</div>

<div class="sheet">
  <p class="snum">03 Technical position</p>
  <h2>The validation gate exists, and it is <em>unmanned</em></h2>
  <div class="under"></div>
  <p class="note">Written internally on 30 June, a month before the seat was offered.
    <b>Already their process</b></p>
  <p>The internal position is already explicit: <b>systematic CTO validation before any
    development</b>, on two non negotiable criteria. First, durability and compatibility
    with the client's existing architecture and future projects. Second, control of
    operating cost, because token consumption is recurring and has to be anticipated and
    documented from the outset. The stated goal is a knowledge base of target
    architectures.</p>
  <p>That gate is currently open while development proceeds through it.</p>
  <h3><span>i</span>The open decision</h3>
  <p>Whether to recommend the partner agentic platform to the client, and whether to build
    on it, are being treated as one question when they are two. Its stated advantages are
    cheaper tokens, an agent marketplace and sovereign multi model hosting. The client's
    IT lead moved from sceptical to open, and as of 23 July <b>had still not received his
    access</b>.</p>
  <h3><span>ii</span>The debt already taken</h3>
  <p>Supply Chain was assessed at <b>zero process maturity</b>, its director two months in
    post with no specification and scattered data. The internal verdict was that you
    cannot automate what is not dry. The agreed workaround was quick and dirty build
    rather than middleware, which is a deliberate debt decision taken under schedule
    pressure and is now inherited.</p>
  <h3><span>iii</span>The client estate</h3>
  <p>Salesforce at the centre of the information system, Sage 100 hosted internally, joined
    by a third party connector. Roughly ten WordPress sites and a PHP back office. <b>Power
    BI serving as the de facto warehouse.</b> An IT team of eight, two of them Salesforce
    administrators.</p>
  {folio(3)}
</div>

<div class="sheet">
  <p class="snum">04 Consortium economics</p>
  <h2>What a day costs, <em>by seat</em></h2>
  <div class="under"></div>
  <p class="note">Delivery is subcontracted at a rate the contract already prices, so the
    margin is set by who validates rather than who builds.<b>Where margin lives</b></p>
  <p>Three partners carry delivery alongside Bartholdi: an agentic platform vendor, an
    outsourcing plateau, and an external technical resource acting for both.</p>
  <table class="pay">
    <tr><td class="k">Client contract, Director day</td><td class="n">1 500 &euro; HT</td></tr>
    <tr><td class="k">Client contract, Mentor day</td><td class="n">1 200 &euro; HT</td></tr>
    <tr><td class="k">Outsourced developer day</td><td class="n">600 &euro; HT</td></tr>
    <tr><td class="k">Governance uplift on outsourced work</td><td class="n">15%</td></tr>
    <tr><td class="k">Half a dedicated engineer, three months</td><td class="n">20 700 &euro; HT</td></tr>
    <tr><td class="k">One dedicated engineer, three months</td><td class="n">41 400 &euro; HT</td></tr>
  </table>
  <p style="margin-top:12px">The outsourcing runs a year with a three month minimum
    commitment, adjustable monthly, with a weekly checkpoint and a monthly steering
    committee.</p>
  <h3><span>i</span>In flight</h3>
  <p class="rl"><span class="n">i</span><b>First upsell.</b> Data quality and commercial
    discipline on the CRM. A baseline of the cost of overstocking and of a pipeline running
    at sixty percent reliability, expired opportunity alerts, and process recommendations.
    To be presented to the client as a prerequisite rather than an option.</p>
  <p class="rl"><span class="n">ii</span><b>Steering committee not yet scheduled</b>,
    blocked on client availability since at least 24 July.</p>
  <p class="rl"><span class="n">iii</span><b>Junior commercial hire</b> for the southern
    region, freelance first, to build the portfolio.</p>
  {folio(4)}
</div>

<div class="sheet">
  <p class="snum">05 First moves</p>
  <h2>Three things this <em>week</em></h2>
  <div class="under"></div>
  <p class="rl"><span class="n">1</span><b>Establish the contractual position.</b> Expired,
    extended, or in tacit continuation. Nobody is going to volunteer it, and every other
    decision is downstream of the answer.</p>
  <p class="rl"><span class="n">2</span><b>Reconcile the production commitment.</b> If the
    programme promised something running and nothing is running, that needs an answer
    before the steering committee rather than during it.</p>
  <p class="rl"><span class="n">3</span><b>Take the validation gate.</b> It exists, it is
    written down, it is unmanned, and development is passing through it. It is also the
    cheapest available demonstration of what the seat is for.</p>

  <div class="disp"><p>The engagement did not fail on capability. It ran out of
    <em>term</em> while the analysis was still converting into software.</p></div>

  <p class="snum" style="margin-top:26px">What I cannot see</p>
  <p>Named rather than left silent, on the principle that a baseline is only as good as
    its stated gaps.</p>
  <p class="rl"><span class="n">i</span>One supply chain process document is an image with
    no text layer, so its content is absent from the corpus until it is read visually.</p>
  <p class="rl"><span class="n">ii</span><b>No invoices or payment records anywhere</b>, so
    whether the fee was collected cannot be answered from these sources.</p>
  <p class="rl"><span class="n">iii</span>No signed extension, which is absence of evidence
    rather than evidence of absence.</p>
  <p class="rl"><span class="n">iv</span>The internal space yielded <b>no financial
    statements</b>, so group runway is not answerable from this corpus.</p>

  <p class="src">Derived from 53 documents and 1 145 743 characters held in the group
    knowledge base, taken from two shared workspaces and their attachments and cross read
    against the message corpus. Every figure above traces to a source document.</p>
  {folio(5)}
</div>

</body></html>"""

HTML.write_text(html)
subprocess.run(["/usr/bin/google-chrome", "--headless", "--disable-gpu", "--no-sandbox",
                "--no-pdf-header-footer", f"--print-to-pdf={PDF}", f"file://{HTML}"],
               check=True, capture_output=True)
print(f"wrote {PDF.name}")
