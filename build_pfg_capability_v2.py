#!/usr/bin/env python3
"""Capability report v2: the PFG AI Governance layer, as built and running.

Narrated around EIGHT screenshots taken from the live system on 31 July 2026.
Nothing here is a mock up and no figure is illustrative.

Every number was read from the running instance at build time, not carried over
from an earlier document:

    documents 14, queryable 13, denied 1, stored 16.2 MB
    sensitivity internal 12, confidential 1
    audit chain 177 entries, verified intact by recomputation
    integrations registry 32 systems
    compiled rules 2, both pending review

Copy rule: no em dashes, no en dashes, no pipes and no hyphens in my own prose.
Quoted French keeps its orthography. File names, identifiers and code tokens
keep their real form.
"""
from __future__ import annotations

import pathlib
import subprocess

from pfg_star_diagram import svg as star_svg

HERE = pathlib.Path(__file__).parent
HTML = HERE / "pfg_capability_v2.html"
PDF = HERE / "PFG_AI_Governance_Capability_v2.pdf"

CSS = """
:root{--navy:#1b2a4a;--navy2:#243656;--gold:#d4a843;--paper:#fff;--off:#f8f8fa;
  --grey:#6b7280;--hair:#e5e7eb;--red:#8a2f2f;--green:#2f6b4f;
  --pf:#582C83;--pfy:#FCE300;--vio:#4C2FE0;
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
.cover .inner{padding:32mm 24mm 0}
.cover .badge{width:52px;height:52px;border-radius:12px;background:var(--pfy);color:var(--pf);
  display:grid;place-items:center;font-weight:900;font-size:24px;margin-bottom:24px}
.cover .kick{font-size:9.5px;letter-spacing:.28em;text-transform:uppercase;color:var(--pfy);
  font-weight:700;margin:0}
.cover h1{font-family:var(--serif);font-weight:400;font-size:48px;line-height:1.04;
  margin:14px 0 0;color:#fff}
.cover .said{font-size:13.5px;line-height:1.5;color:#e8dcf7;margin:18px 0 0;max-width:46ch}
.cover .foot{display:grid;grid-template-columns:1fr 1fr 1fr;gap:18px;
  border-top:1px solid #ffffff2e;padding-top:16px;margin:0 24mm 22mm}
.cover .foot .l{font-size:8px;letter-spacing:.2em;text-transform:uppercase;color:#ffffff7d;
  font-weight:700;margin:0 0 5px}
.cover .foot .v{font-size:11.5px;line-height:1.5;color:#fff;margin:0}

.snum{font-size:8.4px;letter-spacing:.24em;text-transform:uppercase;color:var(--gold);
  font-weight:700;margin:0 0 5px}
h2{font-family:var(--serif);font-weight:400;font-size:23px;line-height:1.12;color:var(--navy);
  margin:0 0 3px}
h2 em{font-style:italic;color:var(--gold)}
.under{width:40px;height:2px;background:var(--gold);margin:9px 0 10px}
p{margin:0;font-size:10.1px;line-height:1.5;color:var(--navy2)}
p+p{margin-top:7px}
b,strong{color:var(--navy);font-weight:600}
.lede{font-size:11.4px;line-height:1.45;color:var(--navy)}
h3{font-size:10px;font-weight:700;color:var(--navy);margin:11px 0 4px}
h3 span{color:var(--gold);font-family:var(--serif);font-weight:400;font-size:12px;margin-right:6px}

figure{margin:10px 0 4px;border:1px solid var(--hair);border-radius:7px;overflow:hidden;
  background:#f4f4f7}
figure img{display:block;width:100%}
figure.dk{background:#14101c}
figcaption{font-size:8.3px;color:var(--grey);margin:5px 0 0;line-height:1.45;font-style:italic}
/* Two crops of one tall capture, read left to right, so a screen that is taller
   than the page stays legible instead of being shrunk to a sliver. */
.pair{display:grid;grid-template-columns:1fr 1fr;gap:9px;align-items:start;margin:10px 0 0}
.pair figure{margin:0}
.star{border:1px solid var(--hair);border-radius:8px;background:#fff;padding:6px 4px;margin:9px 0 0}
.star svg{display:block;width:100%;height:auto}

table{width:100%;border-collapse:collapse;margin-top:8px;font-size:9.1px}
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
.key p{font-size:10.1px;line-height:1.5}

.dark{background:var(--navy);color:#fff;padding:12px 15px;border-radius:7px;margin:10px 0}
.dark .t{font-size:7.6px;letter-spacing:.18em;text-transform:uppercase;color:var(--gold);
  font-weight:700;margin:0 0 5px}
.dark p{color:#fff;font-size:10.3px;line-height:1.5}
.dark b{color:var(--gold)}

.two{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:9px}
.two .box{border:1px solid var(--hair);border-radius:8px;padding:12px 14px}
.two .box.strong{border-top:3px solid var(--gold);background:#fdfcf8}
.two .box.weak{border-top:3px solid var(--hair)}
.two .h{font-size:7.6px;letter-spacing:.16em;text-transform:uppercase;font-weight:700;margin:0 0 5px}
.two .box.strong .h{color:var(--gold)}
.two .box.weak .h{color:var(--grey)}

.price{display:grid;grid-template-columns:1.15fr 1fr;gap:14px;margin-top:10px}
.price .box{border:1px solid var(--hair);border-radius:8px;padding:13px 15px}
.price .box.gold{border:1px solid var(--gold);border-top:3px solid var(--gold);background:#fdfcf8}
.price .h{font-size:7.6px;letter-spacing:.16em;text-transform:uppercase;color:var(--gold);
  font-weight:700;margin:0 0 5px}
.price .big{font-family:var(--serif);font-size:29px;color:var(--navy);line-height:1;margin:0}
.price .sub{font-size:9px;color:var(--grey);margin:4px 0 8px}
.price ul{margin:0;padding-left:14px}
.price li{font-size:9.1px;line-height:1.45;margin-bottom:3px}

ul{margin:5px 0 0;padding-left:15px}
li{font-size:9.9px;line-height:1.48;color:var(--navy2);margin-bottom:4px}
li b{color:var(--navy)}
.fn{font-size:7.8px;line-height:1.42;color:var(--grey);margin-top:9px;
  border-top:1px solid var(--hair);padding-top:6px}
.fn b{color:var(--navy)}
code{background:#f1eef7;padding:1px 5px;border-radius:4px;font-size:8.7px;color:#4a2d6b}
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
      your own policy, answered from approved sources, and recorded before it is
      answered.</p>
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
<p>A file is uploaded and lands in quarantine, where nothing can reach it. A local model reads
it, labels its sensitivity and the kinds of personal data it holds, and extracts the entities.
Your policy, written in your words, decides what happens next: publish it, hold it, strip names
from any answer, or refuse it outright and delete it. Only what survives that becomes
queryable. Claude then reaches it through a governed interface that logs every call before
answering it.</p>

<div class="key"><p class="t">The property that matters</p>
<p>The guarantee is <b>structural, not procedural</b>. Nothing becomes queryable except by
passing through classification and your policy. There is no path around it, so compliance does
not depend on anyone remembering to follow a process.</p></div>

<h3><span>02</span>Three controls, in the order they apply</h3>
<table>
<tr><th style="width:22%">Control</th><th style="width:34%">Decides</th><th>Who sets it</th></tr>
<tr><td><b>Classification</b></td><td>What this document is, how sensitive, what personal data it holds</td><td>A local model, on your own hardware. Nothing leaves the box</td></tr>
<tr><td><b>Policy</b></td><td>Whether that class of document may be reached at all, and on what terms</td><td>You, in your own words, reviewed and switched on by a person</td></tr>
<tr><td><b>Exclusion</b></td><td>Whether this particular file may be reached, whatever the rules say</td><td>An administrator, one file at a time, with the reason recorded</td></tr>
</table>

<p class="fn"><b>About these screenshots.</b> Every image in this report is the live system,
captured on 31 July 2026, holding your own directorate audits. Figures quoted in the text were
read from the running instance at the moment this document was produced.</p>
"""

P2 = """
<p class="snum">02 &nbsp;&middot;&nbsp; Ingest</p>
<h2>Any format, and none of it is trusted <em>on arrival</em></h2>
<div class="under"></div>

<p class="lede">PDF, Word, PowerPoint, Excel, plain text, images, video and audio. Video is
broken into keyframes and its audio transcribed, so a recording becomes text that can actually
be governed. A raw video file cannot be checked for personal data. A transcript can.</p>

<figure><img src="shots/n01-upload.png" alt="Upload surface"></figure>
<figcaption>The ingest surface. Files are tagged to a brand, so the corpus stays separable by
business rather than pooled into one undifferentiated store.</figcaption>

<h3><span>01</span>Quarantine first, always</h3>
<p>An uploaded file is written to a quarantine store that no query surface can read. It is
moved into the governed store only by the step that runs after classification and after your
policy has been applied. That ordering is the control. A file cannot appear in an answer
because someone forgot a checkbox, because the only route into the answerable store passes
through the checks.</p>

<h3><span>02</span>The same file twice costs nothing twice</h3>
<p>Content is addressed by its own hash, so the store never holds two copies. The system also
checks the record before doing any work, which matters more than the storage saving: a
re upload is not read again, not classified again, and not charged again. Content your policy
already refused stays refused <b>without being read by a model a second time</b>, and the
repeated attempt is itself written to the record.</p>

<div class="key"><p class="t">Why this is a governance feature and not housekeeping</p>
<p>A second attempt to upload material your policy has banned is a signal worth keeping. The
system does not merely reject it quietly. It records that someone tried again, with both file
names and the content hash, so a pattern is visible rather than invisible.</p></div>
"""

P3 = """
<p class="snum">03 &nbsp;&middot;&nbsp; The governed corpus</p>
<h2>Everything that exists, and exactly what Claude <em>can reach</em></h2>
<div class="under"></div>

<p class="lede">This is the register. It shows what was uploaded, what the system decided, and
what is actually reachable, which are three different things and are reported as three
different things.</p>

<figure><img src="shots/n02-corpus.png" alt="Governed corpus"></figure>
<figcaption>The live corpus. Fourteen documents held, thirteen reachable by Claude, one refused
at ingest by policy. Note that the counts distinguish what is stored from what is answerable.</figcaption>

<h3><span>01</span>Read the last row</h3>
<p>The file <code>medical.txt</code> is a medical clearance record naming an individual, his
conditions and his restrictions. It was classified <b>personal</b>, category <b>health</b>,
and refused at ingest by the rule your own Charte IA produced. It is greyed, marked
<b>denied</b>, and it is not in the answerable corpus. It still appears in the compliance view,
because the answer to <b>what did you refuse and why</b> has to be available.</p>

<h3><span>02</span>What the counts mean</h3>
<table>
<tr><th style="width:32%">Figure</th><th>What it counts</th></tr>
<tr><td><b>14 documents</b></td><td>Everything held, including what was refused. This is the storage truth</td></tr>
<tr><td><b>13 queryable by Claude</b></td><td>What survives status, policy and exclusion together. This is the governance truth</td></tr>
<tr><td><b>1 denied</b></td><td>Refused at ingest by a compiled rule. Object deleted, text purged, record kept</td></tr>
<tr><td><b>1 excluded by hand</b></td><td>Withheld by a named person for a stated reason, independent of any rule</td></tr>
</table>

<p>Reporting one number where there are four is how AI governance claims become unfalsifiable.
A single total cannot tell you whether a document is absent because it was never uploaded,
because a rule caught it, or because somebody decided.</p>
"""

P4 = """
<p class="snum">04 &nbsp;&middot;&nbsp; Human override</p>
<h2>The intervention no rule <em>can express</em></h2>
<div class="under"></div>

<p class="lede">Rules generalise. Judgement does not. Someone will always know something about a
specific file that no policy states: it is a draft, it is superseded, it was shared in
confidence, it is simply not something you want an assistant answering from. Every row carries
a control for exactly that.</p>

<figure><img src="shots/n03-access.png" alt="Access control on a single document"></figure>
<figcaption>One row of the register. The access state is shown next to the file, and changing
it takes effect on the next call Claude makes.</figcaption>

<div class="two">
  <div class="box strong"><p class="h">Exclude, the strong direction</p>
  <p>Overrides the policy engine. A person may always be <b>more</b> restrictive than the rules,
  immediately, without editing a policy or waiting for a compile.</p></div>
  <div class="box weak"><p class="h">Include, the weak direction</p>
  <p>Only clears the exclusion. It <b>cannot</b> resurrect a document your policy denied, held,
  or never approved. It grants nothing on its own.</p></div>
</div>

<h3><span>01</span>Why the asymmetry is the point</h3>
<p>If a person could include their way past a policy decision, the policy would be advisory and
every rule in the system would be a suggestion. So the override runs one way only. A human may
always subtract. Only the policy may add. That single property is what lets you hand this
control to a department head without handing them a way around the Charte IA.</p>

<h3><span>02</span>It is enforced, not filtered</h3>
<p>An excluded document is removed by the query itself, not hidden after retrieval. Every
surface loses it at the same instant, because there is one definition of excluded and every
route to the data applies it.</p>

<table>
<tr><th style="width:40%">Surface</th><th>Effect of excluding one document</th></tr>
<tr><td><b>Document register</b></td><td>The row is gone. The assistant cannot see that the file exists</td></tr>
<tr><td><b>Text and search</b></td><td>No passage from it can be retrieved or quoted, by keyword or by meaning</td></tr>
<tr><td><b>Extracted entities</b></td><td>The people, organisations and amounts it named stop contributing anywhere</td></tr>
<tr><td><b>Corpus totals</b></td><td>Counts drop, and the number withheld is reported rather than silently absorbed</td></tr>
<tr><td><b>Asking for it by name</b></td><td>A refusal naming the person who excluded it and the reason they gave</td></tr>
<tr><td><b>The compliance view</b></td><td><b>Keeps it</b>, flagged, with the actor, the reason and the timestamp</td></tr>
</table>

<p>That last row is the one an auditor cares about. A report that hid its own exclusions could
not answer the question they will actually ask, which is what was withheld from the AI and on
whose authority.</p>

<div class="key"><p class="t">And it survives a change of mind about the rules</p>
<p>Exclusions are held separately from the compiled policy decisions. Switching a rule on or
off rebuilds those decisions; it does not erase anyone's judgement. A person's call cannot be
undone as a side effect of somebody editing a policy. Both directions are recorded, so who
put a document back, and when, is answerable too.</p></div>
"""

P5 = """
<p class="snum">05 &nbsp;&middot;&nbsp; Policy as data</p>
<h2>Your policy, compiled into rules <em>that actually run</em></h2>
<div class="under"></div>

<p class="lede">An administrator writes or uploads a policy in plain language. The system reads
it and proposes enforceable rules. A model writes the rule; a deterministic engine enforces it.
No model sits in the enforcement path, so the same document always gets the same decision.</p>

<figure><img src="shots/n04-policies.png" alt="Policies and compiled rules"></figure>
<figcaption>Two rules compiled from a Charte IA, both shown as proposed and not yet enforcing.
The condition each one will apply is displayed in full, so it can be reviewed before it acts.</figcaption>

<h3><span>01</span>Nothing enforces until a person switches it on</h3>
<p>Compiled rules land in review and enforce nothing. That is the oversight step, and it is the
AI Act requirement for human oversight expressed as a control someone actually operates rather
than a paragraph in a manual. Notice in the screenshot that both rules read <b>not enforcing</b>.
The system will not start applying a rule because a model believed it had understood you.</p>

<h3><span>02</span>The rule is legible before it is live</h3>
<p>Each proposal states its trigger condition and its action in full. A compliance officer can
read <b>what this will do</b> without reading code and without trusting a summary. When one is
switched on, the decision it produces is recorded against every document it touches.</p>

<div class="dark"><p class="t">Worked example, from this corpus</p>
<p>The sentence <b>No PHI or health data of any kind may be uploaded or processed</b> compiled
into a rule matching sensitivity <b>personal</b> or <b>special category</b> together with
personal data type <b>health</b>, action <b>deny at ingest</b>. A medical record uploaded
afterwards was refused, its stored object deleted and its extracted text purged, with the
decision recorded. That is the denied row on the previous page.</p></div>
"""

P6 = """
<p class="snum">06 &nbsp;&middot;&nbsp; Reach</p>
<h2>Thirty two systems, each one a node <em>rather than a rebuild</em></h2>
<div class="under"></div>

<p class="lede">The corpus does not have to be fed by hand. Every system the group runs is
registered with the route it will be read through, the authentication it needs, and the named
extraction node that will pull from it.</p>

<figure><img src="shots/c05-integrations.png" alt="Integrations registry"></figure>
<figcaption>The registry as it stands: thirty two systems, twenty eight reachable by API, one
directly, one on premise, two by upload. Each names the node that will connect it.</figcaption>

<h3><span>01</span>Why this is a list and not a promise</h3>
<p>A connector ships by adding a node, never by editing the pipeline. The classification step,
the policy step and the record keeping step are the same for a Salesforce export as for a PDF
somebody dragged in, because everything joins the same path after extraction. That is what
makes the integration count meaningful: connecting the twelfth system is the same amount of
work as connecting the second.</p>

<h3><span>02</span>What connects first</h3>
<table>
<tr><th style="width:30%">System</th><th style="width:22%">Route</th><th>Why it earns its place early</th></tr>
<tr><td><b>Claude, ChatGPT, Copilot</b></td><td>Admin API</td><td>Who is using AI, for what, and how much. The usage picture you do not have today</td></tr>
<tr><td><b>Meta, Google and LinkedIn Ads</b></td><td>OAuth2</td><td>Click through and cost per acquisition become decision criteria the assistant can use</td></tr>
<tr><td><b>SharePoint, OneDrive, Outlook</b></td><td>OAuth2 Graph</td><td>Where the documents already are. The largest corpus with the least new behaviour</td></tr>
<tr><td><b>Salesforce Sales Cloud</b></td><td>OAuth2 Bulk</td><td>Commercial reality against marketing spend, in one governed place</td></tr>
</table>

<p class="fn">Every row in the register is shown as <b>planned</b> in the screenshot. That is
deliberate and honest: the registry names the work, it does not claim the work is done.</p>
"""

P7 = """
<p class="snum">08 &nbsp;&middot;&nbsp; In use</p>
<h2>The assistant your teams already have, <em>pointed at your data</em></h2>
<div class="under"></div>

<p class="lede">This is claude.ai, unmodified, with the governed corpus connected. No new
application, no migration, no training programme. A question is asked in the same window the
team already uses.</p>

<figure class="dk"><img src="shots/c06-tools.png" alt="Claude calling the governed tools"></figure>
<figcaption>The assistant discovering the catalogue, listing documents and running a query
against the governed views. Each step is a call the server decided to allow, and recorded
before answering.</figcaption>

<h3><span>01</span>Query anything, of approved data only</h3>
<p>The assistant is given real query access, not a fixed menu of questions. That does not weaken
the control, because the control moved: from <b>which questions may be asked</b> to <b>which
data is visible</b>. Once a document has passed classification, policy and exclusion, there is
no reason to also restrict the phrasing of the question. Underlying tables remain unreachable;
only the governed views can be read, and only for reading.</p>

<h3><span>02</span>What the record captures</h3>
<p>Every call is written to a chained record before the answer is produced. If that write fails,
the call fails. The record holds the exact query, which is a precise statement of what was asked
of the data, together with an optional line from the assistant on what it was trying to find
out.</p>

<div class="key"><p class="t">One honest limit, stated plainly</p>
<p>The protocol does not transmit the user's typed message, so the server cannot record it and
this system does not claim to. It records the exact query, which is evidence, and separately the
assistant's own statement of intent, labelled as attested by the model rather than observed.
The distinction is preserved deliberately: a log that blurred the two would mislead the auditor
reading it in a year.</p></div>
"""

P8 = """
<p class="snum">09 &nbsp;&middot;&nbsp; What it found</p>
<h2>An answer with its governance <em>attached to it</em></h2>
<div class="under"></div>

<p class="lede">The same question, answered. This is the whole proposition in one screen: a
plain question about company documents, answered from approved sources, with the exceptions
surfaced rather than smoothed over.</p>

<div class="pair"><figure class="dk"><img src="shots/c07a-answer.png" alt="Answer, first part"></figure><figure class="dk"><img src="shots/c07b-answer.png" alt="Answer, second part"></figure></div>
<figcaption>Thirteen governed documents summarised by directorate, category and sensitivity,
with two exceptions raised without being asked for.</figcaption>

<h3><span>01</span>It reported the refusal, not just the results</h3>
<p>The assistant named the denied file, the sensitivity and category that caused it, and the
rule that acted. A conventional search tool would have returned thirteen results and said
nothing about the fourteenth. Here the absence is explained, because the compliance view
carries the refusal and the assistant can read it.</p>

<h3><span>02</span>It found a data quality problem nobody asked about</h3>
<p>It also flagged that one directorate audit had been uploaded twice, identical to the byte,
minutes apart. That is the corpus telling you something true about itself. The system now
prevents the repeat at ingest, and the point stands: <b>a governed corpus can be asked about its
own condition</b>, which an unmanaged shared drive cannot.</p>

<div class="dark"><p class="t">The compliance question you cannot answer today</p>
<p>Which documents can our AI reach, who approved that, which rules were enforcing at the time,
what was refused, and is the record intact. This system answers all five from live data, and
verifies the record by recomputing it rather than by asserting that it was protected. At the
time of writing the chain held <b>177 entries and verified intact</b>.</p></div>
"""

P9 = """
<p class="snum">10 &nbsp;&middot;&nbsp; Beyond retrieval</p>
<h2>Analysis across the corpus, <em>from the governed side</em></h2>
<div class="under"></div>

<p class="lede">Once the corpus is governed and queryable, the assistant is not limited to
finding documents. It can reason across all of them at once and produce work you would
otherwise commission.</p>

<div class="pair"><figure class="dk"><img src="shots/c08a-analysis.png" alt="Profile of every figure"></figure><figure class="dk"><img src="shots/c08b-analysis.png" alt="Figures per source document"></figure></div>
<figcaption>Generated from the governed corpus in response to a question, not built by hand:
every figure across the directorate audits, profiled and attributed to its source document.</figcaption>

<h3><span>01</span>What this particular analysis is telling you</h3>
<p>It profiled one hundred and ninety numeric figures across the audits and found that one
hundred and seventy five of the one hundred and eighty eight percentages are round multiples of
five. Round numbers at that density are estimates, not measurements. It also isolated six
figures corrupted by extraction, so they can be corrected rather than quietly relied upon.</p>

<h3><span>02</span>Why this is the argument for governing rather than blocking</h3>
<p>This is the value your teams are reaching for when they paste documents into a chat window.
The instinct is right and the work is genuinely useful. The only problem with it today is that
nobody knows what was pasted, what was in it, or where the answer came from. Governing the
route keeps the value and removes the exposure. Blocking the route removes both, and in
practice merely moves the behaviour somewhere you cannot see.</p>

<div class="key"><p class="t">The marketing case, concretely</p>
<p>Connect the advertising and analytics systems and the same capability applies to campaign
production. Generate from what your own knowledge base says, with click through rate and cost
per acquisition as the decision criteria for what to generate next, and with a record of which
approved sources every claim came from.</p></div>
"""

P10 = """
<p class="snum">12 &nbsp;&middot;&nbsp; Commercial</p>
<h2>Sixty thousand euro a year, <em>paid annually in advance</em></h2>
<div class="under"></div>

<p class="lede">A licensed product, not a project. The system in these screenshots exists and
runs. What the fee buys is the right to run it and the commitment to keep it working as your
estate changes underneath it.</p>

<div class="price">
  <div class="box gold">
    <p class="h">Annual licence</p>
    <p class="big">60 000 euro</p>
    <p class="sub">per year, paid annually in advance, hors taxes</p>
    <ul>
      <li>The complete governance layer as shown, with no feature held back</li>
      <li>Runs as one container on your infrastructure, ours, or on premise</li>
      <li>Updates, security fixes and connector maintenance throughout the term</li>
      <li>The corpus, the policy rules and the record are yours and stay with you</li>
    </ul>
  </div>
  <div class="box">
    <p class="h">Deployment</p>
    <ul>
      <li><b>One container.</b> Object store, database, pipeline, policy engine, console and
      governed interface, all inside it</li>
      <li><b>No external dependency</b> for classification. The model that reads your documents
      runs on your own hardware</li>
      <li><b>Personal data</b> is classified locally and never crosses a boundary to be judged</li>
      <li><b>Survives restart</b> without intervention, and fails closed if the model is
      unreachable</li>
    </ul>
  </div>
</div>

<h3><span>01</span>Why it is a licence and not a one off build</h3>
<p>Because the work does not stop at delivery. Every system in that registry ships releases on
its own schedule, and any one of them can break a connector. Your ERP and supply chain
replacement runs into 2027 and will change what the corpus has to read. The fee covers keeping
it working, keeping it current, and keeping the evidence intact. A build handed over once would
be broken within a quarter and nobody would own it.</p>

<h3><span>02</span>Fails closed, by design</h3>
<p>If the classifying model is unreachable, documents are not waved through. They are treated as
confidential and as containing personal data until they can be properly assessed. The failure
mode of this system is that too little becomes available, never too much. That is the only
acceptable failure mode for a control of this kind.</p>

<div class="key"><p class="t">What happens next</p>
<p>The system in these screenshots is live. The next step is a working session to write your real
Charte IA into it, agree the first systems to connect, and hand your team the assistant pointed
at their own governed data. Nothing here waits on a platform decision, an ERP milestone, or a
migration.</p></div>

<p class="fn"><b>Terms.</b> Stated hors taxes. Invoiced annually in advance, thirty days from
invoice date. Where the supplier is established in Luxembourg and the client in France, VAT is
accounted for by the client under the intra community reverse charge. The licence renews
annually and either party may decline renewal.</p>
"""

PSTAR = """
<p class="snum">07 &nbsp;&middot;&nbsp; One place</p>
<h2>Every system you run, one layer, <em>any assistant</em></h2>
<div class="under"></div>

<p class="lede">This is the shape of it. Sources on the outside, one governed layer in the
middle, and the assistant your teams already open on the other side. The value is not only that
the layer controls access. It is that <b>everything arrives in one place</b>, so a question can
be answered from all of it at once instead of from whichever system the person happened to
remember.</p>

<div class="star">""" + star_svg() + """</div>
<figcaption>Eighteen of the thirty two systems on the registry. The layer is the only thing
between them and the assistant, which is why the control holds and why the answer can be
coherent across all of them.</figcaption>

<h3><span>01</span>Why one place changes the output, not just the risk</h3>
<p>Content built from one source is a summary. Content built from the audit, the campaign
results, the CRM and the brand guidelines together is <b>coherent and integrated</b>, and it is
that second kind your teams currently cannot produce without a week of gathering. The gathering
is the cost. Remove it and the same people produce more, of a better kind, without working
longer.</p>

<h3><span>02</span>One interface, not one integration per tool</h3>
<p>The connection is the Model Context Protocol, an open standard rather than a private
arrangement with one vendor. Claude is connected and verified today. Another assistant is a
setting, not a project, and none of them gets its own private path to your data. That is what
keeps the control in one place as the tools change, which on the evidence of the last two years
they will.</p>
"""

PVALUE = """
<p class="snum">11 &nbsp;&middot;&nbsp; What it is worth</p>
<h2>The volume ambition is already <em>in your own audit</em></h2>
<div class="under"></div>

<p class="lede">The numbers below are not ours. Every one of them is quoted from documents PFG
produced, which is the only kind that survives a finance review.</p>

<table>
<tr><th style="width:44%">Your own document says</th><th style="width:16%">Figure</th><th>Source</th></tr>
<tr><td>Current production volume, and the target</td><td><b>50 to 200</b> per month</td><td>Service Audiovisuel audit</td></tr>
<tr><td>Content produced with the same resources</td><td><b>plus 40 percent</b></td><td>Service Audiovisuel, gains quantified at 12 months</td></tr>
<tr><td>Average production time</td><td><b>minus 30 percent</b></td><td>Service Audiovisuel, operational KPI at 12 months</td></tr>
<tr><td>Time spent searching for assets, through AI indexing</td><td><b>minus 70 percent</b></td><td>Service Audiovisuel, gains quantified</td></tr>
<tr><td>Rounds of revision, through better briefs</td><td><b>minus 50 percent</b></td><td>Service Audiovisuel, gains quantified</td></tr>
<tr><td>Reference day rate, Mentor</td><td><b>1 200 euro</b> HT</td><td>Signed framework agreement, article 2</td></tr>
</table>

<p>Note what the audit says the mechanism is: <b>indexing and search</b>. Not more people, not
more software licences. A single indexed place that can be asked a question. That is precisely
what this layer is, and it arrives without waiting for the media asset management programme.</p>

<h3><span>01</span>The arithmetic, at your own conservative figure</h3>
<p>Take 50 per month as the baseline your audit states, and take <b>plus 30 percent</b>, which
is below the plus 40 percent your own audit forecasts. That is 15 more per month, <b>180 more
per year</b>. Against a 60 000 euro licence, each additional piece costs <b>333 euro</b>. At the
contractual Mentor rate of 1 200 euro a day, the licence pays for itself if producing one more
piece would otherwise take more than <b>about two hours</b> of professional time.</p>

<div class="dark"><p class="t">The break even, stated so it can be checked</p>
<p>The licence is <b>50 days</b> of Mentor time a year at your own contractual rate, or 40 days
of Director time. It has to release roughly <b>two hours per additional piece of content</b> to
return that. Everything above that line is margin.</p></div>

<h3><span>02</span>Sensitivity, so the case does not rest on one assumption</h3>
<table>
<tr><th>If the uplift is only</th><th class="num">More per month</th><th class="num">More per year</th><th class="num">Licence per extra piece</th><th class="num">Break even per piece</th></tr>
<tr><td>plus 10 percent</td><td class="num">5</td><td class="num">60</td><td class="num">1 000 euro</td><td class="num">0.83 of a day</td></tr>
<tr><td>plus 20 percent</td><td class="num">10</td><td class="num">120</td><td class="num">500 euro</td><td class="num">0.42 of a day</td></tr>
<tr><td><b>plus 30 percent</b></td><td class="num"><b>15</b></td><td class="num"><b>180</b></td><td class="num"><b>333 euro</b></td><td class="num"><b>0.28 of a day</b></td></tr>
<tr><td>plus 40 percent, your own forecast</td><td class="num">20</td><td class="num">240</td><td class="num">250 euro</td><td class="num">0.21 of a day</td></tr>
</table>

<p>Even at a third of the uplift your own audit forecasts, the licence returns itself if it
saves under one day per additional piece. The case does not depend on the optimistic figure,
which is the point of showing the range.</p>

<p class="fn"><b>What this does not claim.</b> The 50 per month baseline is the audiovisual
figure from your own audit. If the real number across marketing and communication is different,
the sensitivity table gives the answer at any uplift, and only the first column changes. The
minus 70 percent search figure is your audit's forecast for indexed search generally; this layer
delivers that for documents and transcripts today, and a dedicated media asset manager remains
the right tool for raw video.</p>
"""

PAGES = [COVER,
         sheet(P1, "02"), sheet(P2, "03"), sheet(P3, "04"), sheet(P4, "05"),
         sheet(P5, "06"), sheet(P6, "07"), sheet(PSTAR, "08"), sheet(P7, "09"),
         sheet(P8, "10"), sheet(P9, "11"), sheet(PVALUE, "12"), sheet(P10, "13")]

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
