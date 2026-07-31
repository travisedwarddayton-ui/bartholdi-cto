#!/usr/bin/env python3
"""Two page CTO decision note: do we sell PFG a governed MCP server, and at what price.

Condenses PFG_MCP_Governance_Business_Case.pdf (ten pages) into the two pages that
carry a decision: the verdict, the governance criteria that make it a control, the
marketing generation benefit, and two priced options (hosted on European sovereign
infrastructure, or self hosted by PFG).

Grounded in Bartholdi.project_documents, 53 documents, roughly 1.15M characters.
Commercial anchors are taken from documents in the estate, not from a rate card:

  Contrat-Planet-Fitness-V3-Letztec-Bartholdi Labs.docx
      60 000 EUR HT forfait, twelve weeks, milestones 18 000 / 24 000 / 18 000
      Day rates 1 500 EUR Director, 1 200 EUR Mentor, expenses capped at 5 percent
  Devis Letztec Plateau Agents IA.pdf
      600 EUR HT engineer day, pilotage forfaitised at 15 percent
      20 700 EUR HT for half an engineer over three months
  IA_IT_Marketing_19052026.pdf
      Claude premium licences at roughly 90 EUR per month per licence
  IT_PFG_Synthese_2.pdf
      261 service desk tickets March to June 2026, 68,85 person days

Every French quotation below was checked for contiguity against the corpus before
use. Two phrases that read well after de interleaving are NOT contiguous in the
source and are therefore cited as findings rather than quoted:
  "premiers resultats concluants"  (IA_IT_Marketing_19052026.pdf, two column slide)
  the full CTR sentence            (Direction-des-Equipements, three column page)

Copy rule: no em dashes, no en dashes, no pipes and no hyphens in visible text of my
own prose. Verbatim French quotations keep their original orthography.
"""
from __future__ import annotations

import pathlib
import subprocess

HERE = pathlib.Path(__file__).parent
HTML = HERE / "mcp_offer.html"
PDF = HERE / "PFG_MCP_Governed_Server_Offer.pdf"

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
h3{font-size:10.2px;font-weight:700;color:var(--navy);margin:12px 0 4px}
h3 span{color:var(--gold);font-family:var(--serif);font-weight:400;font-size:13px;
  margin-right:6px}
.lede{font-size:11.4px;line-height:1.44;color:var(--navy)}

.verdict{background:var(--navy);color:#fff;padding:11px 14px;margin:0 0 11px;
  border-left:3px solid var(--gold)}
.verdict .t{font-size:8.2px;letter-spacing:.2em;text-transform:uppercase;color:var(--gold);
  font-weight:700;margin:0 0 5px}
.verdict p{color:#fff;font-size:10.6px;line-height:1.46}
.verdict b{color:var(--gold);font-weight:600}

.q{margin:8px 0;padding:7px 11px;background:var(--off);border-left:2px solid var(--gold)}
.q p{font-family:var(--serif);font-size:10.8px;line-height:1.36;color:var(--navy);
  font-style:italic}
.q .src{font-family:var(--sans);font-style:normal;font-size:7.4px;letter-spacing:.12em;
  text-transform:uppercase;color:var(--grey);margin-top:5px;font-weight:600}

table{width:100%;border-collapse:collapse;margin-top:8px;font-size:9.2px}
table th{text-align:left;font-size:7.4px;letter-spacing:.14em;text-transform:uppercase;
  color:var(--grey);font-weight:700;padding:0 7px 5px 0;border-bottom:1px solid var(--navy)}
table td{padding:4.5px 7px 4.5px 0;border-bottom:1px solid var(--hair);vertical-align:top;
  line-height:1.38;color:var(--navy2)}
table td b{color:var(--navy)}
table.tight td,table.tight th{font-size:8.7px;padding:4px 6px 4px 0}
.ok{color:var(--green);font-weight:700}
.no{color:var(--red);font-weight:700}

table.price td{font-size:9.4px;padding:5px 7px 5px 0}
table.price .rec{background:#fcfaf4}
table.price .big{font-family:var(--serif);font-size:15px;color:var(--navy);line-height:1.1}
table.price .big.g{color:var(--gold)}

.grid3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:9px;margin-top:9px}
.card{background:var(--off);padding:8px 10px;border-top:2px solid var(--gold)}
.card .t{font-size:7.6px;letter-spacing:.15em;text-transform:uppercase;color:var(--grey);
  font-weight:700;margin:0 0 4px}
.card p{font-size:9px;line-height:1.4}

.arch{margin:9px 0;background:var(--off);padding:10px;border:1px solid var(--hair)}
.arch .row{display:grid;grid-template-columns:1fr 1fr 1fr;gap:9px;align-items:stretch}
.arch .b{background:#fff;border:1px solid var(--hair);padding:7px 8px;text-align:center}
.arch .b.gold{border:1px solid var(--gold);border-top:3px solid var(--gold)}
.arch .b .h{font-size:7.4px;letter-spacing:.13em;text-transform:uppercase;font-weight:700;
  color:var(--gold);margin:0 0 4px}
.arch .b .c{font-size:8.6px;line-height:1.36;color:var(--navy2);margin:0}
.arch .ar{text-align:center;font-size:12px;color:var(--gold);margin:6px 0;letter-spacing:.26em}
.arch .cap{font-size:8.2px;color:var(--grey);font-style:italic;margin:8px 0 0;text-align:center}

.fn{font-size:7.9px;line-height:1.42;color:var(--grey);margin-top:9px;
  border-top:1px solid var(--hair);padding-top:6px}
.fn b{color:var(--navy)}
.fn+.fn{border-top:none;padding-top:0;margin-top:5px}
ul{margin:5px 0 0;padding-left:14px}
li{font-size:9.7px;line-height:1.44;color:var(--navy2);margin-bottom:4px}
li b{color:var(--navy)}
.warn{background:#fdf6f6;border-left:2px solid var(--red);padding:8px 11px;margin:9px 0}
.warn p{font-size:9.6px;line-height:1.44}
.warn .t{font-size:7.6px;letter-spacing:.15em;text-transform:uppercase;color:var(--red);
  font-weight:700;margin:0 0 4px}
"""

MAST = ('<div class="masthead"><p class="k">Planet Fitness Group &nbsp;&middot;&nbsp; '
        'CTO decision note</p><p class="d">31 July 2026 &nbsp;&middot;&nbsp; Confidential</p></div>')


def sheet(body: str, num: str) -> str:
    return (f'<div class="sheet">{MAST}{body}'
            f'<div class="folio"><span><b>Governed MCP server</b> &nbsp; Offer and price</span>'
            f'<span>Bartholdi Advisory</span><span>{num}</span></div></div>')


# =========================================================== page 1, the decision
P1 = """
<p class="snum">01 &nbsp;&middot;&nbsp; Verdict</p>
<h2>Sell it, sell it <em>hosted</em>, and sell it in September</h2>
<div class="under"></div>

<div class="verdict"><p class="t">Recommendation</p>
<p>Yes. PFG has written the specification for this control twice, in the DSI and the RAF
target architectures, and implemented it zero times. Their teams already run Claude as an
MCP <b>client</b>, with two custom Skills and n8n agents in production. What does not exist
anywhere in the estate is <b>a server PFG owns</b>, which is where an allowlist, a
minimisation boundary and an audit log would live. That absence is the offer, and it is the
only part of the AI programme that recurs.</p></div>

<h3><span>01</span>Four findings that make the sale available</h3>
<table class="tight">
<tr><th style="width:52%">Finding</th><th>Source in the estate</th></tr>
<tr><td>The control is already specified, in PFG's own words. <i>"Chaque interaction avec un
    assistant IA [...] est rigoureusement journalis&eacute;e dans des espaces s&eacute;curis&eacute;s et
    auditables."</i></td>
    <td>Direction des Systemes d'Information, target architecture. The RAF specifies
    minimisation independently</td></tr>
<tr><td>Ungoverned AI is a named defect, ranked 5 of 5. <i>"ChatGPT individuels, prompts non
    partag&eacute;s, donn&eacute;es potentiellement sensibles vers IA publiques. Risque RGPD."</i></td>
    <td>Audit Pareto, April 2026, under the heading <b>Usage IA non gouvern&eacute;</b></td></tr>
<tr><td>The client side is already built. Claude Skills <b>pfg.brainstorm</b> and
    <b>pfg.landing-page</b>, n8n agents for SEO and support, and a standardised workflow of
    Charte, then Design System in Figma, then Claude and MCP, then Elementor</td>
    <td>IT and Marketing record, 19 May 2026</td></tr>
<tr><td>Sovereignty already sells in this account. PFG has suffered cyberattacks and is
    sensitive to the subject, with no strong regulatory constraint forcing it</td>
    <td>Architecture note, 7 July 2026</td></tr>
</table>

<div class="warn"><p class="t">Read this before quoting the recurring fee</p>
<p>We have already promised both halves of the offer in writing, in the April 2026 programme
deck: <i>"H&eacute;bergement souverain europ&eacute;en by design, code source remis &agrave; PFG."</i> Self hosting is
therefore <b>not a concession we invent at the table</b>. PFG can ask for the code and cite us.
The recurring fee has to be justified by custody and risk transfer, not by withholding
software.</p></div>

<h3><span>02</span>The architecture is a set of governance criteria, not a connector</h3>
<p>The server publishes a finite catalogue of named business questions agreed with the
Direction Juridique. The assistant never sees a database, only a menu of questions it is
permitted to ask, so there is no prompt clever enough to widen the surface. Six checks run
inside the server <b>before</b> anything reaches Claude, and any one of them refuses the call.</p>

<table class="tight">
<tr><th style="width:20%">Check</th><th style="width:44%">What it does before the model sees data</th><th>What it discharges</th></tr>
<tr><td><b>Scope</b></td><td>Is this function on the allowlist for this caller's role. Anything absent cannot be reached. Fails closed</td><td>AI Act Article 14 human oversight</td></tr>
<tr><td><b>Minimisation</b></td><td>Identifiers resolved and stripped inside the boundary. Minimum cohort size enforced, small groups refused</td><td>GDPR Article 25</td></tr>
<tr><td><b>Freshness</b></td><td>Every figure carries the age of its source. Reports land J+10 to J+15 today, so generation grounded on stale performance is refused rather than quietly served</td><td>Decision quality, and the J+10 latency defect</td></tr>
<tr><td><b>Provenance</b></td><td>Source system named and derivation method returned beside every computed value</td><td>AI Act Article 13 transparency</td></tr>
<tr><td><b>Policy</b></td><td>Brand charter conformity, contact frequency cap per segment per week, lawful basis recorded</td><td>Their own stated marketing guardrails</td></tr>
<tr><td><b>Evidence</b></td><td>The call is logged before it is answered. If the log write fails, the call fails</td><td>GDPR Article 5(2), AI Act Articles 12 and 26(6)</td></tr>
</table>

<h3><span>03</span>Where the money is, which is marketing generation</h3>
<p>PFG already generates landing pages and emails from Figma through Claude and MCP. Nothing
measured tells it <b>which</b> to generate. The Communication and Acquisition audit records no
bidirectional integration between Salesforce, Marketing Cloud and GA4, so campaign return
cannot be measured precisely, while the Equipment audit confirms performance is tracked on
Google Ads, LinkedIn Ads and Meta against <i>"le ROI, le CPA [...] le CTR (Taux de Clic)"</i>.
The measurement exists. It never reaches the thing doing the writing.</p>

<div class="grid3">
  <div class="card"><p class="t">Knowledge</p>
    <p><b>content_brick_library</b>(persona, journey_stage) returns approved content bricks from
    the DAM, charter conformity already checked, never raw assets.</p></div>
  <div class="card"><p class="t">Measurement</p>
    <p><b>content_performance</b>(asset, period) returns CTR, open rate and conversion by
    channel, each with its source system named and its freshness stamped.</p></div>
  <div class="card"><p class="t">Decision rule</p>
    <p>The generation Skill <b>must</b> call content_performance before it drafts. The next
    variant is written against the measured winner. CTR stops being a report and becomes an
    input.</p></div>
</div>

<p class="fn"><b>Two phrases deliberately not quoted.</b> The 19 May "premiers resultats
concluants" slide and the full CTR sentence are set in multi column layouts the extractor
interleaves. Neither is contiguous in the source, so both appear above as findings.</p>
"""

# ============================================================== page 2, the price
P2 = """
<p class="snum">02 &nbsp;&middot;&nbsp; Price</p>
<h2>Two ways to buy it, priced to land in <em>the same year one</em></h2>
<div class="under"></div>

<p class="lede">Both options are built from the day rates and the forfait shape PFG has already
signed, not from a rate card. The lettre de mission of 19 April 2026 is <b>60 000 euro HT</b>
for twelve weeks, paid 30, 40 and 30 percent. Year one of either option below lands within six
percent of that figure, which is the number this client has already approved once.</p>

<table class="price">
<tr><th style="width:26%">Component</th><th style="width:37%">Hosted by Bartholdi, European sovereign infrastructure</th><th>Self hosted by PFG</th></tr>
<tr><td><b>Establishment</b><br>one time</td>
    <td class="rec"><span class="big g">28 000 euro HT</span><br>Four weeks. Usage census across the seven
    departments, function catalogue agreed with Direction Juridique, first server live against
    three systems. Milestones 8 400, 11 200, 8 400</td>
    <td><span class="big">44 000 euro HT</span><br>The above, plus deployment on PFG infrastructure,
    hardening against the Fortinet and SentinelOne estate, source code remittance and escrow,
    runbook and DSI handover training</td></tr>
<tr><td><b>Recurring</b></td>
    <td class="rec"><span class="big g">2 900 euro HT per month</span><br>Operation, patching, connector
    maintenance, log custody and retention, audit export on demand, quarterly function review
    with Juridique. Up to five connected systems</td>
    <td><span class="big">1 600 euro HT per month</span><br>19 200 a year. Version updates, connector
    maintenance, quarterly function review. <b>Excludes</b> hosting, on call and log custody</td></tr>
<tr><td><b>Year one</b></td><td class="rec"><b>62 800 euro HT</b></td><td><b>63 200 euro HT</b></td></tr>
<tr><td><b>Year two onward</b></td><td class="rec"><b>34 800 euro HT</b></td><td><b>19 200 euro HT</b>, plus PFG's own infrastructure and roughly two DSI days a month</td></tr>
<tr><td><b>Who holds the log</b></td><td class="rec">Bartholdi, as custodian. We absorb the compliance and engineering risk</td><td>PFG. The evidence risk stays inside PFG</td></tr>
<tr><td><b>Term</b></td><td class="rec">Twelve months, three months notice</td><td>Perpetual licence, support renewable annually</td></tr>
</table>

<h3><span>01</span>Recommend hosted, and the reason is capacity, not preference</h3>
<p>The hardest constraint in this account is that the DSI has none. The IT synthesis records
<b>261 service desk tickets</b> between March and June 2026, <b>68,85 person days</b> consumed,
129 tickets arriving with no priority at all, and an ERP and supply chain programme running to
May 2027. The Pareto review killed the centralised platform for precisely this reason.</p>

<div class="q"><p>"[...] le programme de d&eacute;ploiement initial &eacute;tait <b>surdimensionn&eacute; pour la DSI
r&eacute;elle</b>."</p><p class="src">Audit Pareto, conclusion, April 2026</p></div>

<p>Self hosting hands that same DSI another service to run. Offer it, because we have already
promised the code and refusing now would cost more than it saves, but price it as above so it
is not the cheap door in year one. Expect Elric to decline it once he prices his own team's
time. If he does take it, we have still sold a 44 000 euro build and kept a support annuity
without carrying the availability risk.</p>

<h3><span>02</span>Extensions, priced on the same basis</h3>
<table class="tight">
<tr><th style="width:46%">Item</th><th style="width:27%">Basis</th><th>Price</th></tr>
<tr><td><b>Additional connected system</b> beyond five</td><td>One time, each</td><td>4 500 euro HT</td></tr>
<tr><td><b>Marketing decision layer.</b> GA4, Meta, Google Ads, Marketing Cloud and the DAM
    content brick index, delivering the two function families on page one</td>
    <td>One time, then monthly</td><td>9 500 euro HT, then 600 euro HT</td></tr>
<tr><td><b>Audit evidence pack.</b> Assembly for a Qualiopi cycle or a CNIL enquiry</td><td>Per cycle</td><td>4 000 euro HT</td></tr>
<tr><td><b>Days beyond the service</b></td><td>Per day, as per the signed contract</td><td>1 500 Director, 1 200 Mentor, 600 engineer</td></tr>
</table>

<h3><span>03</span>Three conditions before any of this is quoted</h3>
<ul>
<li><b>It is the September contract, not this one.</b> The current envelope, recorded internally
at roughly 60 to 64k euro, is already committed to three automations, change management and
training. Selling into it trades one revenue line for another rather than adding one.</li>
<li><b>Resolve the Letztec and Dev-ID overlap first.</b> Their Plateau Agents IA quote, 20 700
euro HT for half an engineer over three months at a 600 euro day rate with pilotage forfaitised
at 15 percent, also references MCP connectors and prompt governance. Quoting over a partner is
worse than quoting late.</li>
<li><b>Vanessa decides, and she is cost sensitive at small numbers.</b> The 19 May record shows
Claude premium licences at roughly <b>90 euro per month per licence</b> being escalated to her
for approval. Present year one against the 60 000 she has already signed, and present the log
as the first deliverable rather than a roadmap.</li>
</ul>

<p class="fn"><b>Margin, stated plainly.</b> Cost to serve on the hosted option runs between
roughly 1 600 and 2 200 euro a month: European infrastructure with log retention, one to two
engineer days of connector maintenance, and the quarterly Director review amortised. The upper
end applies while the ERP replacement runs, because connector churn is highest then. What PFG is
paying for is custody of the evidence, not compute.</p>
<p class="fn"><b>Status of these figures.</b> Bartholdi's construction. No PFG document sets a
price for this service. The day rates, the forfait shape, the milestone split and the 15 percent
pilotage convention are taken from documents in the estate, which is why they should read as
familiar rather than invented. Evidence base: Bartholdi.project_documents, 53 documents.</p>
"""

HTML.write_text(
    "<!doctype html><html lang=\"en\"><head><meta charset=\"utf-8\">"
    "<title>PFG Governed MCP Server, Offer and Price</title>"
    f"<style>{CSS}</style></head><body>{sheet(P1, '01')}{sheet(P2, '02')}</body></html>",
    encoding="utf-8")

subprocess.run([
    "google-chrome", "--headless", "--disable-gpu", "--no-sandbox",
    "--no-pdf-header-footer", f"--print-to-pdf={PDF}", HTML.as_uri()],
    check=True, capture_output=True)
print(f"{PDF}  {PDF.stat().st_size/1024:.0f} KB")
