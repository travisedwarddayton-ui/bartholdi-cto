#!/usr/bin/env python3
"""One page brief from the Planet Fitness call of Monday 3 August 2026.

Primary source is the session transcript, not any earlier deliverable:

    ~/live-transcribe/sessions/20260803-140034/transcript.txt
    572 lines, 14:00:34 to 15:06:03 CEST, Travis with Thomas and Rafael

Names that the transcriber mangled are resolved against the programme deck
~/pfg-documents/04-decks/Bartholdi_PFG_Programme_90jv6.pptx, which names Julien
Descoulie as CEO of Dev-ID and co founder of Oreus, and Vanessa as Directrice
Generale Operationnelle of Planet Fitness Group. The audit synthesis deck
supplies the catalogue of use cases and the 2 500 club figure.

Copy rule: no em dashes, no en dashes, no pipes and no hyphens in my own prose.
Company names keep their real form.
"""
from __future__ import annotations

import pathlib
import subprocess

HERE = pathlib.Path(__file__).parent
HTML = HERE / "pfg_call_onepager.html"
PDF = HERE / "PFG_Call_Brief_03Aug2026.pdf"

CSS = """
:root{--navy:#1b2a4a;--navy2:#243656;--ink:#2b3550;--grey:#6b7280;--hair:#e3e5ea;
  --paper:#fff;--off:#f7f7fa;--pf:#582C83;--pfy:#FCE300;--green:#2f6b4f;--amber:#8a6a2f;
  --serif:"Instrument Serif",Georgia,serif;
  --sans:"Instrument Sans","Helvetica Neue",Arial,sans-serif;}
*{box-sizing:border-box}html,body{margin:0}
body{background:#e9ebef;font-family:var(--sans);color:var(--ink);
  -webkit-font-smoothing:antialiased}
@page{size:A4;margin:0}
.sheet{width:210mm;height:297mm;margin:20px auto;background:var(--paper);position:relative;
  overflow:hidden;padding:12mm 14mm 10mm 14mm;box-shadow:0 20px 55px rgba(27,42,74,.15)}
@media print{.sheet{margin:0;box-shadow:none}}

/* header */
.top{display:flex;justify-content:space-between;align-items:flex-start;
  border-bottom:2px solid var(--pf);padding-bottom:7px}
.kick{font-size:7.4px;letter-spacing:.22em;text-transform:uppercase;color:var(--pf);
  font-weight:700;margin:0}
h1{font-family:var(--serif);font-weight:400;font-size:30px;line-height:1.02;
  margin:5px 0 4px;color:var(--navy)}
.sub{font-size:8.9px;color:var(--grey);margin:0;line-height:1.45}
.stamp{text-align:right;flex:0 0 auto;padding-left:10mm}
.stamp .d{font-family:var(--serif);font-size:20px;color:var(--pf);line-height:1}
.stamp .l{font-size:7px;letter-spacing:.16em;text-transform:uppercase;color:var(--grey);
  margin-top:3px}

/* section rules */
h2{font-size:8.9px;letter-spacing:.2em;text-transform:uppercase;color:var(--pf);
  font-weight:700;margin:15px 0 8px;display:flex;align-items:center;gap:8px}
h2:after{content:"";flex:1;height:1px;background:var(--hair)}

/* objective */
.obj{font-size:10.4px;line-height:1.52;margin:0 0 9px}
.obj b{color:var(--navy)}
.grid4{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}
.ob{background:var(--off);border-top:2px solid var(--pf);padding:7px 8px 8px}
.ob .t{font-size:9.1px;font-weight:700;color:var(--navy);margin-bottom:2px}
.ob p{margin:0;font-size:8.8px;line-height:1.44;color:var(--ink)}

/* pillars */
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.pil{border:1px solid var(--hair);border-left:3px solid var(--pf);padding:8px 9px 9px;
  position:relative}
.pil .hd{display:flex;align-items:baseline;gap:6px;margin-bottom:3px}
.pil .n{font-family:var(--serif);font-size:16.5px;color:var(--pf);line-height:1}
.pil .t{font-size:10.1px;font-weight:700;color:var(--navy);flex:1}
.tag{font-size:7px;letter-spacing:.1em;text-transform:uppercase;font-weight:700;
  padding:2px 5px;border-radius:2px;white-space:nowrap}
.go{background:#e6f0ea;color:var(--green)}
.wait{background:#f6efdd;color:var(--amber)}
.pil p{margin:0 0 4px;font-size:8.8px;line-height:1.44}
.pil p:last-child{margin-bottom:0}
.pil .lab{font-size:7.3px;letter-spacing:.12em;text-transform:uppercase;color:var(--grey);
  font-weight:700}

/* actions */
.acts{display:grid;grid-template-columns:1fr 1fr;gap:0 12px}
.act{display:flex;gap:8px;padding:6px 0;border-bottom:1px solid var(--hair)}
.act .who{flex:0 0 70px;font-size:7.9px;font-weight:700;color:var(--pf);
  letter-spacing:.04em;text-transform:uppercase;padding-top:1px;line-height:1.3}
.act .wht{flex:1;font-size:8.8px;line-height:1.42}
.act .wht b{color:var(--navy)}
.when{display:block;font-size:7.6px;color:var(--grey);margin-top:1px}

.foot{position:absolute;left:14mm;right:14mm;bottom:6mm;border-top:1px solid var(--hair);
  padding-top:6px;display:flex;justify-content:space-between;gap:12px;
  font-size:7.2px;color:var(--grey);line-height:1.4}
.foot b{color:var(--navy);font-weight:600}
"""


def ob(t, p):
    return f'<div class="ob"><div class="t">{t}</div><p>{p}</p></div>'


def pil(n, t, tag, cls, body):
    return (f'<div class="pil"><div class="hd"><span class="n">{n}</span>'
            f'<span class="t">{t}</span><span class="tag {cls}">{tag}</span></div>{body}</div>')


def act(who, what, when):
    w = f'<span class="when">{when}</span>' if when else ""
    return f'<div class="act"><div class="who">{who}</div><div class="wht">{what}{w}</div></div>'


HEAD = """
<div class="top">
  <div>
    <p class="kick">Planet Fitness Group &middot; Bartholdi Labs</p>
    <h1>Pillars, objective and open actions</h1>
    <p class="sub">Working brief taken from the call of Monday 3 August 2026, 14:00 to 15:06 CEST.
    Travis Dayton with Thomas and Rafael Zamora Riesco. Three automations are committed under the
    contract and a fourth sits on top of them.</p>
  </div>
  <div class="stamp"><div class="d">03.08</div><div class="l">2026</div></div>
</div>
"""

OBJECTIVE = """
<h2>Business objective</h2>
<p class="obj"><b>Win the reference account, then sell the same thing again.</b> Planet Fitness is
strategic rather than ordinary work: it becomes the southern reference, it carries an upsell list
of around 30 use cases in the Notion board with four already shortlisted, and it opens a 2027
roadmap. Client success therefore ranks above architectural perfection, and delivery has to be
premium.</p>
""" + '<div class="grid4">' + "".join([
    ob("Outcome, not a POC",
       "A working solution that solves the problem, with ROI confirmed after implementation. "
       "Nothing that sleeps in a directory."),
    ob("Cost of ownership held",
       "Bartholdi owns the target AI architecture as a deliverable. The choice made now must not "
       "let cost run away later, on hosting or on tokens."),
    ob("Product, not advice",
       "Each automation ships as a hosted subscription with a fixed fee on the core, so the client "
       "carries no software cost surprises and we carry recurring revenue."),
    ob("Built to be resold",
       "The architecture has to serve today's scope and tomorrow's, when Planet Fitness resells "
       "services to its 2 500 partner clubs. Keep the build close: Oreus and Dev-ID stay out until "
       "a need is proven."),
]) + "</div>"

PILLARS = '<h2>Pillars of success, the use cases</h2><div class="grid2">' + "".join([
    pil("01", "Logistics cost estimation", "Approved", "go",
        "<p>Estimate the transport cost of a shipment before the budget goes out. Ten electric "
        "bikes from the supplier in Poland to a gym in Paris, priced by route, equipment type and "
        "weight, granular enough to quote a bracket rather than an average. Today it is manual, "
        "case by case, and it slows every client budget.</p>"
        "<p><span class=\"lab\">Next step</span> automated quote requests to a short list of "
        "logistics providers, with the answers flowing back into the data and improving the "
        "estimate over time.</p>"
        "<p><span class=\"lab\">Status</span> full buy in from Vanessa, the CEO and Pascal on "
        "Friday 31 July. Proceeding at 100 percent.</p>"),
    pil("02", "The data platform underneath", "In build", "go",
        "<p>The ingestion and governance tool demonstrated live on the call, running in a Docker "
        "container. Their cost data is scattered across a drive of past budgets in PDF, "
        "spreadsheets and a partial database, with no central store.</p>"
        "<p>Used inside the engagement it centralises that data, shows lineage and quality, "
        "compiles their written policies into rules, and measures who actually engages with it. "
        "An analytics tab turns it from a collector into an intelligence tool.</p>"
        "<p><span class=\"lab\">Why it matters</span> it gives them the benefit of a data "
        "warehouse without the price of one, it is the shared platform the other automations sit "
        "on, and it evolves into the delivered product rather than being thrown away.</p>"),
    pil("03", "Project management for complex projects", "Build or buy", "wait",
        "<p>A new fitness space taken from empty shell to opening: layout design, several "
        "suppliers pulled together, machine delivery, installation, all tracked across entities "
        "and users.</p>"
        "<p>The open question is whether an ad hoc tool for one client makes sense at all, or "
        "whether the market already answers it. Notion is the candidate named, and it is worth "
        "knowing whether the users already love it before we argue.</p>"
        "<p><span class=\"lab\">Hybrid on the table</span> white label the tool or run a bespoke "
        "implementation, with Bartholdi as reseller, host and integrator. The tool is rarely the "
        "problem; setup, data, security and adoption are. Verdict due early September.</p>"),
    pil("04", "Supplier conditions and catalogues", "To scope", "wait",
        "<p>Added by Vanessa on Friday and not yet examined in depth. A sales person signs an MOU "
        "at a trade show and sells the equipment; supply chain then has to find out what was "
        "actually agreed, often buried in a PDF.</p>"
        "<p><span class=\"lab\">Case A</span> equipment already broken and the repair terms are "
        "unknown. <span class=\"lab\">Case B</span> match supplier conditions, maintenance model "
        "and support route to the SLA sold to the client. <span class=\"lab\">Case C</span> keep "
        "catalogues current as suppliers revise them, and send product technical sheets to clients "
        "automatically.</p>"
        "<p><span class=\"lab\">Status</span> needs its own session before any commitment. Pascal "
        "is repairing the underlying process in parallel.</p>"),
]) + "</div>"

ACTIONS = '<h2>Outstanding, agreed on the call</h2><div class="acts">' + "".join([
    act("Travis", "<b>Ask whether they can run a Docker container</b> and who their cloud provider "
        "is. The Notion architecture shows Salesforce and Sage hosted in house, and no "
        "infrastructure cloud at all.", "Open"),
    act("Rafael", "<b>Book the IT meeting</b> with their IT team and record it. Hold it in French "
        "for granularity; Travis transcribes it afterwards.", "Before the data work starts"),
    act("All three", "<b>Agree the question list</b> for that meeting: open to an external "
        "solution or not, able to host on their own infrastructure, open to a subscription "
        "model.", "Tuesday 4 August"),
    act("Thomas", "<b>Collect the historical transport data</b> from Vincent, the supply chain "
        "director, who is not on holiday, and document the transport cases and their "
        "specificities. Nothing is formalised today.", "Through August"),
    act("Rafael, Thomas", "<b>Interview Vincent and the other likely users</b> to find any "
        "existing bias toward Notion or a similar tool. A strong preference can be leveraged "
        "rather than argued with.", "August, feeds the September decision"),
    act("Rafael", "<b>Book 45 to 60 minutes with Travis</b> on pillar 04, which was not covered "
        "deep enough to decide anything.", "Nearest slot"),
    act("Bartholdi", "<b>Write the technical design and a definition of done per use case</b>, "
        "with payment milestones attached. Neither exists today, and no one should be onboarded "
        "to execute an undefined scope.", "Before any resourcing"),
    act("Resourcing", "<b>One gap, a front end developer.</b> Data and infrastructure are covered "
        "for two to three weeks, which is the real deadline. Internal hire against freelance is "
        "decided once the design exists.", "Two to three weeks"),
    act("Rafael", "<b>Give Travis Notion access</b>, and introduce him to Oreus and their "
        "platform before that question is formally closed. No need has been identified so "
        "far.", "This week"),
    act("Commercial", "<b>Confirm the first phase invoice is issued</b>, prepare the client "
        "proposal for Friday 7 August off the internal prep at 13:00 Tuesday, and take the build "
        "or buy verdict to the steering committee.", "Committee, first half of September"),
]) + "</div>"

FOOT = """
<div class="foot">
  <div><b>Source.</b> Transcript of the 65 minute call, 572 lines, session 20260803-140034.
  Nothing here is inferred from an earlier deliverable. Thomas presents his own proposal on
  Thursday 6 August, with Nicolas asked for a view on the architecture.</div>
  <div style="text-align:right;flex:0 0 46mm"><b>Names.</b> The transcriber heard Oreus as Horus
  and Aureus; spellings follow the programme deck.</div>
</div>
"""

HTML.write_text(
    '<!doctype html><html lang="en"><head><meta charset="utf-8">'
    "<title>Planet Fitness, call brief 3 August 2026</title>"
    f"<style>{CSS}</style></head><body><div class=\"sheet\">"
    f"{HEAD}{OBJECTIVE}{PILLARS}{ACTIONS}{FOOT}</div></body></html>",
    encoding="utf-8")

subprocess.run([
    "google-chrome", "--headless", "--disable-gpu", "--no-sandbox",
    "--no-pdf-header-footer", f"--print-to-pdf={PDF}", HTML.as_uri()],
    check=True, capture_output=True)
print(f"{PDF}  {PDF.stat().st_size/1024:.0f} KB")
