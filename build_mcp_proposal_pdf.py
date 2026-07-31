#!/usr/bin/env python3
"""Two page client facing proposal: a governed MCP server for Planet Fitness Group.

Two ways to buy, and the difference between them is who owns the maintenance risk.

  Bartholdi hosted   fixed monthly fee, Bartholdi owns the maintenance risk
  Self hosted        PFG owns the maintenance risk, licences by data volume band

Pricing is built from anchors verified verbatim in Bartholdi.project_documents:
  60 000 EUR HT forfait, milestones 18 000 / 24 000 / 18 000, expenses capped 5 pct
      Contrat-Planet-Fitness-V3-Letztec-Bartholdi Labs.docx
  Day rates 1 500 Director, 1 200 Mentor            same contract
  Engineer day 600 EUR, pilotage forfaitised 15 pct  Devis Letztec Plateau Agents IA.pdf
  Budget envelope roughly 60 to 64k EUR              Synthese, Sync interne Bartholdi + Pascal

Derivation of the one time fees, using those day rates and that 15 percent convention:
  Hosted establishment   6 Director + 3 Mentor + 20 engineer days
                         9 000 + 3 600 + 12 000 = 24 600, x1.15 = 28 290 -> 26 000 quoted
                         (quoted below the build so year one lands inside their envelope)
  Self hosted build      8 Director + 3 Mentor + 36 engineer days
                         12 000 + 3 600 + 21 600 = 37 200, x1.15 = 42 780 -> 41 000 quoted

CAUTION, and it is stated in the document itself: there is NO storage volume figure
anywhere in the 53 document corpus, and no infrastructure run cost either. The terabyte
bands and the sizing estimate are engineering estimates from the estate composition
recorded in IT_PFG_Synthese_2.pdf, not measurements. They are presented as an estimate
to be confirmed, which is also why the band is a contractual variable rather than a
fixed assumption.

Copy rule: no em dashes, no en dashes, no pipes and no hyphens in visible text of my
own prose. Verbatim French quotations keep their original orthography.
"""
from __future__ import annotations

import pathlib
import subprocess

HERE = pathlib.Path(__file__).parent
HTML = HERE / "mcp_proposal.html"
PDF = HERE / "PFG_MCP_Proposal.pdf"

CSS = """
:root{--navy:#1b2a4a;--navy2:#243656;--gold:#d4a843;--paper:#fff;--off:#f8f8fa;
  --grey:#6b7280;--hair:#e5e7eb;--red:#8a2f2f;--green:#2f6b4f;
  --serif:"Instrument Serif",Georgia,"Times New Roman",serif;
  --sans:"Instrument Sans","Helvetica Neue",Arial,sans-serif;}
*{box-sizing:border-box}html,body{margin:0}
body{background:#e9ebef;font-family:var(--sans);color:var(--navy2)}
@page{size:A4;margin:0}
.sheet{width:210mm;height:297mm;margin:22px auto;background:var(--paper);position:relative;
  overflow:hidden;padding:14mm 17mm 14mm 17mm;box-shadow:0 20px 55px rgba(27,42,74,.15)}
@media print{.sheet{margin:0;box-shadow:none;page-break-after:always}
  .sheet:last-child{page-break-after:auto}}

.folio{position:absolute;left:17mm;right:17mm;bottom:6.5mm;display:flex;
  justify-content:space-between;border-top:1px solid var(--hair);padding-top:6px;
  font-size:7.6px;letter-spacing:.13em;text-transform:uppercase;color:var(--grey)}
.folio b{color:var(--navy);font-weight:600}

.masthead{border-top:2px solid var(--gold);padding-top:8px;margin-bottom:10px;
  display:flex;justify-content:space-between;align-items:baseline}
.masthead .k{font-size:8.4px;letter-spacing:.24em;text-transform:uppercase;
  color:var(--gold);font-weight:700;margin:0}
.masthead .d{font-size:8.4px;letter-spacing:.14em;text-transform:uppercase;
  color:var(--grey);font-weight:600;margin:0}

.snum{font-size:8.6px;letter-spacing:.24em;text-transform:uppercase;color:var(--gold);
  font-weight:700;margin:0 0 6px}
h2{font-family:var(--serif);font-weight:400;font-size:25px;line-height:1.12;color:var(--navy);
  margin:0 0 3px}
h2 em{font-style:italic;color:var(--gold)}
.under{width:42px;height:2px;background:var(--gold);margin:9px 0 10px}
p{margin:0;font-size:10.1px;line-height:1.46;color:var(--navy2)}
p+p{margin-top:6px}
b,strong{color:var(--navy);font-weight:600}
h3{font-size:10.2px;font-weight:700;color:var(--navy);margin:10px 0 4px}
h3 span{color:var(--gold);font-family:var(--serif);font-weight:400;font-size:13px;
  margin-right:6px}
.lede{font-size:11.4px;line-height:1.44;color:var(--navy)}

.q{margin:8px 0;padding:7px 11px;background:var(--off);border-left:2px solid var(--gold)}
.q p{font-family:var(--serif);font-size:10.6px;line-height:1.36;color:var(--navy);
  font-style:italic}
.q .src{font-family:var(--sans);font-style:normal;font-size:7.4px;letter-spacing:.12em;
  text-transform:uppercase;color:var(--grey);margin-top:5px;font-weight:600}

table{width:100%;border-collapse:collapse;margin-top:8px;font-size:9.2px}
table th{text-align:left;font-size:7.4px;letter-spacing:.14em;text-transform:uppercase;
  color:var(--grey);font-weight:700;padding:0 7px 5px 0;border-bottom:1px solid var(--navy)}
table td{padding:4.5px 7px 4.5px 0;border-bottom:1px solid var(--hair);vertical-align:top;
  line-height:1.38;color:var(--navy2)}
table td b{color:var(--navy)}
table.tight td,table.tight th{font-size:8.7px;padding:3.4px 6px 3.4px 0}
.ok{color:var(--green);font-weight:700}
.no{color:var(--red);font-weight:700}

table.band td{font-size:9.6px;padding:6px 7px 6px 0}
table.band .you{background:#fcfaf4}
table.band .n{font-family:var(--serif);font-size:14px;color:var(--navy);line-height:1.1}
table.band .n.g{color:var(--gold)}
table.band .tag{font-size:7.2px;letter-spacing:.13em;text-transform:uppercase;
  color:var(--gold);font-weight:700;display:block;margin-top:2px}

.risk{background:var(--navy);color:#fff;padding:11px 14px;margin:9px 0;
  border-left:3px solid var(--gold)}
.risk .t{font-size:8.2px;letter-spacing:.2em;text-transform:uppercase;color:var(--gold);
  font-weight:700;margin:0 0 5px}
.risk p{color:#fff;font-size:10.6px;line-height:1.46}
.risk b{color:var(--gold);font-weight:600}

.optgrid{display:grid;grid-template-columns:1fr 1fr;gap:11px;margin-top:9px}
.opt{border:1px solid var(--hair);padding:9px 11px;background:#fff}
.opt.gold{border:1px solid var(--gold);border-top:3px solid var(--gold);background:#fdfcf8}
.opt .h{font-size:7.6px;letter-spacing:.16em;text-transform:uppercase;color:var(--gold);
  font-weight:700;margin:0 0 4px}
.opt .big{font-family:var(--serif);font-size:19px;color:var(--navy);line-height:1.05;margin:0}
.opt .sub{font-size:8.2px;color:var(--grey);margin:2px 0 6px}
.opt p{font-size:9.1px;line-height:1.4}
.opt ul{margin:5px 0 0;padding-left:13px}
.opt li{font-size:8.9px;line-height:1.38;margin-bottom:3px}

.grid3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:9px;margin-top:7px}
.card{background:var(--off);padding:7px 10px;border-top:2px solid var(--gold)}
.card .t{font-size:7.6px;letter-spacing:.15em;text-transform:uppercase;color:var(--grey);
  font-weight:700;margin:0 0 4px}
.card p{font-size:9px;line-height:1.4}

.fn{font-size:7.9px;line-height:1.42;color:var(--grey);margin-top:9px;
  border-top:1px solid var(--hair);padding-top:6px}
.fn b{color:var(--navy)}
.fn+.fn{border-top:none;padding-top:0;margin-top:5px}
ul{margin:5px 0 0;padding-left:14px}
li{font-size:9.7px;line-height:1.44;color:var(--navy2);margin-bottom:4px}
li b{color:var(--navy)}
"""

MAST = ('<div class="masthead"><p class="k">Planet Fitness Group &nbsp;&middot;&nbsp; '
        'Proposal</p><p class="d">31 July 2026 &nbsp;&middot;&nbsp; Confidential</p></div>')


def sheet(body: str, num: str) -> str:
    return (f'<div class="sheet">{MAST}{body}'
            f'<div class="folio"><span><b>Governed MCP server</b> &nbsp; Hosted or self hosted</span>'
            f'<span>Bartholdi Advisory</span><span>{num}</span></div></div>')


# ================================================= page 1, what it is and why
P1 = """
<p class="snum">01 &nbsp;&middot;&nbsp; The proposal</p>
<h2>A governed access layer for AI, <em>which you already specified</em></h2>
<div class="under"></div>

<p class="lede">PFG runs AI in seven departments today, largely through what your own IT
synthesis calls <i>"initiatives spontan&eacute;es de Key Users"</i>. The IT and Marketing record of
19 May 2026 names Claude and MCP as the integration step of a standardised workflow, listed
there among <i>"les 4 chantiers en cours"</i> alongside Claude business Skills and n8n agents.
Nothing supplied to date records an MCP server in operation anywhere in the group, and the
connector question is still open. <b>That is the timing of this proposal.</b> The integration
layer is being chosen now, so governance can be built into it rather than retrofitted later.</p>

<h3><span>01</span>The requirement is already written, in your own audits</h3>

<div class="q"><p>"Chaque interaction avec un assistant IA [...] est rigoureusement
journalis&eacute;e dans des espaces s&eacute;curis&eacute;s et auditables."</p>
<p class="src">Direction des Systemes d'Information, target architecture</p></div>

<p>The Direction Administrative et Financiere specifies the same control independently. The
Audit Pareto of April 2026 ranks the gap as a named defect: <i>"ChatGPT individuels, prompts non
partag&eacute;s, donn&eacute;es potentiellement sensibles vers IA publiques. Risque RGPD."</i> The
specification exists in three places, the implementation in none. This proposal is the delivery
of one PFG has already written down.</p>

<h3><span>02</span>What the server does, which is refuse before it answers</h3>
<p>The server publishes a finite catalogue of named business questions, agreed with the
Direction Juridique and signed off by PFG. The assistant never sees a database, only a menu of
questions it is permitted to ask, so there is no prompt clever enough to widen the surface. Six
checks run inside the server <b>before</b> anything reaches the model, and any one of them
refuses the call.</p>

<table class="tight">
<tr><th style="width:19%">Check</th><th style="width:45%">What happens before the model sees data</th><th>What it discharges</th></tr>
<tr><td><b>Scope</b></td><td>Is this function on the allowlist for this caller's role. Anything absent cannot be reached. Fails closed</td><td>AI Act Article 14, human oversight</td></tr>
<tr><td><b>Minimisation</b></td><td>Identifiers resolved and stripped inside the boundary. Minimum cohort size enforced, small groups refused</td><td>GDPR Article 25, by design</td></tr>
<tr><td><b>Freshness</b></td><td>Every figure carries the age of its source. Reports reach the business at J+10 to J+15 today, so an answer grounded on stale data is refused rather than quietly served</td><td>Decision quality</td></tr>
<tr><td><b>Provenance</b></td><td>Source system named and derivation method returned beside every computed value</td><td>AI Act Article 13, transparency</td></tr>
<tr><td><b>Policy</b></td><td>Brand charter conformity, contact frequency cap per segment per week, lawful basis recorded</td><td>Your own marketing guardrails</td></tr>
<tr><td><b>Evidence</b></td><td>The call is logged before it is answered. If the log write fails, the call fails</td><td>GDPR Article 5(2), AI Act Articles 12 and 26(6)</td></tr>
</table>

<h3><span>03</span>The first application: marketing that decides from measurement</h3>
<p>PFG already generates landing pages and emails from Figma designs through Claude, recorded
on 19 May as <i>"G&eacute;n&eacute;ration r&eacute;ussie &agrave; partir de Figma, quelques bugs mineurs identifi&eacute;s"</i>.
What that generation has no access to is a measured input. Performance is tracked on Google Ads,
LinkedIn Ads and Meta against <i>"le ROI, le CPA [...] le CTR (Taux de Clic)"</i>, while the
Communication and Acquisition audit records no bidirectional integration between Salesforce,
Marketing Cloud and GA4. The measurement exists, and never reaches the thing doing the writing.</p>

<div class="grid3">
  <div class="card"><p class="t">Knowledge base</p>
    <p><b>content_brick_library</b>(persona, journey_stage) returns approved content bricks from
    the DAM, brand charter conformity already checked. Never raw assets.</p></div>
  <div class="card"><p class="t">Measurement</p>
    <p><b>content_performance</b>(asset, period) returns CTR, open rate and conversion by
    channel, each with its source system named and its freshness stamped.</p></div>
  <div class="card"><p class="t">The decision rule</p>
    <p>The generation Skill <b>must</b> call content_performance before it drafts. The next
    variant is written against the measured winner. CTR becomes an input, not a report.</p></div>
</div>

<p>The same pattern extends to Qualiopi proof completeness for Jobifit, without a trainee
record ever crossing the boundary.</p>

<h3><span>04</span>What this asks of your teams, stated honestly</h3>
<p>Because the integration step is not yet built, this is not a configuration change. It is the
build of that step, with governance included from the first call. The design commitment that
follows is that <b>the governed path has to be faster than the ungoverned one</b>. Staff adopt it
because calling an approved function beats pasting a spreadsheet into a prompt, not because a
policy tells them to.</p>

<p>One consequence worth naming. Your architecture work is still weighing a hybrid of Claude
with a sovereign platform alongside it, and connector availability on that platform is recorded
as unconfirmed. A governed server of your own is the component that does not depend on how that
decision goes. It sits above whichever engines you choose, and it is where the allowlist, the
minimisation boundary and the audit log live in either case.</p>

"""

# ===================================================== page 2, the two options
P2 = """
<p class="snum">02 &nbsp;&middot;&nbsp; Two ways to buy it</p>
<h2>The difference is <em>who owns the maintenance risk</em></h2>
<div class="under"></div>

<div class="risk"><p class="t">Stated plainly</p>
<p>If <b>Bartholdi hosts</b> it, Bartholdi owns the maintenance risk, for a fixed monthly fee.
When Salesforce changes a field and a governed function breaks, that is ours. When the Direction
Juridique asks what left the building last quarter, the answer has to be available, and that is
ours. PFG grants access and signs off the function catalogue, and runs no infrastructure.<br><br>
If <b>PFG hosts</b> it, PFG owns the maintenance risk, and licences the software by
<b>the volume of data under governance</b>. Bartholdi supplies the software, the updates and the
connector maintenance. Availability, infrastructure and on call belong to the DSI.</p></div>

<table class="band">
<tr><th style="width:26%">Governed data under management</th><th style="width:37%">Self hosted, PFG owns the risk<br>annual licence</th><th>Bartholdi hosted, we own the risk<br>monthly fee, all inclusive</th></tr>
<tr><td><b>Up to 1 TB</b><br>single brand, core systems only</td>
    <td><span class="n">15 000 euro HT</span> per year</td>
    <td><span class="n">2 400 euro HT</span> per month</td></tr>
<tr class="you"><td><b>1 TB to 5 TB</b><span class="tag">PFG estimated band</span></td>
    <td><span class="n g">22 000 euro HT</span> per year</td>
    <td><span class="n g">3 200 euro HT</span> per month</td></tr>
<tr><td><b>5 TB to 20 TB</b><br>all brands, full document corpus</td>
    <td><span class="n">32 000 euro HT</span> per year</td>
    <td><span class="n">4 400 euro HT</span> per month</td></tr>
<tr><td><b>Above 20 TB</b></td><td colspan="2">On application. Reviewed annually against measured volume</td></tr>
</table>

<div class="optgrid">
  <div class="opt gold"><p class="h">Option A, recommended</p>
    <p class="big">26 000 euro HT</p><p class="sub">establishment, one time, then 3 200 per month</p>
    <p><b>Year one 64 400 euro HT.</b> Year two onward 38 400.</p>
    <ul><li>Four weeks to first governed call logged</li>
    <li>European sovereign infrastructure, included</li>
    <li>Log custody, retention and audit export on demand</li>
    <li>Connector maintenance and quarterly catalogue review with Juridique</li>
    <li>Twelve month term, three months notice. Milestones 7 800, 10 400, 7 800</li></ul></div>
  <div class="opt"><p class="h">Option B, self hosted</p>
    <p class="big">41 000 euro HT</p><p class="sub">build and transfer, one time, then 22 000 per year</p>
    <p><b>Year one 63 000 euro HT.</b> Year two onward 22 000, plus PFG infrastructure and roughly two DSI days a month.</p>
    <ul><li>Deployed on PFG infrastructure and hardened against your estate</li>
    <li>Source code remitted, as already committed in April 2026</li>
    <li>Runbook and DSI handover training</li>
    <li>Version updates, connector maintenance, quarterly catalogue review</li>
    <li>Excludes hosting, availability and on call. Milestones 12 300, 16 400, 12 300</li></ul></div>
</div>

<h3><span>01</span>How the band was estimated, and what it excludes</h3>
<p>Governed data means data reachable through the approved function catalogue, not the whole
estate. The largest exclusion is raw video: the Vimeo OTT library, Frame.io and the marketing
NAS are indexed by metadata and transcript, never by source file.</p>

<table class="tight">
<tr><th style="width:34%">Source in your estate</th><th style="width:38%">Basis for the estimate</th><th>Governed volume</th></tr>
<tr><td>SharePoint and Microsoft 365</td><td>94 workstations, contracts, training agreements, correspondence</td><td>400 GB to 2.5 TB</td></tr>
<tr><td>DAM and marketing NAS</td><td>Metadata, transcripts and text only. Source video excluded</td><td>50 to 300 GB</td></tr>
<tr><td>Salesforce, Wrike, Sage 100c, Digiforma</td><td>2 500 partner clubs across 48 countries, campaign plans, ledgers, trainee records</td><td>30 to 115 GB</td></tr>
<tr><td>GA4 and advertising platforms</td><td>Governed aggregates, not the raw BigQuery event export</td><td>5 to 20 GB</td></tr>
<tr><td>Audit log</td><td>Grows with call volume, retained beyond the six month statutory minimum</td><td>10 to 60 GB per year</td></tr>
<tr><td colspan="2"><b>Estimated total, central case around 1.5 TB</b></td><td class="ok"><b>0.5 TB to 3 TB</b></td></tr>
</table>

<p>Two decisions would move PFG up a band: exporting raw GA4 events rather than governed
aggregates, or indexing full transcripts across the video library. The band is reviewed annually
against measured volume, not fixed at signature.</p>

<h3><span>02</span>Extensions and terms</h3>
<table class="tight">
<tr><td style="width:52%"><b>Additional connected system</b> beyond the five included</td><td>4 500 euro HT, one time each</td></tr>
<tr><td><b>Marketing decision layer.</b> GA4, Meta, Google Ads and Marketing Cloud, delivering the two function families on page one. Counts toward the five included</td><td>9 500 euro HT, one time</td></tr>
<tr><td><b>Audit evidence pack.</b> Assembly for a Qualiopi cycle or a CNIL enquiry</td><td>4 000 euro HT per cycle</td></tr>
<tr><td><b>Days beyond the service</b>, at the rates in the existing framework agreement</td><td>1 500 Director, 1 200 Mentor, 600 engineer</td></tr>
</table>

<p class="fn"><b>Basis of the volume estimate.</b> Engineering estimates built from the
infrastructure map in your IT service synthesis, not measurements: no storage volume figure
exists in the material supplied to date. Confirming the SharePoint tenant size and the marketing
NAS size would settle the band in a single exchange.</p>
<p class="fn"><b>Pricing basis.</b> Fees are built from the day rates and the forfait structure
already agreed between PFG and Bartholdi: 1 500 euro Director, 1 200 euro Mentor, 600 euro
engineer, with programme governance forfaitised at 15 percent. Payment mirrors the letter of
engagement of 19 April 2026: milestones at 30, 40 and 30 percent, 30 days from invoice, expenses
capped at 5 percent. Reversible by design: if PFG stops the service, every tool continues to
work exactly as it does today.</p>
"""

HTML.write_text(
    "<!doctype html><html lang=\"en\"><head><meta charset=\"utf-8\">"
    "<title>PFG Governed MCP Server, Proposal</title>"
    f"<style>{CSS}</style></head><body>{sheet(P1, '01')}{sheet(P2, '02')}</body></html>",
    encoding="utf-8")

subprocess.run([
    "google-chrome", "--headless", "--disable-gpu", "--no-sandbox",
    "--no-pdf-header-footer", f"--print-to-pdf={PDF}", HTML.as_uri()],
    check=True, capture_output=True)
print(f"{PDF}  {PDF.stat().st_size/1024:.0f} KB")
