#!/usr/bin/env python3
"""Business case: hosted MCP servers as a governance service for Planet Fitness Group.

Grounded entirely in Bartholdi.project_documents (53 documents, 1.15M characters drawn
from the two Notion spaces and their attachments). Every claim about PFG traces to a
named source document. Regulatory citations are to the instruments themselves.

Theme lifted from build_debrief_pdf.py so the deliverable sits in the same visual
system as the rest of the PFG pack.

Copy rule: no em dashes, no pipes, no hyphens in any visible text of my own prose.
Verbatim French quotations keep their original orthography so they remain citable.
"""
from __future__ import annotations

import pathlib
import subprocess

HERE = pathlib.Path(__file__).parent
HTML = HERE / "mcp_governance.html"
PDF = HERE / "PFG_MCP_Governance_Business_Case.pdf"

CSS = """
:root{--navy:#1b2a4a;--navy2:#243656;--gold:#d4a843;--paper:#fff;--off:#f8f8fa;
  --grey:#6b7280;--hair:#e5e7eb;--red:#8a2f2f;--green:#2f6b4f;
  --serif:"Instrument Serif",Georgia,"Times New Roman",serif;
  --sans:"Instrument Sans","Helvetica Neue",Arial,sans-serif;}
*{box-sizing:border-box}html,body{margin:0}
body{background:#e9ebef;font-family:var(--sans);color:var(--navy2)}
@page{size:A4;margin:0}
.sheet{width:210mm;height:297mm;margin:22px auto;background:var(--paper);position:relative;
  overflow:hidden;padding:22mm 24mm 24mm 24mm;box-shadow:0 20px 55px rgba(27,42,74,.15)}
@media print{.sheet{margin:0;box-shadow:none;page-break-after:always}
  .sheet:last-child{page-break-after:auto}}

.cover{padding:0;background:var(--navy);color:#fff;display:flex;flex-direction:column;
  justify-content:space-between}
.cover .inner{padding:38mm 26mm 0}
.cover .top{border-top:2px solid var(--gold);padding-top:11px}
.cover .kick{font-size:10px;letter-spacing:.26em;text-transform:uppercase;color:var(--gold);
  font-weight:600;margin:0}
.cover h1{font-family:var(--serif);font-weight:400;font-size:52px;line-height:1.05;
  margin:34mm 0 0;color:#fff}
.cover .org{font-size:11.5px;letter-spacing:.3em;text-transform:uppercase;color:#fff;
  font-weight:600;margin:18px 0 0}
.cover .said{font-family:var(--serif);font-style:italic;font-size:20px;line-height:1.38;
  color:var(--gold);margin:26px 0 0;max-width:30ch}
.cover .foot{display:grid;grid-template-columns:1fr 1fr 1fr;gap:20px;
  border-top:1px solid #ffffff26;padding-top:16px;margin:0 26mm 26mm}
.cover .foot .l{font-size:8.4px;letter-spacing:.2em;text-transform:uppercase;color:#ffffff73;
  font-weight:600;margin:0 0 6px}
.cover .foot .v{font-size:11.5px;line-height:1.5;color:#fff;margin:0}

.folio{position:absolute;left:24mm;right:24mm;bottom:12mm;display:flex;
  justify-content:space-between;border-top:1px solid var(--hair);padding-top:7px;
  font-size:8.4px;letter-spacing:.13em;text-transform:uppercase;color:var(--grey)}
.folio b{color:var(--navy);font-weight:600}
.snum{font-size:9.5px;letter-spacing:.24em;text-transform:uppercase;color:var(--gold);
  font-weight:700;margin:0 0 9px}
h2{font-family:var(--serif);font-weight:400;font-size:27px;line-height:1.14;color:var(--navy);
  margin:0 0 3px}
h2 em{font-style:italic;color:var(--gold)}
.under{width:46px;height:2px;background:var(--gold);margin:11px 0 14px}
p{margin:0;font-size:11.9px;line-height:1.55;color:var(--navy2)}
p+p{margin-top:9px}
b,strong{color:var(--navy);font-weight:600}
h3{font-size:11.4px;font-weight:700;color:var(--navy);margin:16px 0 6px}
h3 span{color:var(--gold);font-family:var(--serif);font-weight:400;font-size:14px;margin-right:7px}
.lede{font-size:13.2px;line-height:1.5;color:var(--navy)}

.q{margin:11px 0;padding:9px 13px;background:var(--off);border-left:2px solid var(--gold)}
.q p{font-family:var(--serif);font-size:13px;line-height:1.4;color:var(--navy);font-style:italic}
.q .src{font-family:var(--sans);font-style:normal;font-size:8.2px;letter-spacing:.13em;
  text-transform:uppercase;color:var(--grey);margin-top:7px;font-weight:600}

table{width:100%;border-collapse:collapse;margin-top:10px;font-size:10.4px}
table th{text-align:left;font-size:8.2px;letter-spacing:.15em;text-transform:uppercase;
  color:var(--grey);font-weight:700;padding:0 8px 6px 0;border-bottom:1px solid var(--navy)}
table td{padding:6px 8px 6px 0;border-bottom:1px solid var(--hair);vertical-align:top;
  line-height:1.42;color:var(--navy2)}
table td b{color:var(--navy)}
table.tight td,table.tight th{font-size:9.6px;padding:5px 7px 5px 0}
.ok{color:var(--green);font-weight:700}
.no{color:var(--red);font-weight:700}

.grid2{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:12px}
.grid3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:13px;margin-top:12px}
.card{background:var(--off);padding:11px 13px;border-top:2px solid var(--gold)}
.card .t{font-size:8.4px;letter-spacing:.16em;text-transform:uppercase;color:var(--grey);
  font-weight:700;margin:0 0 5px}
.card .n{font-family:var(--serif);font-size:30px;line-height:1;color:var(--navy);margin:0 0 5px}
.card p{font-size:10.2px;line-height:1.45}

.stat{display:grid;grid-template-columns:repeat(4,1fr);gap:11px;margin:13px 0}
.stat div{background:var(--navy);color:#fff;padding:10px 11px}
.stat .n{font-family:var(--serif);font-size:26px;line-height:1;margin:0 0 4px;color:var(--gold)}
.stat .l{font-size:8.4px;line-height:1.35;color:#ffffffcc;margin:0}

.arch{margin:14px 0;background:var(--off);padding:15px;border:1px solid var(--hair)}
.arch .row{display:grid;grid-template-columns:1fr 1fr 1fr;gap:11px;align-items:stretch}
.arch .b{background:#fff;border:1px solid var(--hair);padding:9px 10px;text-align:center}
.arch .b.gold{border:1px solid var(--gold);border-top:3px solid var(--gold)}
.arch .b.navy{background:var(--navy);border-color:var(--navy)}
.arch .b .h{font-size:8.4px;letter-spacing:.14em;text-transform:uppercase;font-weight:700;
  color:var(--gold);margin:0 0 5px}
.arch .b.navy .h{color:var(--gold)}
.arch .b .c{font-size:9.6px;line-height:1.42;color:var(--navy2);margin:0}
.arch .b.navy .c{color:#ffffffdd}
.arch .ar{text-align:center;font-size:15px;color:var(--gold);margin:7px 0;letter-spacing:.3em}
.arch .cap{font-size:9px;color:var(--grey);font-style:italic;margin:10px 0 0;text-align:center}

.fn{font-size:8.8px;line-height:1.45;color:var(--grey);margin-top:12px;
  border-top:1px solid var(--hair);padding-top:8px}
.fn b{color:var(--navy)}
ul{margin:7px 0 0;padding-left:16px}
li{font-size:11.4px;line-height:1.5;color:var(--navy2);margin-bottom:5px}
li b{color:var(--navy)}
.warn{background:#fdf6f6;border-left:2px solid var(--red);padding:9px 13px;margin:11px 0}
.warn p{font-size:11px;line-height:1.48}
.warn .t{font-size:8.4px;letter-spacing:.16em;text-transform:uppercase;color:var(--red);
  font-weight:700;margin:0 0 5px}
"""


def sheet(body: str, num: str, right: str = "Bartholdi Advisory") -> str:
    return (f'<div class="sheet">{body}'
            f'<div class="folio"><span><b>Planet Fitness Group</b> &nbsp; Governance service</span>'
            f'<span>{right}</span><span>{num}</span></div></div>')


# ---------------------------------------------------------------- page 1 cover
COVER = """
<div class="sheet cover">
  <div class="inner">
    <div class="top"><p class="kick">Business case &nbsp;&middot;&nbsp; Confidential</p></div>
    <h1>Governance<br>as a service</h1>
    <p class="org">Planet Fitness Group</p>
    <p class="said">Your teams already use AI in seven departments.
       Nothing records what they sent, or what it touched.</p>
  </div>
  <div class="foot">
    <div><p class="l">Prepared for</p><p class="v">Direction Generale<br>DSI and Direction Juridique</p></div>
    <div><p class="l">Subject</p><p class="v">Hosted MCP servers as a<br>governed access layer</p></div>
    <div><p class="l">Date</p><p class="v">31 July 2026<br>Bartholdi Advisory</p></div>
  </div>
</div>"""

# ------------------------------------------------------- page 2 running state
P2 = """
<p class="snum">01 &nbsp;&middot;&nbsp; The finding</p>
<h2>AI is already in production at PFG. <em>Nothing observes it.</em></h2>
<div class="under"></div>

<p class="lede">This is not a proposal to introduce artificial intelligence. Seven departments
use it daily, on their own initiative, with no shared record of what was sent, to whom,
or on whose authority. The exposure is present tense.</p>

<table class="tight">
<tr><th style="width:22%">Department</th><th>Tools in daily use</th></tr>
<tr><td><b>IT</b></td><td>Microsoft Copilot, ChatGPT, Claude Code, SentinelOne</td></tr>
<tr><td><b>Marketing</b></td><td>ChatGPT, Claude, Adobe AI, Midjourney, Kling AI</td></tr>
<tr><td><b>Finance</b></td><td>Claude</td></tr>
<tr><td><b>Ressources humaines</b></td><td>ChatGPT</td></tr>
<tr><td><b>Relation client</b></td><td>ChatGPT</td></tr>
<tr><td><b>Formation</b></td><td>ChatGPT</td></tr>
<tr><td><b>Audiovisuel</b></td><td>Suno, ElevenLabs</td></tr>
</table>

<div class="q"><p>"Une dynamique encore peu structur&eacute;e. L'adoption de l'IA repose aujourd'hui
sur des initiatives spontan&eacute;es de Key Users."</p>
<p class="src">IT_PFG_Synthese_2, 2026</p></div>

<h3><span>01</span>Four separate documents record the same defect</h3>

<div class="q"><p>"Usage IA non gouvern&eacute;. ChatGPT individuels, prompts non partag&eacute;s,
donn&eacute;es potentiellement sensibles vers IA publiques. Risque RGPD."</p>
<p class="src">Audit Pareto, defect number 5 of 5, April 2026</p></div>

<div class="q"><p>"L'introduction d'un outil de type ChatGPT [...] sans une gouvernance &eacute;tablie
des prompts, sans validation syst&eacute;matique des sorties, et sans une distinction pr&eacute;cise des
donn&eacute;es partageables [...] constituerait une br&egrave;che RGPD et Qualiopi consid&eacute;rable."</p>
<p class="src">Jobifit, heading "Le risque IA sauvage"</p></div>

<div class="q"><p>"L'objectif est de pr&eacute;venir l'&eacute;mergence d'une <b>IA grise</b> ou
<b>sauvage</b> qui op&eacute;rerait en dehors de tout cadre de gouvernance et de contr&ocirc;le."</p>
<p class="src">Direction des Systemes d'Information</p></div>

<p>Two departments, auditing independently, reached the same word. <b>Sauvage.</b> Not
immature, not early. Wild. The organisation already knows. What it lacks is a mechanism that
closes the gap without removing the tools people have come to depend on.</p>

<p class="fn"><b>Source note.</b> The usage map is drawn from the IT service synthesis, which
carries service desk data through June 2026 and is the most recent document in the estate.
One row, Audiovisuel, sits in a column the PDF extraction rendered ambiguously and should be
confirmed verbally. A fourth passage, in the Departement Communication et Acquisition audit
under the heading "Gouvernance IA non formalis&eacute;e", makes the same finding, but that page is
set in three columns and the extraction interleaves them, so it is cited here as a finding
rather than quoted.</p>
"""

# ------------------------------------------------------ page 3 what is exposed
P3 = """
<p class="snum">02 &nbsp;&middot;&nbsp; Exposure</p>
<h2>What those tools can reach, <em>and what it is worth</em></h2>
<div class="under"></div>

<p class="lede">A prompt window is an egress channel. When a member of staff pastes context
into ChatGPT or Claude to get useful output, that context leaves PFG. Today nothing decides
what may leave, and nothing records what did.</p>

<h3><span>01</span>The data within reach of a copy and paste</h3>
<table class="tight">
<tr><th style="width:30%">System</th><th>Personal data it holds</th></tr>
<tr><td><b>Salesforce Sales Cloud</b></td><td>Club contacts, certified instructors, prospects, opportunity history</td></tr>
<tr><td><b>Digiforma</b></td><td>Trainee records, attendance sheets, positioning reviews, satisfaction evaluations</td></tr>
<tr><td><b>Sage 100cloud and Silae</b></td><td>Supplier and customer ledgers, payroll</td></tr>
<tr><td><b>SharePoint and Microsoft 365</b></td><td>Training agreements, contracts, internal correspondence</td></tr>
<tr><td><b>Wrike</b></td><td>Campaign plans, briefs, assignment and workload records</td></tr>
<tr><td><b>Google Analytics 4</b></td><td>Web behaviour tied to campaign parameters</td></tr>
</table>

<h3><span>02</span>The population behind those records</h3>
<div class="stat">
  <div><p class="n">2 500</p><p class="l">partner clubs in the network</p></div>
  <div><p class="n">~1 850</p><p class="l">trainees a year, CQP and continuing</p></div>
  <div><p class="n">8</p><p class="l">public funding bodies, OPCO</p></div>
  <div><p class="n">28</p><p class="l">AI use cases already catalogued</p></div>
</div>

<h3><span>03</span>Why Jobifit turns this from a fine into a revenue event</h3>

<p>Qualiopi is not a quality badge. It is the certification that permits an organisme de
formation to draw on public and mutualised funds. Jobifit operates under it, reports to the
DREETS, assembles more than eighty documentary proofs per quarter, and must hold a success
rate above 85 percent to preserve that funding.</p>

<div class="q"><p>"[...] constituerait une br&egrave;che RGPD et Qualiopi consid&eacute;rable. Une telle
situation pourrait entra&icirc;ner des sanctions r&eacute;glementaires lourdes et compromettre la
certification de l'organisation."</p>
<p class="src">Jobifit audit, risk section</p></div>

<p>A single trainee file pasted into a consumer AI account is therefore not only a personal
data breach. It is a documented failure of the process control that Qualiopi certifies.
The regulator does not need to prove harm. It needs to observe that PFG could not say what
happened, which today it cannot.</p>

<div class="warn"><p class="t">The asymmetry that matters</p>
<p>Under GDPR Article 5(2) the controller must be able to <b>demonstrate</b> compliance.
Absence of evidence is not neutral. It is the finding. PFG currently has no log of AI data
access anywhere in the group, so it cannot demonstrate anything at all.</p></div>
"""

# ----------------------------------------------- page 4 why the obvious fix died
P4 = """
<p class="snum">03 &nbsp;&middot;&nbsp; Constraint</p>
<h2>The correct fix was already proposed. <em>It was rejected as too large.</em></h2>
<div class="under"></div>

<p class="lede">Any recommendation that asks the DSI to build and operate a platform is dead
before it is read. That is not a guess. It is recorded in the Pareto review.</p>

<table class="tight">
<tr><th style="width:8%">Rank</th><th style="width:12%">Score</th><th>Initiative</th></tr>
<tr><td><b>3</b></td><td><b>8.5</b></td><td><b>Plateforme IA Generative Centralisee.</b> Single GenAI
platform, Azure OpenAI or Claude Enterprise, with standardised prompts, RAG, and editorial and
legal guardrails. Twelve departments, transversal.</td></tr>
<tr><td>4</td><td>8.3</td><td>Support Client IA, conversational agent for partner clubs. Selected
as the ninety day pilot.</td></tr>
</table>

<p>The centralised platform scored highest of every platform play in the catalogue and lost
the pilot slot to a single use case worth 0.2 points less. The review then explained why the
wider programme stalled.</p>

<div class="q"><p>"[...] le programme de deploiement initial etait <b>surdimensionne pour la DSI
reelle</b>."</p>
<p class="src">Audit Pareto, conclusion</p></div>

<p>The IT service synthesis corroborates it from the other side. Third party application
maintenance already absorbs a substantial share of a small team's capacity, with 261 service
desk tickets logged between March and June 2026, alongside an ERP replacement programme
running to May 2027.</p>

<h3><span>01</span>What any workable proposal must therefore satisfy</h3>
<table class="tight">
<tr><th style="width:38%">Constraint</th><th>Consequence for the design</th></tr>
<tr><td><b>No platform for the DSI to build</b></td><td>The service is hosted and operated
outside PFG. The DSI grants access. It does not run infrastructure.</td></tr>
<tr><td><b>No tool migration</b></td><td>Claude, ChatGPT and Copilot stay exactly where they are.
Nobody is asked to change how they work.</td></tr>
<tr><td><b>No competition with the ERP programme</b></td><td>Deployment must not require Salesforce
or Sage changes during the replacement window.</td></tr>
<tr><td><b>Evidence from day one</b></td><td>The first deliverable is an audit log, not a roadmap.</td></tr>
<tr><td><b>Reversible</b></td><td>If PFG stops the service, the tools continue to work as they do
today. No lock in.</td></tr>
</table>

<p class="fn"><b>Why this matters commercially.</b> Bartholdi has already had one oversized
programme recalibrated by this client. A proposal that repeats the shape will be read as not
having listened. This one is deliberately narrow.</p>
"""

# ------------------------------------------------------- page 5 the proposal
P5 = """
<p class="snum">04 &nbsp;&middot;&nbsp; Proposal</p>
<h2>A governed access layer, <em>hosted by Bartholdi</em></h2>
<div class="under"></div>

<p class="lede">Model Context Protocol is the open standard by which an AI assistant calls
external functions. PFG's teams already use it, on the client side. The IT and Marketing
record of 19 May 2026 sets out the standardised workflow as Charte, then Design System in
Figma, then Claude and MCP, then Elementor and HTML, and reports <b>premiers resultats
concluants</b>.</p>

<div class="warn"><p class="t">The precise gap, stated plainly</p>
<p>What PFG has is Claude configured as an <b>MCP client</b>, calling a server it does not
own. What PFG does not have is <b>a server of its own</b>, which is where an allowlist, a
minimisation boundary and an audit log would live. No document in the estate describes PFG
hosting or operating an MCP server. That absence is the offer.</p></div>

<h3><span>01</span>PFG has already written the specification</h3>

<p>The strongest argument for this proposal is not Bartholdi's. It is the DSI's own audit,
which describes the required control in terms that match the design almost exactly.</p>

<div class="q"><p>"Chaque interaction avec un assistant IA, y compris les prompts soumis par
les utilisateurs, les r&eacute;ponses g&eacute;n&eacute;r&eacute;es et les sources de donn&eacute;es consult&eacute;es, est rigoureusement
journalis&eacute;e dans des espaces s&eacute;curis&eacute;s et auditables. Ces journaux sont ensuite examin&eacute;s de
mani&egrave;re r&eacute;guli&egrave;re et collaborative par un comit&eacute; compos&eacute; du Directeur des Syst&egrave;mes
d'Information, du responsable de la s&eacute;curit&eacute; informatique et du DPO."</p>
<p class="src">Direction des Systemes d'Information, target architecture</p></div>

<p>A second directorate specifies the same control independently:</p>

<div class="q"><p>"[...] les donn&eacute;es expos&eacute;es &agrave; l'IA doivent &ecirc;tre syst&eacute;matiquement minimis&eacute;es, se
limitant au strict n&eacute;cessaire. Tous les usages devraient &ecirc;tre rigoureusement journalis&eacute;s et
faire l'objet de revues r&eacute;guli&egrave;res."</p>
<p class="src">Responsable administratif et financier</p></div>

<p>Both passages sit in target architecture sections, which means they describe what PFG
intends and not what PFG has. Nothing in the estate records any AI interaction logging in
operation. <b>The specification exists. The implementation does not.</b> That is the whole
of the commercial opportunity, and it means this proposal is not asking PFG to accept a new
idea. It is offering to deliver one PFG has already written down twice.</p>
"""

# ------------------------------------------------------- page 5b the design
P5B = """
<p class="snum">04 &nbsp;&middot;&nbsp; Proposal, continued</p>
<h2>The design, <em>and what makes it a control</em></h2>
<div class="under"></div>

<p class="lede">The proposal is to place a governed MCP server between PFG's assistants and PFG's data.
Staff keep their tools. Instead of pasting a spreadsheet into a prompt, the assistant calls
an approved function. The server decides what may be answered, answers it from governed
sources, and writes an immutable record of every call.</p>

<div class="arch">
  <div class="row">
    <div class="b"><p class="h">Layer 1</p><p class="c">Claude, ChatGPT, Copilot<br>
      <b>unchanged</b></p></div>
    <div class="b gold"><p class="h">Layer 2</p><p class="c"><b>Governed MCP server</b><br>
      hosted by Bartholdi</p></div>
    <div class="b"><p class="h">Layer 3</p><p class="c">Salesforce, Sage, Digiforma,<br>
      SharePoint, Wrike, GA4</p></div>
  </div>
  <p class="ar">&#9654; &nbsp; approved function call &nbsp; &#9654; &nbsp; governed query &nbsp; &#9654;</p>
  <div class="row">
    <div class="b"><p class="h">Returns</p><p class="c">Defined fields only.<br>No raw extracts.</p></div>
    <div class="b navy"><p class="h">Writes</p><p class="c">Who, what, when, which
      records, which lawful basis. Immutable.</p></div>
    <div class="b"><p class="h">Refuses</p><p class="c">Anything outside the approved
      function set. Fails closed.</p></div>
  </div>
  <p class="cap">The assistant never sees a database. It sees a menu of questions it is
  permitted to ask.</p>
</div>

<h3><span>01</span>Three properties that make this a control and not a connector</h3>
<div class="grid3">
  <div class="card"><p class="t">Allowlist, not blocklist</p>
    <p>The server exposes a finite set of named functions agreed with the Direction Juridique.
    Anything not on the list cannot be reached. There is no path to raw tables, so there is no
    prompt clever enough to widen the surface.</p></div>
  <div class="card"><p class="t">Boundary minimisation</p>
    <p>Personal identifiers are resolved and stripped inside the server. Functions return
    aggregates, pseudonymous keys, or the specific field requested. GDPR Article 25 data
    protection by design becomes a property of the architecture rather than a policy people
    are asked to remember.</p></div>
  <div class="card"><p class="t">Evidence by default</p>
    <p>Every call is logged before it is answered. The log is the deliverable. It converts an
    unanswerable question, what did our staff send to AI last quarter, into a query.</p></div>
</div>

<p class="fn"><b>Adoption risk is low because the pattern is already familiar.</b> PFG's own
teams have built custom Claude Skills, <b>pfg.brainstorm</b> and <b>pfg.landing-page</b>, and
n8n agents for SEO and support. Adding a governed server to an assistant that already calls
MCP is a configuration change, not a change of habit.</p>
"""

# ------------------------------------------------------ page 6 semantic layer
P6 = """
<p class="snum">05 &nbsp;&middot;&nbsp; The semantic layer</p>
<h2>Why a semantic layer, <em>and not simply connectors</em></h2>
<div class="under"></div>

<p class="lede">A connector exposes a system. A semantic layer exposes a business meaning.
The difference decides whether the control holds under pressure.</p>

<p>If the MCP server merely proxies Salesforce, then the assistant must be told the schema,
which means the schema leaves PFG, and the assistant must be trusted to construct a safe
query, which is exactly the trust that cannot be granted. A semantic layer inverts this. The
server publishes a vocabulary of governed questions. The assistant selects one. The server
compiles it to a query that PFG's own data owners have approved.</p>

<table class="tight">
<tr><th style="width:50%">Raw connector approach</th><th>Semantic layer approach</th></tr>
<tr><td>Assistant receives table and field names</td><td>Assistant receives a list of permitted questions</td></tr>
<tr><td>Assistant writes the query</td><td>PFG wrote the query. The assistant chooses it</td></tr>
<tr><td>Scope limited by credentials only</td><td>Scope limited by the published function set</td></tr>
<tr><td>Log records a query string</td><td>Log records a business intent and the records touched</td></tr>
<tr><td>New risk on every schema change</td><td>Schema changes absorbed behind a stable contract</td></tr>
<tr><td class="no">Cannot be shown to an auditor</td><td class="ok">Is itself the audit evidence</td></tr>
</table>

<h3><span>01</span>What a governed function looks like in practice</h3>

<table class="tight">
<tr><th style="width:30%">Function</th><th style="width:34%">Returns</th><th>Governance property</th></tr>
<tr><td><b>club_engagement_summary</b><br>(club_reference, period)</td>
    <td>Session counts, programme mix, renewal status</td>
    <td>No named contacts. Club level aggregate only</td></tr>
<tr><td><b>campaign_performance</b><br>(campaign_reference)</td>
    <td>Spend, reach, conversions, source system named</td>
    <td>Reconciles Meta, Google and GA4 without exposing any of them</td></tr>
<tr><td><b>training_compliance_status</b><br>(session_reference)</td>
    <td>Proof completeness against each Qualiopi indicator</td>
    <td>Returns a status, never a trainee record</td></tr>
<tr><td><b>trainee_cohort_statistics</b><br>(promotion, metric)</td>
    <td>Completion and success rates</td>
    <td>Minimum cohort size enforced. Small groups refused</td></tr>
</table>

<p>Note what the third and fourth functions achieve. Jobifit's team can ask an AI assistant
for help with Qualiopi preparation, which is the use case the audit itself recommends, and
no trainee personal data crosses the boundary at any point. The compliance work gets faster
and the breach surface goes to zero at the same time.</p>

"""

# ------------------------------------------- page 6b why not inside Salesforce
P6B = """
<p class="snum">05 &nbsp;&middot;&nbsp; The semantic layer, continued</p>
<h2>The obvious objection. <em>Why not build this inside Salesforce</em></h2>
<div class="under"></div>

<p class="lede">It will be asked in the first meeting, and the answer is favourable to the
proposal. The capability PFG needs does exist inside the Salesforce estate. It is not in the
product PFG is deploying, and acquiring it costs a programme that has already been refused.</p>

<p><b>Salesforce Marketing Cloud cannot host a
semantic layer.</b> Its storage primitive, the Data Extension, is a flat table keyed on
Subscriber Key. Data Designer relates those tables to a contact record, which is a subscriber
attribute graph, not a model of the business. There are no governed metric definitions, no
lineage, and no query interface a third party assistant could call. Query Activity is a
restricted SQL dialect that writes results to another Data Extension on a schedule.</p>

<p class="fn"><b>Sourcing note.</b> This paragraph rests on Salesforce product documentation, not on the PFG corpus. The audits name Marketing Cloud but never describe its internals. It is stated here as a property of the product, not as a finding about PFG.</p>

<table class="tight">
<tr><th style="width:30%">Salesforce option</th><th style="width:22%">Status at PFG</th><th>Assessment</th></tr>
<tr><td><b>Marketing Cloud</b><br>Data Extensions, Data Designer</td><td>Deployment in progress</td>
    <td class="no">Not capable. Send time data model, no semantic capability at any licence level</td></tr>
<tr><td><b>Data Cloud</b><br>Data Model Objects, Calculated Insights</td><td>Not purchased.
    Appears only as a recommendation</td><td>Technically the right Salesforce answer, and it is
    a platform programme of the exact size the Pareto review already rejected</td></tr>
<tr><td><b>Tableau CRM and Tableau Semantics</b></td><td>One mention, inside a recommendation</td>
    <td>Requires Data Cloud beneath it. Same objection, compounded</td></tr>
<tr><td><b>Governed MCP layer</b></td><td>MCP already in production use</td>
    <td class="ok">Sits above whatever PFG eventually decides. Does not presuppose the answer</td></tr>
</table>

<p>This is the commercial heart of the proposal. The semantic layer PFG needs exists as a
Salesforce product, it costs a platform programme to acquire, and that programme has already
been recalibrated once for being too large. A governed MCP layer delivers the governance value
of a semantic layer now, at a fraction of the cost, and remains useful if PFG later buys
Data Cloud or Fabric. It is not a competing bet. It is the layer that survives either outcome.</p>

<h3><span>01</span>Design rules carried into every function</h3>
<ul>
<li><b>Store the readable form beside the code.</b> A function returning a source identifier
also returns the source name, so the log stays legible to an auditor who does not know PFG's
internal keys.</li>
<li><b>Declare the scope even when it is constant.</b> Currency, entity and period are always
returned, so a figure cannot be misread once it leaves its context.</li>
<li><b>Record how a derived value was reached.</b> Where a function computes, it returns the
method beside the number. That is AI Act Article 13 transparency expressed as data rather than
as documentation somebody has to maintain.</li>
</ul>
"""

# ------------------------------------------------------- page 7 the regulation
P7 = """
<p class="snum">06 &nbsp;&middot;&nbsp; Regulatory mapping</p>
<h2>What the layer produces, <em>article by article</em></h2>
<div class="under"></div>

<p class="lede">Compliance is an evidence problem. Each row below names an obligation PFG
already carries, and the artefact the governed layer generates to discharge it.</p>

<h3><span>01</span>Regulation (EU) 2016/679, general data protection</h3>
<table class="tight">
<tr><th style="width:20%">Article</th><th style="width:36%">Obligation</th><th>Artefact produced</th></tr>
<tr><td><b>5(2)</b> accountability</td><td>Demonstrate compliance</td><td>Complete call log across every assistant and every source</td></tr>
<tr><td><b>25</b> by design</td><td>Data protection by design and by default</td><td>Minimisation enforced at the boundary, not by user discipline</td></tr>
<tr><td><b>30</b> records</td><td>Maintain records of processing activities</td><td>The function catalogue is a machine readable register, current by construction</td></tr>
<tr><td><b>32</b> security</td><td>Appropriate technical measures</td><td>Access by role, encryption in transit and at rest, logging, segregation</td></tr>
<tr><td><b>15 and 17</b></td><td>Right of access and erasure</td><td>Query the log by data subject and answer what was processed and where</td></tr>
<tr><td><b>35</b> DPIA</td><td>Impact assessment for high risk processing</td><td>The function set defines the assessed scope, so the DPIA has a fixed perimeter</td></tr>
<tr><td><b>44 to 49</b></td><td>Transfers outside the EU</td><td>Boundary minimisation means most calls transfer no personal data at all</td></tr>
</table>

<h3><span>02</span>Regulation (EU) 2024/1689, artificial intelligence</h3>
<table class="tight">
<tr><th style="width:20%">Article</th><th style="width:36%">Obligation</th><th>Artefact produced</th></tr>
<tr><td><b>4</b> AI literacy</td><td>Ensure sufficient staff competence</td><td>Usage records by department identify who needs training and on what</td></tr>
<tr><td><b>12</b> record keeping</td><td>Automatic event logging over the lifetime of a high risk system</td><td>This is precisely what the layer does, for every system, by default</td></tr>
<tr><td><b>13</b> transparency</td><td>Deployers can interpret system output</td><td>Every returned figure carries its method and its source</td></tr>
<tr><td><b>14</b> human oversight</td><td>Natural persons can oversee operation</td><td>The function catalogue is reviewable by the Direction Juridique in plain language</td></tr>
<tr><td><b>26(6)</b> deployer duty</td><td>Retain automatically generated logs, at least six months</td><td>Retention is a configuration value, defaulted above the minimum</td></tr>
</table>

<div class="warn"><p class="t">Why Article 26 is likely to bind PFG directly</p>
<p>Annex III of the AI Act classes as high risk those systems used in <b>vocational training</b>,
including evaluation of learning outcomes and admission decisions, and those used in
<b>employment and worker management</b>. Jobifit sits in the first category. The use of ChatGPT
by Ressources humaines sits in the second. PFG is a deployer in both. The obligations that
follow are logging, oversight and transparency, which is the exact output of this layer.</p></div>

<p class="fn"><b>Verification required before external use.</b> The AI Act entered into force on
1 August 2024 with staged application under Article 113. Obligations for Annex III high risk
systems fall due in the August 2026 window. The Commission proposed targeted adjustments to
that timetable in the digital omnibus package of November 2025. <b>Final dates must be confirmed
with PFG's counsel before this document is presented externally.</b> The architecture is not
sensitive to the outcome. Only the urgency argument is.</p>

<p class="fn"><b>Sanctions, for scale.</b> GDPR provides for up to 20 million euro or 4 percent of
worldwide annual turnover. The AI Act provides for up to 15 million euro or 3 percent for
breaches of deployer obligations. Loss of Qualiopi certification is separate, immediate, and
affects revenue rather than cash reserves.</p>
"""

# ------------------------------------------------------- page 8 commercial
P8 = """
<p class="snum">07 &nbsp;&middot;&nbsp; Commercial model and plan</p>
<h2>What Bartholdi operates, <em>and what PFG keeps</em></h2>
<div class="under"></div>

<table class="tight">
<tr><th style="width:50%">Bartholdi operates</th><th>PFG owns and controls</th></tr>
<tr><td>Hosting, availability and patching of the MCP servers, on sovereign European infrastructure, consistent with the commitment already made to PFG</td><td>The approved function catalogue. Nothing is published without sign off</td></tr>
<tr><td>Connector engineering and maintenance</td><td>All source systems. Credentials are scoped and revocable at any moment</td></tr>
<tr><td>Log storage, retention and audit export</td><td>The logs themselves. Exported on demand in an open format</td></tr>
<tr><td>Quarterly review of the function set with Direction Juridique</td><td>The decision to add, restrict or withdraw any function</td></tr>
</table>

<h3><span>01</span>Indicative commercial structure</h3>
<table class="tight">
<tr><th style="width:44%">Component</th><th style="width:22%">Basis</th><th>Indicative</th></tr>
<tr><td><b>Discovery and first function set</b><br>Four weeks. Data mapping with DSI and Juridique,
    function catalogue drafted and approved, first server live</td><td>One time</td><td>12 000 euro</td></tr>
<tr><td><b>Hosted governance layer</b><br>Operation, logging, audit export, up to five connected
    systems</td><td>Monthly</td><td>2 500 euro</td></tr>
<tr><td><b>Additional connected system</b></td><td>One time, each</td><td>1 500 euro</td></tr>
<tr><td><b>Audit support pack</b><br>Evidence assembly for a Qualiopi cycle or a CNIL enquiry</td>
    <td>Per cycle</td><td>4 000 euro</td></tr>
</table>

<p class="fn"><b>These figures are indicative and require validation.</b> They are Bartholdi's
construction, not a quotation, and are not derived from any PFG budget document. They are
offered to establish order of magnitude for the arbitration.</p>

<h3><span>02</span>First ninety days</h3>
<table class="tight">
<tr><th style="width:16%">Window</th><th style="width:38%">Activity</th><th>Verifiable outcome</th></tr>
<tr><td><b>Day 0 to 15</b></td><td>Usage census. Which assistant, which department, which data.
    Interviews with the seven departments already identified</td><td>A signed register of AI use
    cases. Satisfies GDPR Article 30 on its own</td></tr>
<tr><td><b>Day 15 to 45</b></td><td>Function catalogue drafted with Direction Juridique. First
    server deployed against one source</td><td>First governed call logged. Evidence exists where
    none did</td></tr>
<tr><td><b>Day 45 to 75</b></td><td>Jobifit pilot. Qualiopi compliance functions live, no trainee
    data crossing the boundary</td><td>The highest exposure surface in the group is closed first</td></tr>
<tr><td><b>Day 75 to 90</b></td><td>Extend to Marketing, the heaviest AI user. Audit export
    rehearsed end to end</td><td>A pack that can be handed to an auditor without preparation</td></tr>
</table>

<h3><span>03</span>Why this sequence and not another</h3>
<p>Jobifit is taken before Marketing despite Marketing being the larger user, because Jobifit
carries the only exposure that converts directly into lost revenue. Marketing follows because
it produces the highest call volume, which is what proves the log at scale. The ERP programme
is untouched throughout.</p>
"""

# ---------------------------------------------------------- page 9 honesty page
P9 = """
<p class="snum">08 &nbsp;&middot;&nbsp; Limits</p>
<h2>What this does not solve, <em>and what we could not verify</em></h2>
<div class="under"></div>

<p class="lede">A business case that claims no limits is not a business case. These are the
boundaries of the proposal, stated before the client finds them.</p>

<h3><span>01</span>Outside the scope of this layer</h3>
<ul>
<li><b>It does not stop a determined person copying data by hand.</b> It removes the reason to,
by making the governed path faster than the ungoverned one. Governance that is slower than the
workaround is not governance. That is a design commitment, not a guarantee.</li>
<li><b>It does not govern the assistants themselves.</b> What a user types freely into a chat
window remains outside the layer. Closing that requires enterprise tenancy and policy on the
vendor side, which is a separate and complementary purchase.</li>
<li><b>It is not a data warehouse and does not replace one.</b> The unresolved question of
whether PFG's marketing system of record is Microsoft Fabric or a Salesforce centred stack is
untouched here, and still needs an arbitration between the DSI and Marketing.</li>
<li><b>It does not by itself make PFG AI Act compliant.</b> It produces the logging,
transparency and oversight evidence. Classification, conformity assessment where applicable,
and the register remain PFG obligations.</li>
</ul>

<h3><span>02</span>What could not be established from the documents</h3>
<table class="tight">
<tr><th style="width:44%">Question</th><th>Status</th></tr>
<tr><td>Whether any AI usage logging exists today anywhere in the group</td>
    <td>No evidence found in 53 documents. Journalisation appears only as a recommendation,
    in the Direction Commerciale target architecture</td></tr>
<tr><td>Whether ChatGPT use is on Enterprise tenancy or personal accounts</td>
    <td>Both are referenced. The Pareto review says <b>ChatGPT individuels</b>, which indicates
    at least some personal accounts. Must be confirmed</td></tr>
<tr><td>Whether a Charte IA has since been adopted</td>
    <td>Recorded as a recommendation in three audits. No adopted version in the corpus</td></tr>
<tr><td>Whether the Letztec and Dev-ID proposal for the Oreus platform was accepted</td>
    <td>Unknown. That proposal also references MCP connectors and prompt governance, so the
    commercial relationship between the two offers must be clarified before either proceeds</td></tr>
<tr><td>Current legal status of the AI Act timetable</td>
    <td>Requires confirmation with counsel. See note on the regulatory mapping page</td></tr>
</table>

<div class="q"><p>"L'enjeu : transformer ces usages individuels en demarche collective et
pilotee."</p><p class="src">IT_PFG_Synthese_2. PFG has already stated the objective. This is a
mechanism for reaching it.</p></div>

<p class="fn"><b>Evidence base.</b> Every claim about Planet Fitness Group in this document is
drawn from Bartholdi.project_documents, comprising 53 documents and approximately 1.15 million
characters extracted from the two Notion workspaces and their attachments, including the audits
of twelve directions, the Pareto review of April 2026, the IT service synthesis, and the IT and
Marketing meeting record of 19 May 2026. Where a source describes a target state in the present
tense, which several do, that has been noted rather than read as fact.</p>
"""

PAGES = [COVER,
         sheet(P2, "02"), sheet(P3, "03"), sheet(P4, "04"),
         sheet(P5, "05"), sheet(P5B, "06"),
         sheet(P6, "07"), sheet(P6B, "08"),
         sheet(P7, "09"), sheet(P8, "10"), sheet(P9, "11")]

HTML.write_text(
    "<!doctype html><html lang=\"en\"><head><meta charset=\"utf-8\">"
    "<title>PFG Governance as a Service</title>"
    f"<style>{CSS}</style></head><body>{''.join(PAGES)}</body></html>",
    encoding="utf-8")

subprocess.run([
    "google-chrome", "--headless", "--disable-gpu", "--no-sandbox",
    "--no-pdf-header-footer", f"--print-to-pdf={PDF}", HTML.as_uri()],
    check=True, capture_output=True)
print(f"{PDF}  {PDF.stat().st_size/1024:.0f} KB")
