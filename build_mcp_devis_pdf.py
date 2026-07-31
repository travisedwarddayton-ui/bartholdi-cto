#!/usr/bin/env python3
"""Devis: governed MCP server for Planet Fitness Group. Two pages.

RE GROUNDED FROM THE DATABASE ONLY (2026-07-31), per Travis's three hard rules:
  1. a prior deliverable is never a source
  2. the database is the system of record
  3. never write output work into the database
No fact below is carried over from PFG_MCP_Proposal.pdf, PFG_MCP_Governed_Server_Offer.pdf
or PFG_MCP_Governance_Business_Case.pdf. Every one was re-derived from
Bartholdi.project_documents this session, and verify_claims.py was run first
(31 SUPPORTED, 4 PARTIAL, 1 EXTERNAL, 0 UNSUPPORTED).

PARTIES, verbatim from Contrat-Planet-Fitness-V3-Letztec-Bartholdi Labs.docx:
  Client      Planet Fitness SAS, RCS 831 063 565, capital 989 639,52 EUR,
              145 Rue Pierre-Simon Laplace, 13290 Aix-en-Provence, TVA FR95831063565,
              represented by M. Christophe Andanson
  Prestataire Letztec SARL trading as Bartholdi Labs, SARL de droit luxembourgeois,
              RCS Luxembourg B286830, 6 rue de l'ecole, 7391 Blaschette,
              TVA LU35802769, represented by M. Cyrille Gerhardt, Gerant

VAT: the supplier is Luxembourgish and the client French, so this is intra community
reverse charge. Invoices are issued HT with no Luxembourg VAT and carry the mention
"Autoliquidation - TVA due par le preneur - Article 196 de la directive 2006/112/CE".
NOTE: the Dev-id devis in the corpus shows TVA at 20 percent and a Total TTC. That is
a French supplier billing a French client and does NOT apply here. Copying its format
blindly would have produced a wrong quote.

COMMERCIAL ANCHORS, all verbatim from documents in the estate:
  60 000 EUR HT forfait, twelve weeks, milestones 18 000 / 24 000 / 18 000  (contract)
  Day rates 1 500 EUR Director, 1 200 EUR Mentor                            (contract)
  Payment 30 days, late = 3x legal rate + 40 EUR per invoice                (contract)
  Expenses capped at 5 percent HT                                          (contract)
  IP: Prestataire retains pre existing elements, no assignment              (contract art 11)
  600 EUR HT engineer day, pilotage forfaitised at 15 percent               (Devis Letztec)

DERIVATION of the one time fees, at those day rates plus the 15 percent convention:
  Hosted        6 Director + 3 Mentor + 20 engineer  =  9 000 + 3 600 + 12 000 = 24 600
                x1.15 = 28 290, quoted 26 000 so year one sits in their 60 to 64k envelope
  Self hosted   8 Director + 3 Mentor + 36 engineer  = 12 000 + 3 600 + 21 600 = 37 200
                x1.15 = 42 780, quoted 41 000

CURRENT STATE OF MCP, stated in the document because it was got wrong twice before:
all 17 MCP mentions in the corpus are (a) a label on box 3 of a four box workflow
diagram under "Chantier #3 Le workflow standardise", inside "les 4 chantiers en cours",
whose own caption reads "Prompts pre-etablis + skills metier"; (b) an unresolved vendor
question, "MCP Oreus a reconfirmer", "Pas de connecteur MCP natif"; or (c) Dev-id's
offered scope. NOTHING evidences an MCP server or integration in operation. This devis
prices building it, not connecting to it.

Copy rule: no em dashes, no en dashes, no pipes and no hyphens in visible text of my
own prose. French legal mentions and quotations keep their original orthography.
"""
from __future__ import annotations

import pathlib
import subprocess

HERE = pathlib.Path(__file__).parent
HTML = HERE / "mcp_devis.html"
PDF = HERE / "PFG_MCP_Devis.pdf"

CSS = """
:root{--navy:#1b2a4a;--navy2:#243656;--gold:#d4a843;--paper:#fff;--off:#f8f8fa;
  --grey:#6b7280;--hair:#e5e7eb;--red:#8a2f2f;--green:#2f6b4f;
  --serif:"Instrument Serif",Georgia,"Times New Roman",serif;
  --sans:"Instrument Sans","Helvetica Neue",Arial,sans-serif;}
*{box-sizing:border-box}html,body{margin:0}
body{background:#e9ebef;font-family:var(--sans);color:var(--navy2)}
@page{size:A4;margin:0}
.sheet{width:210mm;height:297mm;margin:22px auto;background:var(--paper);position:relative;
  overflow:hidden;padding:13mm 16mm 10mm 16mm;box-shadow:0 20px 55px rgba(27,42,74,.15)}
@media print{.sheet{margin:0;box-shadow:none;page-break-after:always}
  .sheet:last-child{page-break-after:auto}}

.folio{position:absolute;left:16mm;right:16mm;bottom:4.5mm;display:flex;
  justify-content:space-between;border-top:1px solid var(--hair);padding-top:5px;
  font-size:7.2px;letter-spacing:.12em;text-transform:uppercase;color:var(--grey)}
.folio b{color:var(--navy);font-weight:600}

.top{border-top:2px solid var(--gold);padding-top:9px;display:flex;
  justify-content:space-between;align-items:flex-start;margin-bottom:11px}
.top .l .k{font-size:8.6px;letter-spacing:.26em;text-transform:uppercase;color:var(--gold);
  font-weight:700;margin:0 0 3px}
.top .l .t{font-family:var(--serif);font-size:23px;color:var(--navy);margin:0;line-height:1.1}
.top .r{text-align:right;font-size:8.2px;line-height:1.55;color:var(--grey)}
.top .r b{color:var(--navy);font-weight:600}

.parties{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-bottom:10px}
.pty{background:var(--off);padding:8px 10px;border-top:2px solid var(--navy)}
.pty.gold{border-top:2px solid var(--gold)}
.pty .h{font-size:7.2px;letter-spacing:.16em;text-transform:uppercase;color:var(--gold);
  font-weight:700;margin:0 0 4px}
.pty p{font-size:8.4px;line-height:1.45;margin:0;color:var(--navy2)}
.pty b{color:var(--navy)}

.snum{font-size:8.2px;letter-spacing:.22em;text-transform:uppercase;color:var(--gold);
  font-weight:700;margin:0 0 5px}
h2{font-family:var(--serif);font-weight:400;font-size:19px;line-height:1.14;color:var(--navy);
  margin:0 0 3px}
h2 em{font-style:italic;color:var(--gold)}
.under{width:36px;height:2px;background:var(--gold);margin:7px 0 8px}
p{margin:0;font-size:9.5px;line-height:1.46;color:var(--navy2)}
p+p{margin-top:5px}
b,strong{color:var(--navy);font-weight:600}
h3{font-size:9.6px;font-weight:700;color:var(--navy);margin:10px 0 4px}
h3 span{color:var(--gold);font-family:var(--serif);font-weight:400;font-size:12px;
  margin-right:6px}

table{width:100%;border-collapse:collapse;margin-top:7px;font-size:8.8px}
table th{text-align:left;font-size:7.2px;letter-spacing:.13em;text-transform:uppercase;
  color:var(--grey);font-weight:700;padding:0 6px 4px 0;border-bottom:1px solid var(--navy)}
table td{padding:4px 6px 4px 0;border-bottom:1px solid var(--hair);vertical-align:top;
  line-height:1.38;color:var(--navy2)}
table td b{color:var(--navy)}
.num{text-align:right;white-space:nowrap}
.ok{color:var(--green);font-weight:700}

table.price .rec{background:#fcfaf4}
table.price .big{font-family:var(--serif);font-size:13.5px;color:var(--navy);line-height:1.1;
  white-space:nowrap}
table.price .big.g{color:var(--gold)}
tr.tot td{border-top:1.5px solid var(--navy);border-bottom:none;padding-top:6px;
  font-size:9.6px;color:var(--navy);font-weight:600}

.note{background:#fdf6f6;border-left:2px solid var(--red);padding:7px 10px;margin:8px 0}
.note p{font-size:8.8px;line-height:1.42}
.note .t{font-size:7.2px;letter-spacing:.15em;text-transform:uppercase;color:var(--red);
  font-weight:700;margin:0 0 4px}

.tag{font-size:6.8px;letter-spacing:.13em;text-transform:uppercase;color:var(--gold);
  font-weight:700;display:block;margin-top:2px}

.fn{font-size:7.4px;line-height:1.4;color:var(--grey);margin-top:7px;
  border-top:1px solid var(--hair);padding-top:5px}
.fn b{color:var(--navy)}
ul{margin:4px 0 0;padding-left:13px}
li{font-size:9px;line-height:1.4;color:var(--navy2);margin-bottom:2px}
li b{color:var(--navy)}

.sig{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:6px}
.sig div{border:1px solid var(--hair);padding:6px 10px;height:11mm}
.sig .h{font-size:7.2px;letter-spacing:.15em;text-transform:uppercase;color:var(--gold);
  font-weight:700;margin:0 0 3px}
.sig p{font-size:8px;color:var(--grey);line-height:1.4}
"""

TOP = """
<div class="top">
  <div class="l"><p class="k">Devis &nbsp;&middot;&nbsp; Proposition technique et financiere</p>
    <p class="t">Governed MCP server</p></div>
  <div class="r"><b>Ref BL/PFG/260731/MCP/01</b><br>Date 31 July 2026<br>
    Valid until 29 September 2026<br>Prepared by Travis Dayton, CTO</div>
</div>
"""


def sheet(body: str, num: str) -> str:
    return (f'<div class="sheet">{body}'
            f'<div class="folio"><span><b>Devis BL/PFG/260731/MCP/01</b> &nbsp; Planet Fitness Group</span>'
            f'<span>Letztec SARL, Bartholdi Labs</span><span>{num} of 02</span></div></div>')


# ============================================================ page 1
P1 = TOP + """
<div class="parties">
  <div class="pty"><p class="h">Client</p>
    <p><b>Planet Fitness SAS</b>, societe par actions simplifiee de droit francais<br>
    RCS 831 063 565 &nbsp;&middot;&nbsp; Capital 989 639,52 euro<br>
    145 Rue Pierre-Simon Laplace, 13290 Aix-en-Provence, France<br>
    TVA FR95831063565 &nbsp;&middot;&nbsp; Represented by M. Christophe Andanson</p></div>
  <div class="pty gold"><p class="h">Prestataire</p>
    <p><b>Letztec SARL</b>, trading as <b>Bartholdi Labs</b>, SARL de droit luxembourgeois<br>
    RCS Luxembourg B286830 &nbsp;&middot;&nbsp; TVA LU35802769<br>
    6 rue de l'ecole, 7391 Blaschette, Grand Duche de Luxembourg<br>
    Represented by M. Cyrille Gerhardt, Gerant</p></div>
</div>

<p class="snum">01 &nbsp;&middot;&nbsp; Object</p>
<h2>A governed access layer between PFG's assistants <em>and PFG's data</em></h2>
<div class="under"></div>

<p>Three of your audits specify the same control, and none of it is built. The Direction des
Systemes d'Information target architecture requires that <i>"chaque interaction avec un assistant
IA [...] est rigoureusement journalis&eacute;e dans des espaces s&eacute;curis&eacute;s et auditables"</i>, reviewed by
a committee of the DSI, the RSSI and the DPO. The Responsable administratif et financier
independently requires that data exposed to AI be minimised and every use logged and reviewed.
The Audit Pareto of April 2026 ranks the gap as a named defect, <b>Usage IA non gouvern&eacute;</b>:
<i>"ChatGPT individuels, prompts non partag&eacute;s, donn&eacute;es potentiellement sensibles vers IA
publiques. Risque RGPD."</i> Across the material supplied, five passages describe AI logging.
None describes it in operation.</p>

<p>This devis covers the build and operation of that control: <b>a governance layer PFG owns</b>,
publishing an approved catalogue of named business questions, which decides what an assistant may
be told, minimises what crosses the boundary, and records every call before answering it. It is
built on Model Context Protocol, the open standard for connecting an assistant to approved
functions. Staff keep Claude, ChatGPT and Copilot exactly as they are.</p>

<div class="note"><p class="t">Prerequisite. A data warehouse, and PFG does not have one</p>
<p>The governance layer answers from <b>governed data</b>. It does not query production systems
live, and it must not. Salesforce per query API limits make real time impossible, confirmed on
7 July 2026 and validating Elric's export and job approach; Sage is hosted internally against a
stated cryptovirus risk, so nothing dials in to it. The layer therefore reads a warehouse:
extracted, minimised at ingest, versioned, freshness stamped. <b>A data warehouse is a
prerequisite, not an option.</b> Your own IT lead records that none exists: <i>"Pas de vrai data
warehouse : Power BI en substitut, &agrave; structurer."</i> Consequence, stated plainly: <b>Option B is
not available to PFG at this date.</b> It is priced below for when it becomes available.</p></div>

<h3><span>01</span>Included in every option</h3>
<table>
<tr><th style="width:30%">Deliverable</th><th>Content</th></tr>
<tr><td><b>Usage census and register</b></td><td>Interviews across the seven departments already using AI. A signed register of AI use cases, which discharges GDPR Article 30 on its own</td></tr>
<tr><td><b>Function catalogue</b></td><td>A finite set of named business questions, drafted and approved with the Direction Juridique. Nothing is published without sign off. The assistant reaches nothing outside it</td></tr>
<tr><td><b>Governed server</b></td><td>Six checks execute before any data reaches the model: scope against the caller's role, minimisation with a minimum cohort size, freshness stamping, provenance, policy including brand charter and contact frequency caps, and evidence. Any one of them refuses the call. If the log write fails, the call fails</td></tr>
<tr><td><b>Data warehouse</b></td><td>Scheduled extraction from three source systems at establishment, landed and versioned, identifiers pseudonymised at ingest so the copy holds surrogate keys and not names. The approved catalogue defines what is extracted, so minimisation applies at ingest as well as at the boundary</td></tr>
<tr><td><b>Semantic layer</b></td><td>Each governed function compiles to a named, versioned view over the warehouse, approved once with the Direction Juridique. The assistant never composes a query</td></tr>
<tr><td><b>Audit export</b></td><td>Who asked what, when, against which records, under which lawful basis. Open format, exported on demand</td></tr>
<tr><td><b>Quarterly review</b></td><td>Function catalogue reviewed with the Direction Juridique. PFG decides what is added, restricted or withdrawn</td></tr>
</table>

<h3><span>02</span>Not included</h3>
<p>Assistant licences (Claude, ChatGPT, Copilot) and source system licences (Salesforce, Sage,
Digiforma, Microsoft 365, Wrike) remain PFG's and are billed by their publishers. Model inference
consumed by PFG's own assistants is excluded. The layer governs what data reaches an assistant;
it does not govern free text a user types directly into a chat window, which requires enterprise
tenancy on the vendor side. It produces the logging, transparency and oversight evidence required
under Regulation (EU) 2024/1689, and does not by itself render PFG compliant: classification,
conformity assessment where applicable and the register remain PFG obligations.</p>

<p class="fn"><b>Basis.</b> Every statement of fact above is drawn from documents supplied by PFG
and held in Bartholdi.project_documents. Where an audit describes a target state in the present
tense, which several do, it is reported here as intent and not as fact.</p>
"""

# ============================================================ page 2
P2 = TOP + """
<p class="snum">02 &nbsp;&middot;&nbsp; Chiffrage</p>
<h2>Three options, and <em>only one is open to PFG today</em></h2>
<div class="under"></div>

<p>The warehouse holds the data. The governance layer decides what may be asked of it and records
every call. The options differ on <b>who hosts each of the two</b>, and therefore on who owns the
maintenance risk. Where Bartholdi Labs hosts, Bartholdi Labs owns that risk: a source system
changes a field, a governed function breaks, and that is ours to fix.</p>

<table class="price">
<tr><th style="width:21%">Line</th><th style="width:27%">A. Both hosted by Bartholdi Labs</th><th style="width:26%">B. Both hosted by PFG</th><th>C. Warehouse ours, layer at PFG</th></tr>
<tr><td><b>Qualifies today</b></td>
    <td class="rec"><b class="ok">Yes</b></td>
    <td><b class="no">No.</b> Requires a warehouse PFG owns</td>
    <td><b class="ok">Yes</b></td></tr>
<tr><td><b>Establishment</b><br>one time<br>30, 40 and 30 percent</td>
    <td class="rec"><span class="big g">26 000 euro HT</span><br>7 800, 10 400, 7 800</td>
    <td><span class="big">41 000 euro HT</span><br>Plus warehouse build, on application<br>12 300, 16 400, 12 300</td>
    <td><span class="big">35 000 euro HT</span><br>10 500, 14 000, 10 500</td></tr>
<tr><td><b>Recurring</b><br>at the estimated<br>1 TB to 5 TB band</td>
    <td class="rec"><span class="big g">3 200 euro HT</span> per month<br>Warehouse 1 900, governance layer 1 300. All inclusive</td>
    <td><span class="big">22 000 euro HT</span> per year<br>Licence, updates, connector maintenance, quarterly review only</td>
    <td><span class="big">44 800 euro HT</span> per year<br>Warehouse 22 800 hosted, plus 22 000 governance licence</td></tr>
<tr class="tot"><td><b>Year one</b></td><td class="rec"><b>64 400 euro HT</b></td><td><b>63 000 euro HT</b> plus the warehouse</td><td><b>79 800 euro HT</b></td></tr>
<tr class="tot"><td><b>Year two onward</b></td><td class="rec"><b>38 400 euro HT</b></td><td><b>22 000 euro HT</b> plus PFG infrastructure and DSI time</td><td><b>44 800 euro HT</b> plus PFG infrastructure</td></tr>
</table>

<p><b>Option A is recommended and is the only complete path available today.</b> Option B becomes
available if and when PFG builds or buys a warehouse of its own, which is a platform programme of
the kind the Audit Pareto already rejected as <i>"surdimensionn&eacute; pour la DSI r&eacute;elle"</i>. Option C
keeps the policy and the audit log on PFG infrastructure while renting the warehouse. It is the
most expensive of the three and does not achieve data residency, since the data still sits with
us. Choose it for control, never for cost.</p>

<h3><span>01</span>Bands, by governed data under management</h3>
<table>
<tr><th style="width:28%">Governed data</th><th style="width:19%">Warehouse, hosted, monthly</th><th style="width:19%">Governance layer, hosted, monthly</th><th style="width:17%">Option A total, monthly</th><th>Governance licence, self hosted, annual</th></tr>
<tr><td>Up to 1 TB</td><td class="num">1 200 euro</td><td class="num">1 200 euro</td><td class="num">2 400 euro</td><td class="num">15 000 euro</td></tr>
<tr><td><b>1 TB to 5 TB</b><span class="tag">estimated band for PFG</span></td><td class="num"><b>1 900 euro</b></td><td class="num"><b>1 300 euro</b></td><td class="num"><b>3 200 euro</b></td><td class="num"><b>22 000 euro</b></td></tr>
<tr><td>5 TB to 20 TB</td><td class="num">2 900 euro</td><td class="num">1 500 euro</td><td class="num">4 400 euro</td><td class="num">32 000 euro</td></tr>
<tr><td>Above 20 TB</td><td colspan="4">On application</td></tr>
</table>
<p class="fn"><b>How the band was estimated.</b> Governed data is what the approved catalogue can
reach, not the whole estate: raw video in the Vimeo OTT library, Frame.io and the marketing NAS
is indexed by metadata and transcript only, never by source file. On that basis SharePoint and
Microsoft 365 contribute 400 GB to 2.5 TB, the DAM 50 to 300 GB, the business systems 35 to
135 GB and the audit log 10 to 60 GB a year, for a central case near 1.5 TB. <b>These are
estimates, not measurements: no storage volume figure appears in the material supplied.</b>
Confirming the SharePoint tenant and NAS sizes settles the band, which is in any case reviewed
annually against measured volume.</p>

<h3><span>02</span>Options, on request</h3>
<table>
<tr><td style="width:62%"><b>Additional connected system</b>, beyond the three at establishment, priced by class because effort varies by an order of magnitude. <b>Direct</b>, a database we attach to, such as the WordPress estate. <b>API</b>, Salesforce, Wrike, Digiforma, SharePoint, GA4. <b>On premise</b>, Sage 100c, which has no direct network path</td>
    <td class="num">Direct 1 800 euro HT<br>API 4 500 euro HT<br>On premise, after spike</td></tr>
<tr><td><b>Data warehouse build on PFG infrastructure</b>, required for Option B</td><td class="num">On application, after a platform arbitration</td></tr>
<tr><td><b>Marketing decision layer.</b> GA4, Meta, Google Ads and Marketing Cloud, so generation is grounded in measured CTR and the approved content brick library rather than in preference</td><td class="num">9 500 euro HT, one time</td></tr>
<tr><td><b>Audit evidence pack</b>, for a Qualiopi cycle or a CNIL enquiry</td><td class="num">4 000 euro HT per cycle</td></tr>
<tr><td><b>Additional days</b>, at the rates of the framework agreement</td><td class="num">1 500 Director, 1 200 Mentor, 600 engineer</td></tr>
</table>

<h3><span>03</span>Conditions</h3>
<ul>
<li><b>Fees</b> are stated in euro and hors taxes. The Prestataire being established in Luxembourg
and the Client in France, invoices are issued without Luxembourg VAT and carry the mention
<i>"Autoliquidation, TVA due par le preneur, Article 196 de la directive 2006/112/CE"</i>. French
VAT is due by the Client under the reverse charge mechanism.</li>
<li><b>Payment</b> at thirty days from invoice date by bank transfer. Late payment carries
penalties at three times the legal interest rate in force, plus a fixed recovery indemnity of
forty euro per unpaid invoice. Mission expenses are capped at 5 percent HT of fees.</li>
<li><b>Intellectual property.</b> The Prestataire retains full ownership of its pre existing
methodologies, models, tools and software, per Article 11 of the framework agreement. Under
Options B and C the source code is <b>remitted and escrowed under licence</b>, honouring the
commitment made in April 2026. Remittance is not an assignment.</li>
<li><b>Personal data.</b> PFG is the controller, the Prestataire acts as processor within the
meaning of Article 28 GDPR, and the data processing agreement at Annexe 3 of the framework
agreement applies unchanged.</li>
<li><b>Reversibility.</b> If PFG stops the service, every tool continues to work exactly as it
does today. There is no lock in. This devis is governed by the lettre de mission of 19 April 2026
and is valid until <b>29 September 2026</b>.</li>
</ul>

<div class="sig">
  <div><p class="h">For Planet Fitness SAS</p><p>Name, capacity, date and signature.
    Option selected: A or B</p></div>
  <div><p class="h">For Letztec SARL, Bartholdi Labs</p><p>M. Cyrille Gerhardt, Gerant.
    Date and signature</p></div>
</div>
"""

HTML.write_text(
    "<!doctype html><html lang=\"en\"><head><meta charset=\"utf-8\">"
    "<title>Devis, Governed MCP Server, Planet Fitness Group</title>"
    f"<style>{CSS}</style></head><body>{sheet(P1, '01')}{sheet(P2, '02')}</body></html>",
    encoding="utf-8")

subprocess.run([
    "google-chrome", "--headless", "--disable-gpu", "--no-sandbox",
    "--no-pdf-header-footer", f"--print-to-pdf={PDF}", HTML.as_uri()],
    check=True, capture_output=True)
print(f"{PDF}  {PDF.stat().st_size/1024:.0f} KB")
