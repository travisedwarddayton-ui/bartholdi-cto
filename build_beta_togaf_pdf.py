#!/usr/bin/env python3
"""TOGAF ADM walkthrough for the Beta France field sales copilot.

One pass through every phase of the Architecture Development Method, tailored to
this engagement rather than recited: Preliminary, A to H, and Requirements
Management at the centre, which for once is not a document but the executable
requirement tree in beta/requirements-graph.

Primary sources, in order of authority, matching the evidence keys the tree uses:

    P n     Bartholdi_Labs_Beta_France_Proposal_Build_Run_EN_V2.pptx, slide n.
            PROP BETA 2026 001, 5 August 2026, Yves Cabanac. Arrived by Taildrop
            at 17:27 on 5 August 2026. THE CLIENT FACING PROPOSAL, and therefore
            the authority. Where it and any other source disagree, it wins.
    E1..E4  Rafael Zamora Riesco, email of 5 August 2026 16:13 CEST.
    S n.n   Complete project specification v2.0 of 3 August 2026, Yves Cabanac.
    T:line  Call transcript of 5 August 2026 13:16 to 13:29 CEST.
    G       beta/requirements-graph, run of 5 August 2026: 124 nodes, 75 leaves,
            129 assertions, coherence and assertion success both at 100 percent.

Copy rule: no em dashes, no en dashes, no pipes and no hyphens in my own prose.
The checker at the bottom strips code and mono spans and fails the build on a
stray character.
"""
from __future__ import annotations

import html as htmllib
import math
import pathlib
import re
import subprocess
import sys

HERE = pathlib.Path(__file__).parent
HTML = HERE / "beta_togaf.html"
PDF = HERE / "Beta_TOGAF_ADM_05Aug2026.pdf"

CSS = """
:root{
  --navy:#16233f; --ink:#232b3d; --grey:#6b7280; --hair:#dfe2e8;
  --bronze:#8a6234; --green:#2f6b4f; --amber:#8a6a2f; --red:#8c3b32;
  --off:#f6f7f9;
  --serif:"Instrument Serif",Georgia,serif;
  --sans:"Instrument Sans","Helvetica Neue",Arial,sans-serif;
  --mono:"JetBrains Mono","DejaVu Sans Mono",monospace;
}
*{box-sizing:border-box}
html,body{margin:0}
@page{size:A4;margin:13mm 12mm 13mm 12mm}
body{font-family:var(--sans);color:var(--ink);font-size:9.9px;line-height:1.5;
  -webkit-font-smoothing:antialiased}
p{margin:0 0 5px}

.cover{border-bottom:2.5px solid var(--bronze);padding-bottom:8px;margin-bottom:10px}
.kick{font-size:7.4px;letter-spacing:.24em;text-transform:uppercase;color:var(--bronze);
  font-weight:700;margin:0}
h1{font-family:var(--serif);font-weight:400;font-size:32px;line-height:1.03;
  margin:5px 0 4px;color:var(--navy);letter-spacing:-.2px}
.sub{font-size:9.2px;color:var(--grey);margin:0;line-height:1.48}

h2{font-size:8.4px;letter-spacing:.2em;text-transform:uppercase;color:var(--bronze);
  font-weight:700;margin:11px 0 6px;display:flex;align-items:center;gap:9px;break-after:avoid}
h2:after{content:"";flex:1;height:1px;background:var(--hair)}
h2 .ph{font-family:var(--serif);font-size:15px;letter-spacing:0;color:var(--navy);
  text-transform:none}
h3{font-size:10.2px;color:var(--navy);margin:9px 0 4px;font-weight:700;break-after:avoid}
h3 .ref{font-weight:400;font-size:8px;color:var(--grey);letter-spacing:.03em}

.lead{font-size:10.8px;line-height:1.52}
b{color:var(--navy)}

.grid2{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}

.box{border:1px solid var(--hair);padding:7px 9px 8px;background:#fff;break-inside:avoid}
.box.on{border-left:3px solid var(--green)}
.box.off{border-left:3px solid var(--red);background:var(--off)}
.box.watch{border-left:3px solid var(--amber)}
.box .t{font-size:9.3px;font-weight:700;color:var(--navy);margin-bottom:2px}
.box p{margin:0;font-size:8.9px;line-height:1.42}
.box .tag{font-size:6.6px;letter-spacing:.12em;text-transform:uppercase;font-weight:700;
  color:var(--grey);display:block;margin-bottom:2px}

table{width:100%;border-collapse:collapse;margin:3px 0 7px;font-size:8.9px}
th{text-align:left;font-size:6.9px;letter-spacing:.14em;text-transform:uppercase;
  color:var(--grey);font-weight:700;border-bottom:1px solid var(--navy);padding:0 7px 3px 0;
  vertical-align:bottom}
td{padding:3.6px 7px 3.6px 0;border-bottom:1px solid var(--hair);vertical-align:top;line-height:1.4}
td.n{font-variant-numeric:tabular-nums;white-space:nowrap;color:var(--navy);font-weight:700}
td.r,th.r{text-align:right}
tr{break-inside:avoid}
.mono{font-family:var(--mono);font-size:8.2px;color:var(--navy)}

ul{margin:0 0 7px;padding-left:14px}
li{margin-bottom:2px;line-height:1.4}

.foot{border-top:1px solid var(--navy);padding-top:6px;margin-top:11px;font-size:8px;
  color:var(--grey);line-height:1.44;break-inside:avoid}
.foot b{color:var(--navy)}

.seam{background:#fdf8ef;border:1px solid #e8d9bd;border-left:3px solid var(--amber);
  padding:7px 9px;margin:7px 0;font-size:8.9px;line-height:1.44;break-inside:avoid}
.seam .t{font-size:7px;letter-spacing:.14em;text-transform:uppercase;font-weight:700;
  color:var(--amber);margin-bottom:2px}
.gate{background:#f1f6f3;border:1px solid #cfe0d6;border-left:3px solid var(--green);
  padding:7px 9px;margin:7px 0;font-size:8.9px;line-height:1.44;break-inside:avoid}
.gate .t{font-size:7px;letter-spacing:.14em;text-transform:uppercase;font-weight:700;
  color:var(--green);margin-bottom:2px}

.wheelwrap{display:grid;grid-template-columns:92mm 1fr;gap:10px;align-items:start;
  break-inside:avoid;margin:4px 0 8px}
.io{border:1px solid var(--hair);background:var(--off);padding:7px 9px;break-inside:avoid;
  margin:4px 0 7px}
.io .r{display:grid;grid-template-columns:20mm 1fr;gap:8px;font-size:8.7px;padding:3px 0;
  border-top:1px solid var(--hair);line-height:1.4}
.io .r:first-child{border-top:none}
.io .r .k{font-size:6.8px;letter-spacing:.12em;text-transform:uppercase;font-weight:700;
  color:var(--bronze);padding-top:2px}
"""

# ---------------------------------------------------------------- ADM wheel

PHASES = [
    ("A", "Architecture Vision"),
    ("B", "Business Architecture"),
    ("C", "Information Systems"),
    ("D", "Technology Architecture"),
    ("E", "Opportunities and Solutions"),
    ("F", "Migration Planning"),
    ("G", "Implementation Governance"),
    ("H", "Change Management"),
]


def wheel() -> str:
    cx, cy, r = 168, 168, 108
    parts = [
        '<svg viewBox="0 0 336 336" width="100%" role="img" '
        'aria-label="The Architecture Development Method cycle">',
        f'<circle cx="{cx}" cy="{cy}" r="150" fill="none" stroke="#dfe2e8" stroke-width="1"/>',
    ]
    for i, (letter, name) in enumerate(PHASES):
        ang = -math.pi / 2 + i * (2 * math.pi / len(PHASES))
        x, y = cx + r * math.cos(ang), cy + r * math.sin(ang)
        nxt = -math.pi / 2 + ((i + 1) % len(PHASES)) * (2 * math.pi / len(PHASES))
        mid = (ang + nxt) / 2 if nxt > ang else (ang + nxt + 2 * math.pi) / 2
        ax, ay = cx + 150 * math.cos(mid), cy + 150 * math.sin(mid)
        parts.append(
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="30" fill="#fff" stroke="#16233f" '
            f'stroke-width="1.2"/>'
        )
        parts.append(
            f'<text x="{x:.1f}" y="{y - 5:.1f}" text-anchor="middle" '
            f'font-family="Georgia,serif" font-size="17" fill="#8a6234">{letter}</text>'
        )
        words = name.split()
        half = (len(words) + 1) // 2
        l1, l2 = " ".join(words[:half]), " ".join(words[half:])
        parts.append(
            f'<text x="{x:.1f}" y="{y + 7:.1f}" text-anchor="middle" '
            f'font-family="Helvetica,Arial" font-size="6.2" fill="#232b3d">{l1}</text>'
        )
        if l2:
            parts.append(
                f'<text x="{x:.1f}" y="{y + 15:.1f}" text-anchor="middle" '
                f'font-family="Helvetica,Arial" font-size="6.2" fill="#232b3d">{l2}</text>'
            )
        parts.append(
            f'<circle cx="{ax:.1f}" cy="{ay:.1f}" r="2.6" fill="#8a6234"/>'
        )
    parts.append(
        f'<circle cx="{cx}" cy="{cy}" r="46" fill="#16233f"/>'
        f'<text x="{cx}" y="{cy - 8}" text-anchor="middle" font-family="Georgia,serif" '
        f'font-size="12" fill="#ffffff">Requirements</text>'
        f'<text x="{cx}" y="{cy + 5}" text-anchor="middle" font-family="Georgia,serif" '
        f'font-size="12" fill="#ffffff">Management</text>'
        f'<text x="{cx}" y="{cy + 19}" text-anchor="middle" font-family="Helvetica,Arial" '
        f'font-size="6.4" fill="#c9b79c">124 nodes, 129 assertions</text>'
    )
    parts.append("</svg>")
    return "".join(parts)


def io(rows: list[tuple[str, str]]) -> str:
    out = ['<div class="io">']
    for k, v in rows:
        out.append(f'<div class="r"><div class="k">{k}</div><div>{v}</div></div>')
    out.append("</div>")
    return "".join(out)


# ---------------------------------------------------------------- document

COVER = """
<div class="cover">
  <p class="kick">Bartholdi Labs, enterprise architecture</p>
  <h1>Beta France field sales copilot</h1>
  <p class="sub">One pass through the TOGAF Architecture Development Method, tailored to this
  engagement rather than recited. Client Beta France, a subsidiary of Beta Utensili. Sponsor
  Mathias Haudebert. Engagement owner Yves Cabanac. Architecture owner Travis Dayton, group CTO.<br>
  Issued 5 August 2026, against proposal PROP BETA 2026 001 of the same day.</p>
</div>
"""

INTRO = """
<p class="lead">The method is used here for the reason it exists: this engagement has a sponsor who
wants field productivity, a group IT function that gates data access, a subsidiary rollout waiting
behind the pilot, and a proposal already with the client. Those four pull in different directions,
and the ADM is what keeps one architecture answering all of them. <b>Requirements Management sits at
the centre, and for once it is not a document.</b> It is an executable requirement tree of 124 nodes
and 129 assertions that fails closed, so every phase below cites nodes rather than intentions.</p>
"""

WHEEL = f"""
<div class="wheelwrap">
  <div>{wheel()}</div>
  <div>
    <h3>How the method is tailored</h3>
    <p>Full ADM, single cycle, compressed to the proposal's own rhythm: framing, one decisive sprint,
    a ninety day pilot, then industrialisation. Phases B, C and D are worked together rather than
    sequentially, because the sponsor already has a working preversion in the field and the
    architecture has to explain what exists before it can propose what is next.</p>
    <p><b>Preliminary and Phase A run inside framing.</b> B, C and D are the framing deliverable
    itself. E and F produce the firm quote. G is the pilot. H is the group rollout.</p>
    <h3>What is different from a textbook pass</h3>
    <p>Requirements Management is executable. A change of scope is a change to one file, and the gate
    tells you within seconds whether the architecture still satisfies it. That is why the phases below
    can be short: the traceability they would normally carry lives in the tree.</p>
    <p>The evidence hierarchy is explicit and enforced. <b>P</b> is the client facing proposal and
    outranks everything; <b>E</b> the scope email; <b>S</b> the specification; <b>T</b> the call.
    A requirement with no key must carry a written derivation or it cannot be constructed.</p>
  </div>
</div>
"""

PRELIM = """
<h2><span class="ph">Preliminary</span> Framework and principles</h2>
<p>Establishes who is allowed to make architecture decisions here, and against what.</p>
""" + io([
    ("Input", "Proposal PROP BETA 2026 001; the Letztec group structure, P2; the partner model, P3."),
    ("Output", "Architecture function, principles, governance gates, the repository."),
    ("Node", "The eight rules below are asserted by the gate rather than published as a poster."),
]) + """
<h3>Architecture function and authority</h3>
<p>Bartholdi Labs holds the architecture function within the Letztec group, Luxembourg holding, P2.
Bartholdi Tech is the engineering and delivery backbone; Qytos is the security house. Per P3 the group
CTO carries tech authority and security as a horizontal, so architecture decisions are made in one
place and are not a per project negotiation. On the client side the sponsor is Mathias Haudebert and
the gatekeeper for anything touching data is the Beta group IT director.</p>
<h3>Architecture principles, and how each is enforced</h3>
<table>
  <tr><th style="width:34mm">Principle</th><th>Enforced by</th></tr>
  <tr><td><b>Idempotency</b></td><td>Plan generation is a pure function of a snapshot key; every
      mutating endpoint takes an idempotency key; a replayed offline capture is a no operation and
      the gate asserts it.</td></tr>
  <tr><td><b>Scalability</b></td><td>Stateless services behind a queue. Ten users is a pricing input,
      never a design assumption, and the acceptance harness runs at one hundred.</td></tr>
  <tr><td><b>Modularity</b></td><td>One adapter per source, one schema generating three language
      bindings, the note field order owned in exactly one place.</td></tr>
  <tr><td><b>Reasoning as a graph</b></td><td>Non trivial reasoning is a real graph with verification
      and bounded retry, never a single model call behind a route.</td></tr>
  <tr><td><b>No bandaids</b></td><td>The overnight tour exception is a parameter, not a special case.
      Grounding failures state what is missing rather than guessing a replacement.</td></tr>
  <tr><td><b>Security</b></td><td>Identity from token claims only; no send scope requested; the
      approval identifier is an invariant of the wire format, not a policy.</td></tr>
  <tr><td><b>Operationalisation</b></td><td>Deployed on the client's own Azure from the walking
      skeleton, with latency and approval audit instrumented from day one.</td></tr>
  <tr><td><b>Service boundaries</b></td><td>Four independently deployable processes with explicit
      contracts, and layer rules that the gate refuses to let a module violate.</td></tr>
</table>
<div class="gate"><div class="t">Governance gates established here</div>
  No production data access before the security framework is jointly validated, P10. Framing signature
  before build. Formal acceptance against named criteria closes each milestone, P15, and the gate
  refuses an acceptance recorded against no criteria. An external penetration test gates production
  access, P9.</div>
"""

PHASE_A = """
<h2><span class="ph">Phase A</span> Architecture Vision</h2>
""" + io([
    ("Input", "P4 context, P5 scope, P12 measurement, S2 client and market, S3 productivity thesis."),
    ("Output", "Scope, stakeholders, value, constraints, the go or no go at end of framing."),
    ("Node", "V1 root; the phase nodes P.boot, P.morning, P.visit, P.followup, P.cross."),
]) + """
<h3>The problem in the sponsor's terms</h3>
<p>Beta France serves around two hundred fifty distributors and tens of thousands of end customers
across a catalogue of about sixteen thousand references in fifty seven families, P4 and P6. Six to
seven representatives hold territories of roughly fifteen departments each, S2.1. Selling time is
consumed by route preparation, CRM entry and calls missed during visits. Every hour returned to
selling produces a disproportionate return at that headcount, and every prospection day converted
opens the workshop architecture segment where Beta actually differentiates.</p>
<h3>Stakeholders and what each one needs to see</h3>
<table>
  <tr><th style="width:44mm">Stakeholder</th><th>Concern, and the phase that answers it</th></tr>
  <tr><td><b>Mathias Haudebert</b>, Country Manager, sponsor</td><td>Field productivity he can defend
      upward. Phase A value case, Phase F timeline, Phase G measurement.</td></tr>
  <tr><td><b>Roberto Ciceri</b>, PDG Gruppo Beta</td><td>Whether France is a transferable reference.
      Phase H, and the cockpit first path for agent based subsidiaries.</td></tr>
  <tr><td><b>Beta group IT director</b></td><td>Sovereignty, identity, data access modality. Phase D
      and the Preliminary gates. Holds the key to everything.</td></tr>
  <tr><td><b>The Beta DPO</b></td><td>Lawful basis, register, impact assessment. Phase C data, and
      node R24 which refuses a purpose absent from the register.</td></tr>
  <tr><td><b>Sebastien Guine and Frederic Carlini</b>, pilot representatives</td><td>Whether it saves
      them time on the road. Phase B value stream, and the voice loop hardened first.</td></tr>
  <tr><td><b>Nadine and customer service</b></td><td>Memo quality and no order taken by machine.
      Phase B services, node R7.2 routes order intents rather than actioning them.</td></tr>
  <tr><td><b>David Delamer</b>, commercial director</td><td>Prospect list quality. Phase C data,
      node R3.5 sourced from COFAQ and the business registry.</td></tr>
</table>
<div class="seam"><div class="t">A vision level conflict that has to be settled in framing</div>
  P4 states representatives currently achieve two to five qualified visits a day. S3.6 sets the K2
  baseline at one to two and the target at four. P12 then promises that reaching four to five needs
  the full system. If the baseline is already two to five, the target is barely above it and the value
  case reads thin on its own slide. The measured baseline of the first fifteen pilot days settles it,
  and until then the proposal should carry one number rather than two.</div>
<div class="seam"><div class="t">A second one, smaller and easier</div>
  P4 and P6 give sixteen thousand references across fifty seven families; S2.1 gives approximately
  eighteen thousand across thirty. The proposal is the authority so the tree pins fifty seven and
  sixteen thousand in code, and the gate goes red if the specification figures drift back in. The
  specification should be corrected rather than left to disagree quietly.</div>
"""

PHASE_B = """
<h2><span class="ph">Phase B</span> Business Architecture</h2>
""" + io([
    ("Input", "P6 the four spaces, S3.4 the cadence model, S4.2 actors, P12 indicators."),
    ("Output", "Capabilities, the value stream, business rules, the measurement basket."),
    ("Node", "R1, R2, R3, R13, R14, R25 and the phase parents."),
]) + """
<h3>Business capabilities</h3>
<div class="grid3">
  <div class="box"><div class="t">Cadence management</div><p>Who is owed a visit and how badly.
  Class A eleven a year, B four, C two, with late accounts surfaced before accounts merely due.</p></div>
  <div class="box"><div class="t">Territory and route</div><p>Ordering the day to minimise travel and
  knowing what slack remains, so free capacity is visible rather than assumed.</p></div>
  <div class="box"><div class="t">Prospection</div><p>Converting that slack into qualified prospect
  visits from COFAQ and the business registry, deduplicated against the book.</p></div>
  <div class="box"><div class="t">Visit preparation</div><p>Challenges, three discovery questions,
  two upsell paths, one differentiation angle, delivered in under a minute.</p></div>
  <div class="box"><div class="t">Visit capture</div><p>Spoken debrief to a structured CRM note in the
  locked field order, with a recap email drafted for the representative to send.</p></div>
  <div class="box"><div class="t">Selling moment support</div><p>Promotions, family filtering and
  competitor equivalence at hand during the conversation.</p></div>
  <div class="box"><div class="t">Follow up and service</div><p>Order status, memo to customer service,
  tasks and appointments, all by voice and all behind an approval.</p></div>
  <div class="box"><div class="t">Assurance</div><p>Approval audit, encryption, environment
  separation, penetration test and the impact assessment with the DPO.</p></div>
  <div class="box"><div class="t">Measurement</div><p>The five indicator basket, baselined before the
  pilot and tracked weekly, with reporting refused where no baseline exists.</p></div>
</div>
<h3>The value stream, which is the representative's day</h3>
<p class="mono">boot &rarr; morning plan &rarr; pre visit brief &rarr; visit and debrief &rarr;
note and draft &rarr; follow up actions &rarr; write back &rarr; weekly measurement</p>
<p>That sequence is not a diagram drawn for this document. It is the execution order of the tree, so
each step names the requirement that carries it and the assertion that proves it works.</p>
<h3>Business rules that bind the architecture</h3>
<ul>
  <li><b>Four qualified contacts a day is the planning floor</b>, and prospects are injected only once
  the day's cadence duties are covered.</li>
  <li><b>Nothing leaves in the representative's name without a one tap approval.</b> This is a business
  rule before it is a control, and it is why the application requests no send permission at all.</li>
  <li><b>The system never commits</b> on price, stock, availability or delivery. Order intents route to
  customer service.</li>
  <li><b>Nothing is invented.</b> A product reference that cannot be resolved comes back empty rather
  than guessed, and the note says so.</li>
  <li><b>Outlook is the calendar of record.</b> The application never becomes a second place to look.</li>
</ul>
"""

PHASE_C = """
<h2><span class="ph">Phase C</span> Information Systems Architectures</h2>
""" + io([
    ("Input", "P8 the estate, S12.3 systems of record, S13.2 canonical objects, P9 data protection."),
    ("Output", "Data architecture, application architecture, the integration contract."),
    ("Node", "X2, X5, R4 family, R6, R13, R15, R17, R19, R24."),
]) + """
<h3>Data architecture: systems of record</h3>
<table>
  <tr><th style="width:32mm">System</th><th>Role</th><th style="width:34mm">Phase one posture</th></tr>
  <tr><td><b>SAP</b></td><td>Group ERP and the actual system of record. P8 scopes an interface for
      product master data and orders through API or structured extracts.</td><td>Read, scoped in
      framing. A real time interface is a priced option, P14.</td></tr>
  <tr><td><b>ProClient</b></td><td>Described in P8 as the CRM and order management module on SAP, and
      in S12.3 as the reseller portal plugged on SAP. It is the field reporting surface either
      way.</td><td>Read, then write back once the connector is accepted.</td></tr>
  <tr><td><b>Power BI</b></td><td>Management analytics extracts, P8 and P10.</td><td>Read only, and
      the gate refuses a write.</td></tr>
  <tr><td><b>SharePoint</b></td><td>Notes and documents, and the documented fallback that keeps the
      pilot date off the connector's critical path.</td><td>Read and write.</td></tr>
  <tr><td><b>Microsoft 365</b></td><td>Identity, calendar, tasks and mail drafts in the
      representative's own mailbox.</td><td>Delegated, personal scope only.</td></tr>
</table>
<div class="seam"><div class="t">One integration question worth asking at the IT meeting</div>
  P8 and S12.3 describe ProClient differently, as a CRM module and as a portal on SAP. It matters for
  exactly one requirement: order status with delivery state. Whether delivery state lives in ProClient
  or only in SAP decides whether that is one adapter or two, and it is cheap to ask now and expensive
  to discover in Sprint 1.</div>
<h3>Canonical objects</h3>
<p>Account, Prospect, Stop, DayPlan, VisitNote, Task, Equivalence, Promo, CatalogueRef, Brief,
ApprovalId and AuditRow. The visit note is the one with a hard contract: it is emitted in the locked
ProClient field order, closed by a relance carrying a channel and a delay, and <b>every populated
field carries provenance back to the adapter row it came from</b>. That single field is what turns
the grounding rule from a promise into a mechanical test.</p>
<h3>Data protection</h3>
<p>Professional entity data only in the prospection engine. Audio retained until transcription
completes and then deleted; transcripts and notes persist. Encryption in transit and at rest.
Separated test and production, with production data refused inside a test environment. The impact
assessment is run with the Beta DPO and node R24 refuses to process a purpose that is not in the
agreed register, which is the register itself acting as a control rather than a filing cabinet.</p>
<h3>Application architecture</h3>
<p class="mono">PWA (React, Vite) &rarr; BFF (Node, Fastify) &rarr; reasoning service (LangGraph)
&nbsp;&nbsp;&nbsp; BFF &rarr; n8n (execution, holds the sending credentials)</p>
<div class="grid2">
  <div class="box"><div class="t">The credential boundary, stated as an application rule</div>
    <p>The browser holds nothing. The reasoning service decides nothing that touches the outside world.
    The BFF holds one identity, its own registration, and cannot send. Only n8n acts outbound, and it
    refuses a payload with no approval identifier bound to the payload hash.</p></div>
  <div class="box"><div class="t">Why this survives contact with the IT director</div>
    <p>Because it is checkable. The layer rule is data in the module map, the gate refuses a module in
    the wrong layer, and the approval binding is asserted against a tampered payload rather than
    described in a policy document.</p></div>
</div>
"""

PHASE_D = """
<h2><span class="ph">Phase D</span> Technology Architecture</h2>
""" + io([
    ("Input", "P8 Azure and the Microsoft stack, P9 sovereignty and assurance, E3 the estate."),
    ("Output", "The platform, the sovereignty position, the swap points, the open decisions."),
    ("Node", "X1, R16, R17, R19, R20, R21, R23."),
]) + """
<h3>Platform</h3>
<table>
  <tr><th style="width:40mm">Concern</th><th>Decision</th></tr>
  <tr><td>Hosting</td><td>Azure France Central under the European Union data boundary. Beta already
      runs Azure and Entra, P8, so sovereignty is answered with the client's own infrastructure rather
      than ours, and the prototype hosting dependency disappears.</td></tr>
  <tr><td>Compute</td><td>Container Apps for the BFF, the reasoning service and a dedicated n8n host,
      which also retires the shared plan and the webhook token workaround.</td></tr>
  <tr><td>State</td><td>Database for PostgreSQL flexible server: graph checkpoints, the approval
      ledger, the audit trail.</td></tr>
  <tr><td>Secrets</td><td>Key Vault with managed identity. No secret in an image, an environment
      variable or the browser bundle.</td></tr>
  <tr><td>Identity</td><td>Entra ID single sign on with multi factor authentication, P9. Delegated
      Graph scopes only, and <b>Mail.Send is not requested</b>, which the gate asserts by refusing that
      scope at the token exchange.</td></tr>
  <tr><td>Geography</td><td>Self hosted OSRM for the travel duration matrix, so route data never
      leaves the boundary.</td></tr>
  <tr><td>Observability</td><td>Application Insights for latency instrumentation and the approval
      audit surface.</td></tr>
</table>
<div class="seam"><div class="t">Two technology decisions that are not ours alone to make</div>
  <b>Inference residency.</b> Two credible routes, Claude on Microsoft Foundry which keeps the estate
  inside Azure and bills through the Microsoft marketplace at standard rates, or the first party API
  with its region pinning parameter, which is not available on Foundry. Confirm the accepted region
  values and the regional availability in writing with the provider before any residency claim reaches
  the IT director. <b>Speech.</b> Transcription and synthesis must move to European hosted providers,
  which is both the open cost line and the open latency risk. Get the quote and the latency figure in
  the same conversation.</div>
<h3>Production swap points</h3>
<p>Every one is marked, which is what makes the handover mechanical: the recipient and notification
locks, the sending credential to Microsoft Graph, routing from the demonstration provider to the self
hosted engine, the voice stack to European providers, the n8n host, and the ProClient write back
replacing manual paste.</p>
"""

PHASE_E = """
<h2><span class="ph">Phase E</span> Opportunities and Solutions</h2>
""" + io([
    ("Input", "The gap between the working preversion, P5, and the target architecture."),
    ("Output", "Work packages, transition architectures, the build and run split."),
    ("Node", "The 49 parent nodes, grouped."),
]) + """
<h3>Transition architectures</h3>
<table>
  <tr><th style="width:26mm">Transition</th><th>What is true at the end of it</th>
      <th style="width:30mm">Gate to leave it</th></tr>
  <tr><td><b>T0 today</b></td><td>A working preversion in the field, running on files already
      provided. No production data access.</td><td>Framing signature</td></tr>
  <tr><td><b>T1 hardened, no access</b></td><td>Walking skeleton on Azure, voice loop hardened,
      planner and note contract complete on sample data, every adapter shipping a real wiring
      stub.</td><td>Security framework validated with group IT</td></tr>
  <tr><td><b>T2 read only pilot</b></td><td>Live client book and BI extracts read only, notes to
      SharePoint, Graph drafts and calendar live, baseline captured.</td><td>Connector accepted</td></tr>
  <tr><td><b>T3 write back</b></td><td>Notes land in ProClient with no retyping, behind the approval
      gate. The fallback stays available.</td><td>Ninety day evidence pack</td></tr>
  <tr><td><b>T4 industrialised</b></td><td>Swap points executed, options activated on decision, the
      reference packaged for the other subsidiaries.</td><td>Group decision</td></tr>
</table>
<h3>Work packages</h3>
<table>
  <tr><th style="width:44mm">Package</th><th>Nodes</th><th style="width:26mm">Dependency</th></tr>
  <tr><td>Identity and adapter foundation</td><td>X1, X5, X2, R16, R17, R19</td><td>None. Starts first.</td></tr>
  <tr><td>Planner: cadence, route, injection</td><td>R1, R2, R3</td><td>Adapters</td></tr>
  <tr><td>Voice loop and the note contract</td><td>R4 family, C7, R5</td><td>None. Runs in parallel.</td></tr>
  <tr><td>Catalogue and equivalence</td><td>R13</td><td>Catalogue adapter</td></tr>
  <tr><td>Pre visit brief</td><td>R14</td><td>Planner, book and sales extracts</td></tr>
  <tr><td>ProClient write back connector</td><td>R15</td><td><b>The decisive one</b></td></tr>
  <tr><td>Microsoft 365 integration</td><td>R5.1, R9, R10</td><td>Identity</td></tr>
  <tr><td>Security and compliance</td><td>R20, R21, R23, R24</td><td>Before production data</td></tr>
  <tr><td>Measurement</td><td>R25</td><td>Before pilot day one</td></tr>
  <tr><td>Reversibility and acceptance</td><td>R26, R28</td><td>Contractual, continuous</td></tr>
</table>
<div class="gate"><div class="t">The sequencing judgement worth stating out loud</div>
  P11 puts the write back connector first because it is the commercial critical path: it unlocks data
  access and it is what the sponsor bought. The adoption critical path is different, and it is the
  voice loop, because the sponsor's model is bottom up through two respected representatives and a
  truncated opening sentence in a demonstration costs more than a month of roadmap. <b>They are
  independent, so run them in parallel from day one</b> rather than choosing.</div>
"""

PHASE_F = """
<h2><span class="ph">Phase F</span> Migration Planning</h2>
""" + io([
    ("Input", "P11 the approach, P13 and P14 the investment, P16 the next steps."),
    ("Output", "The sequenced plan, the cost model, the fixed dates."),
    ("Node", "R28 acceptance, R25 baseline."),
]) + """
<table>
  <tr><th style="width:30mm">When</th><th>What</th></tr>
  <tr><td class="n">On agreement</td><td>NDA and proposal validation, Beta France.</td></tr>
  <tr><td class="n">27 or 28 August</td><td>Technical meeting with Beta group IT. Six items instructed
      jointly, from ProClient read modality to test accounts and an anonymised dataset. Token rotated
      and the security brief finalised before it.</td></tr>
  <tr><td class="n">At framing signature</td><td>Eight thousand euros, payable at signature and
      deducted from the Build package if the project is confirmed.</td></tr>
  <tr><td class="n">First week of September</td><td>Requirements interviews with Mathias and the pilot
      representatives. The signed one page definition of a qualified appointment belongs here.</td></tr>
  <tr><td class="n">End of framing</td><td>Sprint 1 launch on the ProClient connector, firm quote and
      full contract.</td></tr>
  <tr><td class="n">Days 1 to 15</td><td>Field preparation and <b>baseline capture</b>. Node R25.6
      refuses to report any indicator that has no baseline, so this window is not optional.</td></tr>
  <tr><td class="n">Days 16 to 60</td><td>Production use with two week iterations.</td></tr>
  <tr><td class="n">Days 61 to 90</td><td>Quantified results and the presentation to Gruppo Beta
      leadership.</td></tr>
</table>
<h3>The one cost line I can compute rather than quote</h3>
<p>P14 carries an inference line at an amount per representative per month. From the published per
million token rates and the volumes in the specification, at ten users:</p>
<table>
  <tr><th>Call</th><th class="r">Per call</th><th class="r">Per year</th><th>Volume basis</th></tr>
  <tr><td>Visit debrief</td><td class="r">0.043</td><td class="r">378</td><td>4 visits, 10 users, 220 days</td></tr>
  <tr><td>Day plan</td><td class="r">0.121</td><td class="r">266</td><td>1 per user per day</td></tr>
  <tr><td>Voice action</td><td class="r">0.014</td><td class="r">446</td><td>15 per user per day, assumption</td></tr>
  <tr><td><b>Total</b></td><td class="r"></td><td class="r"><b>1,090</b></td><td><b>About 9 dollars per
      representative per month</b></td></tr>
</table>
<p>Amounts are United States dollars; the proposal is in euros, so apply the rate of the day and say
which one. It stays under six thousand five hundred a year even at sixty representatives. The
conclusion matters more than the number: <b>token spend is not the run cost driver.</b> Hosting,
European speech and the maintenance commitment are, and those three need quotes rather than estimates.
The pre visit brief added by P7 raises the inference line, because it is a per visit generation that
did not exist in the earlier scope; size it once the brief prompt is written.</p>
"""

PHASE_G = """
<h2><span class="ph">Phase G</span> Implementation Governance</h2>
""" + io([
    ("Input", "The architecture contracts from the Preliminary phase and Phase D."),
    ("Output", "Compliance mechanism, acceptance criteria, the audit surface."),
    ("Node", "The whole tree. This is where it earns its place."),
]) + """
<h3>The compliance mechanism is a command</h3>
<p class="mono">npm run gate &nbsp;&nbsp; typecheck, then 124 nodes, 75 leaves, 129 assertions,
non zero exit on any failure</p>
<p>Architecture compliance is normally a review meeting that happens after the code is written. Here
it is a gate in the pipeline. A leaf with no assertion fails, so a requirement cannot enter the build
without someone stating how you would know it works. A parent rolls up the conjunction of its
children, so the root cannot report coherent unless every leaf did.</p>
<h3>What the gate actually refuses</h3>
<div class="grid2">
  <div class="box on"><div class="t">Architecture violations</div><p>A module in a layer that may not
  do that work. An outbound action from a layer that may never hold a credential. A parent that also
  names a function. An export no requirement claims.</p></div>
  <div class="box on"><div class="t">Behavioural violations</div><p>A draft reporting itself sent. A
  write to ProClient before the connector is accepted. A payload executing with no approval, or with an
  approval bound to different content. A note in the wrong field order. An invented product reference
  or guessed date. A price or delivery promise. An indicator reported with no baseline.</p></div>
</div>
<h3>Compliance review points</h3>
<ul>
  <li><b>Every commit.</b> The gate runs and fails closed.</li>
  <li><b>End of framing.</b> Architecture definition accepted, firm quote issued against it.</li>
  <li><b>Sprint 1 acceptance.</b> Connector against named criteria; node R28 refuses an acceptance
  recorded against no criteria, which is how a sign off stops being a formality.</li>
  <li><b>Before production data.</b> Penetration test passed, impact assessment recorded, encryption
  and environment separation asserted.</li>
  <li><b>Day ninety.</b> The indicator basket against its baseline, presented to group leadership.</li>
</ul>
<div class="seam"><div class="t">The dispensation register, which is the honest part</div>
  Eight nodes currently rest on a written derivation with no source key, and the gate reports them as
  warnings on every run rather than letting them pass silently. They are the travel duration matrix,
  the working day in minutes, plan generation and storage, the day render, the offline enqueue, the
  outbound memo path, the token exchange and the injectable baseline store. Each is load bearing and
  none is stated by the client. They are questions for framing, and they are visible every time the
  gate runs precisely so they cannot be forgotten.</div>
"""

PHASE_H = """
<h2><span class="ph">Phase H</span> Architecture Change Management</h2>
""" + io([
    ("Input", "P14 the group model and the options, P15 reversibility and ownership."),
    ("Output", "The change process, the rollout path, the classification rules."),
    ("Node", "The evidence hierarchy itself, which is what absorbs a change."),
]) + """
<h3>The change process, demonstrated once already</h3>
<p>This architecture has already survived its first change of authority, and the mechanism is worth
recording because it will happen again. The proposal arrived after the tree was complete against the
scope email. Rather than reconciling two documents, the proposal became evidence key <b>P</b> and was
placed above the email, and the tree absorbed it: the Catalogue space and the pre visit brief came
back, read only stopped being absolute, and the prospect universe stopped being a guess. Forty nodes
and forty assertions were added and the gate returned to green in one pass. <b>A new authoritative
document re keys the tree; it does not start a negotiation.</b></p>
<h3>Change classification</h3>
<table>
  <tr><th style="width:30mm">Class</th><th>Handling</th><th style="width:40mm">Example here</th></tr>
  <tr><td><b>Simplification</b></td><td>Absorb, note in the register.</td><td>Removing the unused
      outbound send workflow once the tree showed no requirement claimed it.</td></tr>
  <tr><td><b>Incremental</b></td><td>New nodes and gates, same architecture.</td><td>The proposal
      reinstating the Catalogue space and the pre visit brief.</td></tr>
  <tr><td><b>Re architecture</b></td><td>New ADM cycle.</td><td>A subsidiary that sells through
      independent agents rather than employed representatives.</td></tr>
</table>
<h3>Anticipated change drivers</h3>
<ul>
  <li><b>Group rollout</b>, P14. The Run stream is priced per subsidiary and the architecture is
  deliberately separable, so a subsidiary can take the management layer alone. That is what makes the
  France pilot a reference rather than a one off.</li>
  <li><b>Option activation</b>, P14. The voice receptionist after telecom provisioning and DPO
  validation, and the real time SAP interface. Both are held on branches with the boundary already
  drawn, so activation is a decision rather than a project.</li>
  <li><b>The manager cockpit.</b> Excluded from the base package, but its two field facing outputs,
  the brief and the equivalences, are already built, so the cockpit becomes an addition rather than a
  rebuild.</li>
  <li><b>Reversibility as a standing obligation</b>, P15. Beta owns its data at all times and every
  store exports in an open format. Node R26 asserts it, which means the exit path is tested rather
  than promised.</li>
</ul>
<div class="gate"><div class="t">The ownership split that makes all of this possible</div>
  P15 grants Beta a perpetual usage licence on full payment and retains reusable generic components
  as Bartholdi Labs property. That is exactly the separation the repository already enforces: the Beta
  specific layer, the delivered product, and the platform beneath it. Because the layers are physically
  separable in the code, the commercial position and the architecture agree, and neither has to bend
  for the other at contract time.</div>
"""

REQM = """
<h2><span class="ph">Central</span> Requirements Management</h2>
<p class="lead">In a textbook pass this is where a requirements repository is described. Here it is a
program you can run, and every phase above cites it.</p>
<div class="grid3">
  <div class="box on"><span class="tag">Structure</span><div class="t">124 nodes, four levels</div>
    <p>Root, phase, requirement, function. A node with sub functions is a parent; depth continues until
    a node names exactly one implementable function.</p></div>
  <div class="box on"><span class="tag">Traceability</span><div class="t">75 leaves, 74 exports</div>
    <p>Every leaf resolves through the registry to a callable function, and every export is claimed by
    at least one leaf. Coherence one hundred percent.</p></div>
  <div class="box on"><span class="tag">Verification</span><div class="t">129 assertions</div>
    <p>Each calls the function its node names and cites the clause it checks. One hundred percent
    passing, and a leaf with no assertion fails.</p></div>
</div>
<h3>Two relations, deliberately not the same relation</h3>
<p><b>Decomposition</b> builds the tree and answers what implements what. <b>Execution order</b> builds
the directed graph and answers what must work before what. The LangGraph uses both, so a parent runs
only once every child has reported and a dependency releases the children of whatever depends on it.
The traversal order is the representative's day, which is why Phase B could describe the value stream
by reading the graph rather than drawing one.</p>
<h3>The evidence hierarchy, enforced by the type system</h3>
<p><span class="mono">P &gt; E &gt; S &gt; T</span>. A requirement marked as stated must carry a source
key. A requirement marked as derived must carry a written derivation, and the union type makes a
requirement with neither impossible to construct. That is the mechanism which stopped this
architecture from quietly inventing scope, and it is the reason the dispensation register in Phase G
has exactly eight entries rather than an unknown number.</p>
"""

FOOT = """
<div class="foot">
  <b>Basis.</b> Authority is the client facing proposal PROP BETA 2026 001 of 5 August 2026, received
  by Taildrop at 17:27 the same day, cited as P by slide. Below it the scope email of Rafael Zamora
  Riesco of 5 August 2026 16:13 CEST, the complete project specification version 2.0 of 3 August 2026,
  and the call transcript of 5 August 2026. Node identifiers, counts and the coherence and assertion
  figures are taken from the run of <span class="mono">beta/requirements-graph</span> on 5 August 2026, which is reproducible
  with one command. The inference cost model uses published per million token rates and the volume
  assumptions stated at the point of use. No price, latency figure or residency claim is asserted where
  the basis is not shown, and the two numeric conflicts between the proposal and the specification are
  printed in Phase A rather than resolved silently.<br><br>
  <b>Classification.</b> Confidential, internal working document. Beta France engagement,
  Bartholdi Labs.
</div>
"""

DOC = (COVER + INTRO + WHEEL + PRELIM + PHASE_A + PHASE_B + PHASE_C + PHASE_D
       + PHASE_E + PHASE_F + PHASE_G + PHASE_H + REQM + FOOT)

HTML.write_text(
    '<!doctype html><html lang="en"><head><meta charset="utf-8">'
    "<title>Beta France field sales copilot, TOGAF ADM</title>"
    f"<style>{CSS}</style></head><body>{DOC}</body></html>",
    encoding="utf-8")

# --- copy rule check -------------------------------------------------------
text = re.sub(r"<svg.*?</svg>", " ", DOC, flags=re.S)
text = re.sub(r"<span class=\"mono\">.*?</span>", " ", text, flags=re.S)
text = re.sub(r"<p class=\"mono\">.*?</p>", " ", text, flags=re.S)
text = re.sub(r"<style.*?</style>", " ", text, flags=re.S)
text = htmllib.unescape(re.sub(r"<[^>]+>", " ", text))
bad = [(c, m.start()) for c in "-–—|" for m in re.finditer(re.escape(c), text)]
if bad:
    for c, i in bad:
        print(f"forbidden {c!r} near: ...{text[max(0, i - 80):i + 80].strip()}...")
    sys.exit("copy rule violated")

subprocess.run([
    "google-chrome", "--headless", "--disable-gpu", "--no-sandbox",
    "--no-pdf-header-footer", f"--print-to-pdf={PDF}", HTML.as_uri()],
    check=True, capture_output=True)
print(f"{PDF}  {PDF.stat().st_size / 1024:.0f} KB")
