#!/usr/bin/env python3
"""One page delivery plan for Planet Fitness, four pillars with the task list
under each. Supersedes build_pfg_call_onepager.py, which read as a call summary.

Positions and tasks come from the primary transcript, not from any earlier
deliverable:

    ~/live-transcribe/sessions/20260803-140034/transcript.txt
    572 lines, 14:00:34 to 15:06:03 CEST on Monday 3 August 2026

Names the transcriber mangled are resolved against the programme deck
~/pfg-documents/04-decks/Bartholdi_PFG_Programme_90jv6.pptx: Horus, Aureus and
OAS are all Oreus, Vaidia is Dev-ID, and the deck carries the 2 500 club figure.
Owners are only named where the transcript names them; the senior voice on the
call is not identified, so its actions sit under Bartholdi.

Copy rule: no em dashes, no en dashes, no pipes and no hyphens in my own prose.
Company names keep their real form.
"""
from __future__ import annotations

import pathlib
import subprocess

HERE = pathlib.Path(__file__).parent
HTML = HERE / "pfg_delivery_plan.html"
PDF = HERE / "PFG_Delivery_Plan_03Aug2026.pdf"

CSS = """
:root{--navy:#1b2a4a;--ink:#2b3550;--grey:#6b7280;--hair:#e3e5ea;
  --paper:#fff;--off:#f7f7fa;--pf:#582C83;--green:#2f6b4f;--amber:#8a6a2f;
  --serif:"Instrument Serif",Georgia,serif;
  --sans:"Instrument Sans","Helvetica Neue",Arial,sans-serif;}
*{box-sizing:border-box}html,body{margin:0}
body{background:#e9ebef;font-family:var(--sans);color:var(--ink);
  -webkit-font-smoothing:antialiased}
@page{size:A4;margin:0}
.sheet{width:210mm;height:297mm;margin:20px auto;background:var(--paper);position:relative;
  overflow:hidden;padding:12mm 14mm 10mm 14mm;box-shadow:0 20px 55px rgba(27,42,74,.15)}
@media print{.sheet{margin:0;box-shadow:none}}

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

h2{font-size:8.9px;letter-spacing:.2em;text-transform:uppercase;color:var(--pf);
  font-weight:700;margin:13px 0 7px;display:flex;align-items:center;gap:8px}
h2:after{content:"";flex:1;height:1px;background:var(--hair)}

.obj{font-size:10.2px;line-height:1.5;margin:0 0 8px}
.obj b{color:var(--navy)}
.grid4{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}
.ob{background:var(--off);border-top:2px solid var(--pf);padding:7px 8px 8px}
.ob .t{font-size:9px;font-weight:700;color:var(--navy);margin-bottom:2px}
.ob p{margin:0;font-size:8.5px;line-height:1.42;color:var(--ink)}

.grid2{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.pil{border:1px solid var(--hair);border-left:3px solid var(--pf);padding:8px 9px 6px}
.pil .hd{display:flex;align-items:baseline;gap:6px;margin-bottom:2px}
.pil .n{font-family:var(--serif);font-size:16.5px;color:var(--pf);line-height:1}
.pil .t{font-size:10.1px;font-weight:700;color:var(--navy);flex:1}
.tag{font-size:6.9px;letter-spacing:.1em;text-transform:uppercase;font-weight:700;
  padding:2px 5px;border-radius:2px;white-space:nowrap}
.go{background:#e6f0ea;color:var(--green)}
.wait{background:#f6efdd;color:var(--amber)}
.lead{margin:0 0 5px;font-size:8.4px;line-height:1.4;color:var(--grey)}

.task{display:grid;grid-template-columns:20px 1fr;gap:0 6px;
  padding:4.5px 0;border-top:1px solid var(--hair)}
.task .id{font-size:7.6px;font-weight:700;color:var(--pf);padding-top:1px;
  font-variant-numeric:tabular-nums}
.task .bd{font-size:8.5px;line-height:1.4}
.task .ow{font-size:7.2px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;
  color:var(--navy)}
.task .wn{font-size:7.2px;color:var(--grey);float:right;padding-left:8px;
  letter-spacing:.03em;text-transform:uppercase}

.gate{display:grid;grid-template-columns:1fr 1fr;gap:0 12px}
.g{display:flex;gap:8px;padding:5px 0;border-top:1px solid var(--hair)}
.g .ow{flex:0 0 74px;font-size:7.5px;font-weight:700;color:var(--pf);
  letter-spacing:.05em;text-transform:uppercase;padding-top:1px;line-height:1.3}
.g .bd{flex:1;font-size:8.5px;line-height:1.4}
.g .bd b{color:var(--navy)}
.g .wn{display:block;font-size:7.2px;color:var(--grey);margin-top:1px;
  letter-spacing:.03em;text-transform:uppercase}

.foot{position:absolute;left:14mm;right:14mm;bottom:6mm;border-top:1px solid var(--hair);
  padding-top:6px;display:flex;justify-content:space-between;gap:12px;
  font-size:7.2px;color:var(--grey);line-height:1.4}
.foot b{color:var(--navy);font-weight:600}
"""


def ob(t, p):
    return f'<div class="ob"><div class="t">{t}</div><p>{p}</p></div>'


def task(i, who, what, when):
    return (f'<div class="task"><div class="id">{i}</div><div class="bd">'
            f'<span class="wn">{when}</span><span class="ow">{who}</span> {what}</div></div>')


def pil(n, t, tag, cls, lead, tasks):
    return (f'<div class="pil"><div class="hd"><span class="n">{n}</span>'
            f'<span class="t">{t}</span><span class="tag {cls}">{tag}</span></div>'
            f'<p class="lead">{lead}</p>{"".join(tasks)}</div>')


def gate(who, what, when):
    return (f'<div class="g"><div class="ow">{who}</div><div class="bd">{what}'
            f'<span class="wn">{when}</span></div></div>')


HEAD = """
<div class="top">
  <div>
    <p class="kick">Planet Fitness Group &middot; Bartholdi Labs</p>
    <h1>Delivery plan, by pillar</h1>
    <p class="sub">Four pillars, the objective they serve, and the work under each one.
    Positions as agreed on 3 August 2026. Three automations are committed under the contract
    and a fourth sits on top of them.</p>
  </div>
  <div class="stamp"><div class="d">03.08</div><div class="l">2026</div></div>
</div>
"""

OBJECTIVE = """
<h2>Business objective and strategy</h2>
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

PILLARS = '<h2>The four pillars and the work under each</h2><div class="grid2">' + "".join([
    pil("01", "Logistics cost estimation", "Approved", "go",
        "Price a shipment before the budget goes out. Ten electric bikes from Poland to a gym in "
        "Paris, by route, equipment type and weight, as a bracket rather than an average.", [
            task("1.1", "Thomas", "Collect the historical transport cost data from Vincent, the "
                 "supply chain director, who is not taking holiday.", "August"),
            task("1.2", "Thomas, Rafael", "Document and categorise the transport cases and their "
                 "specificities. They were never formalised, and each case quotes differently.",
                 "August"),
            task("1.3", "Travis", "Load that history into the platform and return baseline "
                 "averages. Their own data explained back to them is the first win.",
                 "As data lands"),
            task("1.4", "Travis", "Design the quote request workflow to a short approved supplier "
                 "list, including the providers who publish estimates on their own sites, with "
                 "answers captured back into the data.", "After 1.2"),
            task("1.5", "Rafael", "Keep Vincent close, so his feedback reaches Vanessa ahead of "
                 "the committee.", "August"),
        ]),
    pil("02", "The data platform underneath", "In build", "go",
        "The ingestion and governance tool shown on the call. It centralises data that today sits "
        "in a drive of PDF budgets, spreadsheets and a partial database, and it is what the other "
        "three pillars stand on.", [
            task("2.1", "Travis", "Ask whether they can run a Docker container and who their cloud "
                 "provider is. The architecture shows Salesforce and Sage in house, and no "
                 "infrastructure cloud at all.", "Open"),
            task("2.2", "All three", "Agree the question list first: open to an external solution "
                 "or not, able to host on their own infrastructure, open to a subscription.",
                 "Tue 4 Aug"),
            task("2.3", "Rafael", "Book the IT meeting and record it. Hold it in French for "
                 "granularity; Travis transcribes it afterwards.", "This week"),
            task("2.4", "Travis", "Add the analytics tab, so the tool stops collecting and starts "
                 "answering. That is what turns it from a collector into a licence.",
                 "Next increment"),
            task("2.5", "Bartholdi", "Cost hosting it ourselves against a client hosted build, and "
                 "set the boundary on hosting and token exposure before any fixed fee is quoted.",
                 "For the committee"),
        ]),
    pil("03", "Project management for complex projects", "Build or buy", "wait",
        "A new space from empty shell to opening. Layout, several suppliers pulled together, "
        "machine delivery, installation, tracked across entities and users.", [
            task("3.1", "Rafael, Thomas", "Interview Vincent and the other likely users and find "
                 "any existing bias. A strong preference is leverage, not an argument to win.",
                 "August"),
            task("3.2", "Rafael", "Establish whether Notion is used across the organisation or "
                 "only personally by one exec. It is not in their architecture.", "August"),
            task("3.3", "Travis", "Test the reseller route with the vendor: white label terms, "
                 "support model, whether we host and take the revenue.", "Before September"),
            task("3.4", "Bartholdi", "Prepare the hybrid proposal, white label or a bespoke "
                 "implementation run by Bartholdi Labs, with setup, data, security and adoption "
                 "as the value.", "For the committee"),
            task("3.5", "Decision", "Build or buy verdict, then into the steering committee.",
                 "Early September"),
        ]),
    pil("04", "Supplier conditions and catalogues", "To scope", "wait",
        "Sales signs an MOU at a show and sells the equipment. Supply chain then has to discover "
        "what was actually agreed, usually out of a PDF.", [
            task("4.1", "Rafael", "Book 45 to 60 minutes with Travis. This was not covered deep "
                 "enough to commit to anything.", "Nearest slot"),
            task("4.2", "Thomas", "Write up the three cases and confirm which one Vanessa asked "
                 "for: repair terms unknown, supplier terms against the SLA sold to the client, "
                 "catalogue updates and technical sheets.", "Before 4.1"),
            task("4.3", "Travis", "Technical design for the conditions store that supply chain "
                 "queries per piece of equipment.", "After scoping"),
            task("4.4", "Pascal", "Continue repairing the process itself, so supply chain "
                 "evaluates conditions before sales commits.", "In parallel"),
        ]),
]) + "</div>"

GATES = '<h2>Gates that apply to all four</h2><div class="gate">' + "".join([
    gate("Bartholdi", "<b>A technical design and a written definition of done per use case</b>, "
         "with payment milestones attached. Neither exists today, and no one gets onboarded to an "
         "undefined scope.", "Before any resourcing"),
    gate("Resourcing", "<b>One gap, a front end developer.</b> Data and infrastructure hold for "
         "two to three weeks, and that is the real deadline. Internal hire against freelance is "
         "decided once the design exists.", "Two to three weeks"),
    gate("Rafael", "<b>Notion access for Travis</b>, and an introduction to Oreus and their "
         "platform before that question is closed for good. No need identified so far.",
         "This week"),
    gate("Commercial", "<b>First phase invoice confirmed</b>, internal prep at 13:00 Tuesday, "
         "client proposal Friday 7 August.", "Committee, first half of September"),
]) + "</div>"

FOOT = """
<div class="foot">
  <div><b>Basis.</b> Positions taken from the call of Monday 3 August 2026, 14:00 to 15:06 CEST,
  Travis Dayton with Thomas and Rafael Zamora Riesco. Nothing here is inferred from an earlier
  deliverable. Thomas presents his own proposal on Thursday 6 August, with Nicolas asked for a
  view on the architecture.</div>
  <div style="text-align:right;flex:0 0 44mm"><b>Names.</b> The transcriber heard Oreus as Horus
  and Aureus; spellings follow the programme deck.</div>
</div>
"""

HTML.write_text(
    '<!doctype html><html lang="en"><head><meta charset="utf-8">'
    "<title>Planet Fitness, delivery plan by pillar</title>"
    f"<style>{CSS}</style></head><body><div class=\"sheet\">"
    f"{HEAD}{OBJECTIVE}{PILLARS}{GATES}{FOOT}</div></body></html>",
    encoding="utf-8")

subprocess.run([
    "google-chrome", "--headless", "--disable-gpu", "--no-sandbox",
    "--no-pdf-header-footer", f"--print-to-pdf={PDF}", HTML.as_uri()],
    check=True, capture_output=True)
print(f"{PDF}  {PDF.stat().st_size/1024:.0f} KB")
