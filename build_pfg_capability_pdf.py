#!/usr/bin/env python3
"""Capability report: the PFG AI Governance layer, as built and running.

Seven pages, narrated around six screenshots taken from the live system at
pfg.realtimedata.ai on 31 July 2026. Nothing here is a mock up.

Copy rule: no em dashes, no en dashes, no pipes and no hyphens in visible text
of my own prose. Quoted French keeps its orthography. File names, identifiers
and code tokens keep their real form.
"""
from __future__ import annotations

import pathlib
import subprocess

HERE = pathlib.Path(__file__).parent
HTML = HERE / "pfg_capability.html"
PDF = HERE / "PFG_AI_Governance_Capability.pdf"

CSS = """
:root{--navy:#1b2a4a;--navy2:#243656;--gold:#d4a843;--paper:#fff;--off:#f8f8fa;
  --grey:#6b7280;--hair:#e5e7eb;--red:#8a2f2f;--green:#2f6b4f;
  --pf:#582C83;--pfy:#FCE300;
  --serif:"Instrument Serif",Georgia,"Times New Roman",serif;
  --sans:"Instrument Sans","Helvetica Neue",Arial,sans-serif;}
*{box-sizing:border-box}html,body{margin:0}
body{background:#e9ebef;font-family:var(--sans);color:var(--navy2)}
@page{size:A4;margin:0}
.sheet{width:210mm;height:297mm;margin:22px auto;background:var(--paper);position:relative;
  overflow:hidden;padding:14mm 16mm 12mm 16mm;box-shadow:0 20px 55px rgba(27,42,74,.15)}
@media print{.sheet{margin:0;box-shadow:none;page-break-after:always}
  .sheet:last-child{page-break-after:auto}}

.folio{position:absolute;left:16mm;right:16mm;bottom:6mm;display:flex;
  justify-content:space-between;border-top:1px solid var(--hair);padding-top:6px;
  font-size:7.4px;letter-spacing:.13em;text-transform:uppercase;color:var(--grey)}
.folio b{color:var(--navy);font-weight:600}

.cover{padding:0;background:linear-gradient(140deg,var(--pf) 0%,#2a1240 100%);
  color:#fff;display:flex;flex-direction:column;justify-content:space-between}
.cover .inner{padding:34mm 24mm 0}
.cover .badge{width:52px;height:52px;border-radius:12px;background:var(--pfy);color:var(--pf);
  display:grid;place-items:center;font-weight:900;font-size:24px;margin-bottom:26px}
.cover .kick{font-size:9.5px;letter-spacing:.28em;text-transform:uppercase;color:var(--pfy);
  font-weight:700;margin:0}
.cover h1{font-family:var(--serif);font-weight:400;font-size:50px;line-height:1.04;
  margin:14px 0 0;color:#fff}
.cover .said{font-size:14px;line-height:1.5;color:#e8dcf7;margin:20px 0 0;max-width:44ch}
.cover .foot{display:grid;grid-template-columns:1fr 1fr 1fr;gap:18px;
  border-top:1px solid #ffffff2e;padding-top:16px;margin:0 24mm 22mm}
.cover .foot .l{font-size:8px;letter-spacing:.2em;text-transform:uppercase;color:#ffffff7d;
  font-weight:700;margin:0 0 5px}
.cover .foot .v{font-size:11.5px;line-height:1.5;color:#fff;margin:0}

.snum{font-size:8.4px;letter-spacing:.24em;text-transform:uppercase;color:var(--gold);
  font-weight:700;margin:0 0 5px}
h2{font-family:var(--serif);font-weight:400;font-size:24px;line-height:1.12;color:var(--navy);
  margin:0 0 3px}
h2 em{font-style:italic;color:var(--gold)}
.under{width:40px;height:2px;background:var(--gold);margin:9px 0 10px}
p{margin:0;font-size:10.2px;line-height:1.5;color:var(--navy2)}
p+p{margin-top:7px}
b,strong{color:var(--navy);font-weight:600}
.lede{font-size:11.6px;line-height:1.45;color:var(--navy)}
h3{font-size:10px;font-weight:700;color:var(--navy);margin:11px 0 4px}
h3 span{color:var(--gold);font-family:var(--serif);font-weight:400;font-size:12px;margin-right:6px}

figure{margin:11px 0 8px;border:1px solid var(--hair);border-radius:7px;overflow:hidden;
  background:#14101c}
figure img{display:block;width:100%}
figcaption{font-size:8.4px;color:var(--grey);margin-top:6px;line-height:1.45;font-style:italic}

table{width:100%;border-collapse:collapse;margin-top:8px;font-size:9.2px}
table th{text-align:left;font-size:7.4px;letter-spacing:.14em;text-transform:uppercase;
  color:var(--grey);font-weight:700;padding:0 7px 5px 0;border-bottom:1px solid var(--navy)}
table td{padding:4.5px 7px 4.5px 0;border-bottom:1px solid var(--hair);vertical-align:top;
  line-height:1.4}
table td b{color:var(--navy)}
.num{text-align:right;white-space:nowrap}

.stat{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin:11px 0}
.stat div{background:var(--navy);color:#fff;padding:10px 12px;border-radius:6px}
.stat .n{font-family:var(--serif);font-size:25px;line-height:1;margin:0 0 4px;color:var(--gold)}
.stat .l{font-size:8px;line-height:1.35;color:#ffffffc9;margin:0}

.key{background:var(--off);border-left:3px solid var(--gold);padding:9px 13px;margin:10px 0}
.key .t{font-size:7.6px;letter-spacing:.16em;text-transform:uppercase;color:var(--gold);
  font-weight:700;margin:0 0 4px}
.key p{font-size:10.2px;line-height:1.5}

.dark{background:var(--navy);color:#fff;padding:12px 15px;border-radius:7px;margin:10px 0}
.dark .t{font-size:7.6px;letter-spacing:.18em;text-transform:uppercase;color:var(--gold);
  font-weight:700;margin:0 0 5px}
.dark p{color:#fff;font-size:10.4px;line-height:1.5}
.dark b{color:var(--gold)}

.price{display:grid;grid-template-columns:1.15fr 1fr;gap:14px;margin-top:10px}
.price .box{border:1px solid var(--hair);border-radius:8px;padding:13px 15px}
.price .box.gold{border:1px solid var(--gold);border-top:3px solid var(--gold);background:#fdfcf8}
.price .h{font-size:7.6px;letter-spacing:.16em;text-transform:uppercase;color:var(--gold);
  font-weight:700;margin:0 0 5px}
.price .big{font-family:var(--serif);font-size:29px;color:var(--navy);line-height:1;margin:0}
.price .sub{font-size:9px;color:var(--grey);margin:4px 0 8px}
.price ul{margin:0;padding-left:14px}
.price li{font-size:9.2px;line-height:1.45;margin-bottom:3px}

ul{margin:5px 0 0;padding-left:15px}
li{font-size:10px;line-height:1.48;color:var(--navy2);margin-bottom:4px}
li b{color:var(--navy)}
.fn{font-size:7.8px;line-height:1.42;color:var(--grey);margin-top:9px;
  border-top:1px solid var(--hair);padding-top:6px}
.fn b{color:var(--navy)}
code{background:#f1eef7;padding:1px 5px;border-radius:4px;font-size:8.8px;color:#4a2d6b}
"""


def sheet(body: str, num: str) -> str:
    return (f'<div class="sheet">{body}'
            f'<div class="folio"><span><b>Planet Fitness Group</b> &nbsp; AI Governance Layer</span>'
            f'<span>Bartholdi Labs &nbsp;&middot;&nbsp; 31 July 2026</span><span>{num}</span></div></div>')


COVER = """
<div class="sheet cover">
  <div class="inner">
    <div class="badge">PF</div>
    <p class="kick">Capability report &nbsp;&middot;&nbsp; running system</p>
    <h1>Govern the AI<br>you already use</h1>
    <p class="said">Your teams keep Claude, ChatGPT and Copilot. Nothing migrates.
      What changes is that every question they ask of company data is decided by
      your own policy, answered from approved sources, and recorded.</p>
  </div>
  <div class="foot">
    <div><p class="l">Delivery</p><p class="v">One Docker container<br>Any infrastructure</p></div>
    <div><p class="l">Licence</p><p class="v">60 000 euro per year<br>Paid annually in advance</p></div>
    <div><p class="l">Status</p><p class="v">Live and in use<br>Screens are the real system</p></div>
  </div>
</div>
"""

P1 = """
<p class="snum">01 &nbsp;&middot;&nbsp; What this is</p>
<h2>A governed access layer between your assistants <em>and your data</em></h2>
<div class="under"></div>

<p class="lede">Three of your own audits specify the same control and none of it was built.
The DSI target architecture requires that every AI interaction be logged in secure auditable
spaces. The RAF requires that data exposed to AI be minimised and every use recorded. The
Audit Pareto ranks the gap as a named defect, <b>Usage IA non gouvern&eacute;</b>. This is that
control, running.</p>

<div class="stat">
  <div><p class="n">1</p><p class="l">Docker container. Nothing else to install</p></div>
  <div><p class="n">Any</p><p class="l">infrastructure. Your cloud, ours, or on premise</p></div>
  <div><p class="n">0</p><p class="l">tools your teams have to change</p></div>
  <div><p class="n">60k</p><p class="l">euro per year, paid annually in advance</p></div>
</div>

<h3><span>01</span>How it works, in one paragraph</h3>
<p>A file is uploaded and lands in quarantine, where nothing can reach it. A local model
reads it, labels its sensitivity and the kinds of personal data it holds, and extracts the
entities. Your policy, written in your words, decides what happens next: publish it, hold it,
strip names from any answer, or refuse it outright and delete it. Only what survives that
becomes queryable. Claude then reaches it through a governed interface that logs every call
before answering it.</p>

<div class="key"><p class="t">The property that matters</p>
<p>The guarantee is <b>structural, not procedural</b>. Nothing becomes queryable except by
passing through classification and your policy. There is no path around it, so compliance
does not depend on anyone remembering to follow a process.</p></div>

<h3><span>02</span>What it replaces</h3>
<table>
<tr><th style="width:47%">Today</th><th>With the layer</th></tr>
<tr><td>Staff paste spreadsheets and documents into a chat window</td><td>The assistant calls approved functions. The governed path is the fast path</td></tr>
<tr><td>No record of what was sent to an AI, by whom, or when</td><td>Every call logged before it is answered, in a tamper evident chain</td></tr>
<tr><td>A policy that exists as a document nobody can enforce</td><td>The same policy compiled into rules the system applies automatically</td></tr>
<tr><td>Reports at J+10 to J+15, no single reference</td><td>One governed corpus, queryable in natural language</td></tr>
</table>

<p class="fn"><b>About these screenshots.</b> Every image in this report is the live system at
pfg.realtimedata.ai, captured on 31 July 2026, holding your own directorate audits. Nothing is
a mock up and no figure is illustrative.</p>
"""

P2 = """
<p class="snum">02 &nbsp;&middot;&nbsp; Ingest</p>
<h2>Any format, and none of it is trusted <em>on arrival</em></h2>
<div class="under"></div>

<p class="lede">PDF, Word, PowerPoint, Excel, plain text, images, video and audio. Video is
broken into keyframes and its audio transcribed, so a recording becomes text that can actually
be governed. A raw video file cannot be checked for personal data. A transcript can.</p>

<figure><img src="shots/01-upload.png" alt="Upload">
</figure>
<figcaption>The ingest surface. Files are tagged to a brand, Les Mills, HBX, Planet Aqua,
Jobifit, Planet Formation or Group, so the corpus stays separable by business.</figcaption>

<h3><span>01</span>Quarantine first, always</h3>
<p>Everything lands in a quarantine store that no query can reach. It is only moved into the
governed store after it has been classified and has passed your policy. That ordering is the
whole control: a document cannot be queried before anyone has established what it contains.</p>

<h3><span>02</span>The classification runs locally</h3>
<p>The model that reads your documents runs on hardware you control. It never sends a document
to an external service to decide whether that document contains personal data. Claude only ever
sees what has already been approved and minimised, which is what keeps the arrangement
defensible under GDPR rather than merely convenient.</p>

<div class="key"><p class="t">Fails closed, by design</p>
<p>If the local model is unavailable, or the file cannot be read, or classification fails for
any reason, the document is labelled <b>confidential</b> and treated as holding personal data.
The system never resolves uncertainty in favour of exposure.</p></div>
"""

P3 = """
<p class="snum">03 &nbsp;&middot;&nbsp; Policy</p>
<h2>Write your policy in your words. <em>It becomes enforcement.</em></h2>
<div class="under"></div>

<p class="lede">Paste your Charte IA, a GDPR note, a Qualiopi requirement, or one sentence
typed into the box. The system reads it and proposes rules it can actually apply. This is the
part that turns a policy document into a control.</p>

<figure><img src="shots/02-policies.png" alt="Policies and compiled rules">
</figure>
<figcaption>A policy compiled into two enforceable rules. The condition each rule will match on
is shown in full, so nothing is hidden behind a label.</figcaption>

<h3><span>01</span>Nothing enforces until a person switches it on</h3>
<p>Rules arrive <b>pending</b>. They do nothing at all until an administrator activates them.
A model proposes; a person decides. That is human oversight expressed as a switch rather than
as a paragraph in a manual, and it is exactly what Article 14 of the AI Act asks for.</p>

<h3><span>02</span>The model writes the rule. The engine enforces it.</h3>
<p>No model sits in the enforcement path. A rule is a small readable record, not generated
code, so your Direction Juridique can read the entire rule set in plain language and a
regulator can be shown precisely what was enforced and when. Every decision is reproducible.</p>

<table>
<tr><th style="width:26%">What a rule can do</th><th>Effect</th></tr>
<tr><td><b>Refuse</b></td><td>The file is rejected, the copy deleted, and the refusal recorded</td></tr>
<tr><td><b>Hold</b></td><td>Kept but never made queryable, pending review</td></tr>
<tr><td><b>Withhold text</b></td><td>Available as summary and metadata, raw content never returned</td></tr>
<tr><td><b>Redact</b></td><td>Named entity types removed from every answer</td></tr>
</table>

<p class="fn"><b>Worked example, shown above.</b> The sentence <i>"No PHI or health data of any
kind may be uploaded or processed by any AI system"</i> compiled to a rule that refuses any
document classified as personal or special category and tagged with health data. It fires
before anything is stored.</p>
"""

P4 = """
<p class="snum">04 &nbsp;&middot;&nbsp; Evidence</p>
<h2>The corpus, and <em>the one that was refused</em></h2>
<div class="under"></div>

<p class="lede">Fourteen documents uploaded, thirteen governed and queryable, one refused. The
refusal is the important row: it is the moment the policy did something a document could not.</p>

<figure><img src="shots/03-corpus.png" alt="Governed corpus">
</figure>
<figcaption>Your directorate audits, classified by sensitivity and business category without
being told what they were. Each was routed to finance, training, marketing, legal, supply chain
or commercial on its content alone.</figcaption>

<h3><span>01</span>Read the last row</h3>
<p><code>medical.txt</code> is marked <b>DENIED</b>, sensitivity <b>PERSONAL</b>, category
health, personal data <b>YES</b>. A health record was uploaded, recognised, refused by the rule
compiled from your own policy, and its stored copy deleted. The audit entry remains, so you can
prove the refusal happened without retaining the material that caused it.</p>

<h3><span>02</span>Jobifit is the one marked confidential</h3>
<p>Of thirteen governed documents, twelve are internal and one is confidential. The system
picked out the Jobifit training file without being told that Jobifit carries Qualiopi exposure.
That is the highest risk surface in the group, and it was identified by reading the content.</p>

<div class="dark"><p class="t">The question you cannot answer today</p>
<p>What did our staff send to AI last quarter, and under what authority? This produces that
answer as a query. Every call is written to a <b>hash chained log</b> before it is answered, so
tampering is detectable by recomputation rather than merely forbidden by policy. If the log
cannot be written, the call does not happen.</p></div>
"""

P5 = """
<p class="snum">05 &nbsp;&middot;&nbsp; Reach</p>
<h2>Thirty two systems, <em>each with its route already mapped</em></h2>
<div class="under"></div>

<p class="lede">Upload is how you start, not where it ends. Every system PFG runs is registered
with the way it will be read and the extraction component that will read it. A connector ships
by adding one component, never by rebuilding the pipeline.</p>

<figure><img src="shots/04-integrations.png" alt="Integrations">
</figure>
<figcaption>Microsoft 365, SharePoint, Outlook, Teams, Salesforce, Sage, Digiforma, Wrike,
Adobe, Figma, Google Analytics, Meta, Google and LinkedIn advertising, Power BI, Notion, Vimeo,
Gmail, n8n, and the AI tools themselves.</figcaption>

<h3><span>01</span>Why the route is stated for each one</h3>
<p>Because the effort differs by an order of magnitude, and saying so up front prevents a
surprise later. A database we can connect to directly is a day. An API is a week. Sage sits
inside your building with no inbound path and a cyber risk you have already flagged, so it
exports outward and nothing ever dials in to it.</p>

<table>
<tr><th style="width:20%">Route</th><th style="width:12%">Systems</th><th>What it means</th></tr>
<tr><td><b>API</b></td><td>28</td><td>Read through the vendor interface on a schedule</td></tr>
<tr><td><b>Upload</b></td><td>2</td><td>No programmatic route. Files arrive through the interface</td></tr>
<tr><td><b>Direct</b></td><td>1</td><td>A database we connect to directly</td></tr>
<tr><td><b>On premise</b></td><td>1</td><td>Behind your firewall. Exports outward, never inbound</td></tr>
</table>

<p class="fn"><b>Nothing is switched on by default.</b> All thirty two are registered and none
is enabled. You decide what the layer is allowed to see, one system at a time, and each decision
is recorded.</p>
"""

P6 = """
<p class="snum">06 &nbsp;&middot;&nbsp; In use</p>
<h2>Claude, answering from <em>your governed corpus</em></h2>
<div class="under"></div>

<p class="lede">This is the point of the whole thing. Your team opens Claude as they already do,
and it can now read the approved corpus. It cannot read anything else.</p>

<figure><img src="shots/05-claude.png" alt="Claude querying the corpus">
</figure>
<figcaption>Asked a plain question, Claude reports the governed corpus, and volunteers two
things nobody asked it for.</figcaption>

<h3><span>01</span>It found a duplicate</h3>
<p>The same file had been uploaded twice, two and a half minutes apart, identical byte count.
Nobody asked it to check. Duplicate records across systems are the first defect named in your
own Pareto review, <i>doubles saisies syst&eacute;matiques</i>, and here it surfaced on its own.</p>

<h3><span>02</span>It reported what it was not allowed to see</h3>
<p>It states plainly that <code>medical.txt</code> was denied at ingest, names the rule that
blocked it, and says the document appears in the governance view but is not queryable. The
assistant can tell you what exists without being able to read it. That distinction is the
control working in the open rather than silently.</p>

<div class="key"><p class="t">Why this matters commercially</p>
<p>Your teams do not learn a new tool, change how they work, or wait for a platform programme.
They ask questions in the assistant they already use, and the answers are grounded in company
data that has been approved. Adoption is not a change management exercise.</p></div>
"""

P7 = """
<p class="snum">07 &nbsp;&middot;&nbsp; Analysis</p>
<h2>From governed data <em>to a finding</em></h2>
<div class="under"></div>

<p class="lede">Once the corpus is governed, it can be analysed rather than merely searched.
Asked to inventory the figures across your audits, Claude read all thirteen documents and
produced this without being given a template.</p>

<figure><img src="shots/06-analysis.png" alt="Corpus analysis">
</figure>
<figcaption>190 numeric figures, 188 percentages and 2 currency amounts across the corpus, with
the distribution of every percentage and the count per document.</figcaption>

<h3><span>01</span>The finding is uncomfortable, and useful</h3>
<p><b>175 of 188 percentages are multiples of five.</b> Only 13 are any other value. The
targets and improvement claims across your directorate audits are overwhelmingly round numbers,
which is the signature of estimates rather than measurements. Two documents carry nearly forty
figures each; one carries almost none.</p>

<p>That is not a criticism of the audits, which were commissioned to identify direction rather
than to measure. It is an illustration of what the layer is for: a question nobody thought to
ask, answered across an entire document estate in seconds, with every source named.</p>

<h3><span>02</span>It also flagged its own limits</h3>
<p>Six figures are marked <b>corrupted by extraction</b>. Several of the source PDFs are set in
multiple columns and the text extraction interleaves them. The system says so rather than
quietly reporting a wrong number. An analysis that hides its damaged inputs is worse than no
analysis, because you cannot tell which parts to trust.</p>

<div class="dark"><p class="t">What this replaces</p>
<p>Your own IT lead records that there is no data warehouse and that Power BI stands in for
one, with reports reaching the business at J+10 to J+15. This answered a cross document
question in seconds, cited every source, and declared what it could not read.</p></div>
"""

P8 = """
<p class="snum">08 &nbsp;&middot;&nbsp; Commercial</p>
<h2>One container, any infrastructure, <em>one number</em></h2>
<div class="under"></div>

<div class="price">
  <div class="box gold">
    <p class="h">Licence</p>
    <p class="big">60 000 euro</p>
    <p class="sub">per year, hors taxes, paid annually in advance</p>
    <ul>
      <li>The governance layer and the data platform beneath it</li>
      <li>Hosting on sovereign European infrastructure, or on yours</li>
      <li>Classification, policy compilation and enforcement</li>
      <li>Audit log, retention and export on demand</li>
      <li>Connector maintenance as your source systems change</li>
      <li>Quarterly review of the rule set with Direction Juridique</li>
      <li>Version updates throughout the term</li>
    </ul>
  </div>
  <div class="box">
    <p class="h">Deployment</p>
    <p class="big">One container</p>
    <p class="sub">nothing else to install</p>
    <ul>
      <li><b>We host it.</b> European sovereign infrastructure. You grant access and run no
        infrastructure at all</li>
      <li><b>You host it.</b> The same container on your own estate, behind your firewall,
        with your data never leaving it</li>
      <li>The choice is reversible and does not change the licence</li>
    </ul>
    <p class="fn" style="margin-top:9px"><b>No lock in.</b> If you stop the service, every tool
    your teams use continues to work exactly as it does today.</p>
  </div>
</div>

<h3><span>01</span>What it costs against what you already spend</h3>
<table>
<tr><th style="width:52%">Comparable</th><th class="num">Amount</th><th class="num">This layer</th></tr>
<tr><td>One outsourced engineer for a year, at the day rate already quoted into this group</td><td class="num">165 600 euro</td><td class="num"><b>36 percent of it</b></td></tr>
<tr><td>The twelve week advisory engagement already commissioned, expressed per week</td><td class="num">5 000 euro</td><td class="num"><b>1 154 euro per week</b></td></tr>
<tr><td>A platform programme to build the same capability internally</td><td class="num">refused once already</td><td class="num"><b>not required</b></td></tr>
</table>

<h3><span>02</span>Why it is a licence and not a project</h3>
<p>Because the work does not stop at delivery. Salesforce ships several releases a year, your
ERP and supply chain replacement runs to May 2027, and every one of those changes can break a
connector. The fee covers keeping it working, keeping it current, and keeping the evidence
intact. A one time build would be broken within a quarter and nobody would own it.</p>

<div class="key"><p class="t">What happens next</p>
<p>The system in these screenshots is live. The next step is a working session to write your
real Charte IA into it, agree the first systems to connect, and hand your team the assistant
pointed at their own governed data. Nothing here waits on a platform decision, an ERP
milestone, or a migration.</p></div>

<p class="fn"><b>Terms.</b> Stated hors taxes. Invoiced annually in advance, thirty days from
invoice date. Where the supplier is established in Luxembourg and the client in France, VAT is
accounted for by the client under the intra community reverse charge. The licence renews
annually and either party may decline renewal.</p>
"""

PAGES = [COVER, sheet(P1, "02"), sheet(P2, "03"), sheet(P3, "04"), sheet(P4, "05"),
         sheet(P5, "06"), sheet(P6, "07"), sheet(P7, "08"), sheet(P8, "09")]

HTML.write_text(
    '<!doctype html><html lang="en"><head><meta charset="utf-8">'
    "<title>PFG AI Governance, Capability Report</title>"
    f"<style>{CSS}</style></head><body>{''.join(PAGES)}</body></html>",
    encoding="utf-8")

subprocess.run([
    "google-chrome", "--headless", "--disable-gpu", "--no-sandbox",
    "--no-pdf-header-footer", f"--print-to-pdf={PDF}", HTML.as_uri()],
    check=True, capture_output=True)
print(f"{PDF}  {PDF.stat().st_size/1024:.0f} KB")
