#!/usr/bin/env python3
"""Render the bio to a single A4 PDF in Bartholdi's own visual system.

Brand tokens VERIFIED from source, not inherited:
  bartholdi-advisory.com/assets/index-4ZGRouVQ.css
    --font-sans : "Instrument Sans", system-ui, sans-serif
    --font-serif: "Instrument Serif", Georgia, serif
    #d4a843 gold, #1b2a4a navy, #243656 deep navy, #141f33 darkest,
    #f8f8fa off white, #e5e7eb hairline, #6b7280 grey
  their <head> loads only:
    Instrument Sans ital,wght@0,400;0,700;1,400   (NO 600 weight)
    Instrument Serif ital@0;1                     (no weight axis)
  so this document uses 400 and 700 only.

Layout follows their own deck page "One group, three activities, full
accountability": gold left bar on the headline, a navy full width band for
context, co equal cards with a gold eyebrow and a short gold rule, then one
full width card across the bottom, page number bottom right.

Idempotent: regenerating overwrites the same html and pdf.
Copy rule: no em dashes, no pipes, no hyphens in any visible text.
"""
from __future__ import annotations

import base64
import pathlib
import subprocess

HERE = pathlib.Path(__file__).parent
PORTRAIT = HERE / "portrait.jpeg"
HTML = HERE / "bio.html"
PDF = HERE / "Travis_Dayton_Bio_Bartholdi.pdf"
MD = HERE / "bio.md"

portrait_b64 = base64.b64encode(PORTRAIT.read_bytes()).decode()

# ---------------------------------------------------------------------------
# SINGLE SOURCE OF TRUTH for every word in both the PDF and bio.md.
# Edit copy here only. Never edit bio.md by hand, it is generated.
# ---------------------------------------------------------------------------
NAME = "Travis Dayton"
ROLE_LINE = "Data architect and AI engineer. Barcelona."
BAND_LABEL = "Grounded, agentic AI"
BAND_VALUE = "Made repeatable, and made safe."

ONE_LINE = (
    "Data architect and AI engineer based in Barcelona, with more than fifteen "
    "years governing data inside regulated industries, now building agentic AI "
    "that can clear an audit.")

SHORT = (
    "Travis Dayton is a data architect and AI engineer based in Barcelona. He "
    "has spent more than fifteen years governing data inside regulated "
    "industries: pharmaceuticals at Bayer under 21 CFR Part 11 and GxP, "
    "aerospace at Gulfstream under ITAR and DFARS, utilities under NERC and "
    "FERC, and clinical data under HIPAA, with GDPR across all of it. He now "
    "builds agentic AI for those same environments, systems that cite their "
    "sources, refuse rather than invent, and stop and ask a person when the "
    "ground is uncertain.")

LEAD = (
    "Travis Dayton is a data architect and AI engineer based in Barcelona. He "
    "has spent more than fifteen years building and governing data systems "
    "inside regulated industries, and now builds agentic AI that can be trusted "
    "inside those same environments.")

CAREER = (
    "His career has been shaped by sectors where a wrong answer carries "
    "consequence. At Bayer he established enterprise data governance across "
    "pharmaceutical research, regulatory affairs and commercial domains under "
    "21 CFR Part 11 and global GxP. At Gulfstream Aerospace he delivered under "
    "ITAR and DFARS, where the nationality and location of the person touching "
    "the data is itself a legal control, the same question any delivery "
    "consortium spanning several countries has to answer in writing. Before "
    "that he authored data "
    "governance policy at Portland General Electric under NERC and FERC, and at "
    "Andor Health built governed pipelines for a platform carrying clinical "
    "data under HIPAA. GDPR runs across all of it.")

# Prose equivalent of the three cards, for the plain text renderings only.
APPROACH = (
    "That background is why his AI work looks different. The systems he builds "
    "cite their sources, refuse rather than invent, and stop and ask a person "
    "when the ground is uncertain. He builds them as LangGraph applications, "
    "containerised and shipped through one deployment pipeline, and he runs "
    "production inference on owned hardware so client data does not have to "
    "leave the perimeter. Each engagement leaves a templated accelerator "
    "behind, so the next sprint starts from something that already runs "
    "rather than a blank repository. The result is AI that survives an "
    "auditor, which in "
    "defense, medtech, cybersecurity and the public sector is the difference "
    "between a demonstration and a deployment.")

# Structured truth for the credentials box. The four certifications are the
# exact four Travis cited to Bartholdi in the CTO proposal, not an arbitrary cut.
RECORD_GROUPS = [
    ("Certifications", [
        "TOGAF",
        "DAMA CDMP and DAMA Data Governance",
        "Microsoft Azure Data Engineer",
        "Carnegie Mellon software architecture",
    ]),
    ("Education", [
        "Master of Science, Information Technology",
        "Bachelor of Science, Data Analytics",
        "Western Governors University",
    ]),
    ("Delivered under", [
        "21 CFR Part 11 and GxP",
        "ITAR and DFARS",
        "HIPAA",
        "NERC and FERC",
        "GDPR",
    ]),
]

CLOSER = ("He works with Bartholdi on grounded, agentic AI: making it "
          "repeatable, and making it safe.")

# Cut along Bartholdi's own mission triad, "sovereign technologies, innovation
# ecosystems, and scalable ventures", and to cash BOTH halves of the band line
# "Made repeatable, and made safe."
CARDS = [
    ("Sovereign", "Inside the perimeter",
     "Enterprise data governance, lineage and access built to survive an audit, "
     "with production inference on owned hardware so client data never leaves "
     "the perimeter."),
    ("Controllable", "Systems that refuse",
     "Agents that cite their sources, stop and ask a person when the ground is "
     "uncertain, and fail closed by construction rather than by prompt."),
    ("Repeatable", "Built to be built again",
     "Each engagement leaves a templated LangGraph accelerator behind, so the "
     "next sprint starts from something that already runs rather than a blank "
     "repository."),
]

record_html = "\n".join(
    "      <div>\n        <p class=\"sub\">" + label + "</p>\n        <ul>"
    + "".join(f"<li>{it}</li>" for it in items) + "</ul>\n      </div>"
    for label, items in RECORD_GROUPS)

cards_html = "\n".join(f"""    <div class="card">
      <p class="eyebrow">{eyebrow}</p>
      <p class="ctitle">{title}</p>
      <p class="cbody">{body}</p>
      <div class="crule"></div>
    </div>""" for eyebrow, title, body in CARDS)

HTML.write_text(f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<title>Travis Dayton: Bio</title></head><body>
<style>
:root{{
  --navy:#1b2a4a; --navy2:#243656; --dark:#141f33; --gold:#d4a843;
  --paper:#fff; --off:#f8f8fa; --grey:#6b7280; --hair:#e5e7eb;
  --serif:"Instrument Serif",Georgia,serif;
  --sans:"Instrument Sans",system-ui,sans-serif;
}}
*{{box-sizing:border-box}}
html,body{{margin:0}}
body{{background:#e9ebef;font-family:var(--sans);font-weight:400;color:var(--navy2);
  -webkit-print-color-adjust:exact;print-color-adjust:exact}}
@page{{size:A4;margin:0}}

.sheet{{width:210mm;height:297mm;margin:22px auto;background:var(--paper);
  position:relative;overflow:hidden;padding:23mm 18mm 16mm;
  box-shadow:0 1px 2px rgba(27,42,74,.06),0 20px 55px rgba(27,42,74,.15)}}

/* print overrides last, or the .sheet margin above wins on source order */
@media print{{
  html,body{{background:#fff;height:297mm;overflow:hidden}}
  .sheet{{margin:0;box-shadow:none;page-break-after:avoid;break-after:avoid}}
}}

/* ---------- headline: gold left bar, their deck signature ---------- */
.head{{display:flex;justify-content:space-between;align-items:flex-start;
  gap:14mm;margin:0 0 11mm}}
.headline{{border-left:3px solid var(--gold);padding-left:14px}}
.headline h1{{font-family:var(--serif);font-weight:400;font-size:54px;
  line-height:1.02;letter-spacing:-.01em;color:var(--navy);margin:0}}
.headline .role{{font-size:13.2px;line-height:1.5;color:var(--grey);
  margin:8px 0 0;max-width:56ch}}
.portrait{{width:41mm;height:41mm;border-radius:50%;object-fit:cover;
  flex:0 0 auto;box-shadow:0 0 0 1px rgba(212,168,67,.55),0 0 0 7px var(--off)}}

/* ---------- navy context band ---------- */
.band{{background:var(--navy);color:#fff;padding:15px 20px;margin:0 0 10mm;
  display:flex;align-items:baseline;gap:14px}}
.band .l{{font-size:12.2px;font-weight:700;letter-spacing:.26em;
  text-transform:uppercase;color:#fff;margin:0;white-space:nowrap}}
.band .sep{{color:var(--gold);font-size:12px}}
.band .v{{font-size:12.8px;font-weight:400;color:#ffffffcc;margin:0}}

/* ---------- prose ---------- */
.prose{{margin:0 0 10mm}}
.prose p{{margin:0 0 11px;font-size:13.2px;line-height:1.72;color:var(--navy2)}}
.prose p.lead{{font-size:15.2px;line-height:1.62;color:var(--navy)}}

/* ---------- co equal cards ---------- */
.cards{{display:grid;grid-template-columns:1fr 1fr 1fr;gap:6mm;margin:0 0 6mm}}
.card{{background:var(--off);border:1px solid var(--hair);padding:19px 18px 17px;
  display:flex;flex-direction:column}}
.eyebrow{{font-size:9px;font-weight:700;letter-spacing:.2em;
  text-transform:uppercase;color:var(--gold);margin:0 0 9px}}
.ctitle{{font-size:16.6px;font-weight:400;color:var(--navy);margin:0 0 8px;
  line-height:1.2}}
.cbody{{font-size:10.9px;line-height:1.6;color:var(--navy2);margin:0 0 16px}}
.crule{{width:30px;height:2px;background:var(--gold);margin-top:auto}}

/* ---------- full width card, mirrors their Bartholdi Tech row ---------- */
.wide{{background:var(--off);border:1px solid var(--hair);padding:19px 18px 17px}}
.wide .rgrid{{display:grid;grid-template-columns:1fr 1fr 1fr;gap:6mm;
  margin:0 0 14px}}
.wide .sub{{font-size:8.6px;font-weight:700;letter-spacing:.15em;
  text-transform:uppercase;color:var(--navy);margin:0 0 8px}}
.wide ul{{list-style:none;margin:0;padding:0}}
.wide li{{font-size:10.4px;line-height:1.45;color:var(--navy2);margin:0 0 5px;
  padding-left:13px;position:relative}}
.wide li::before{{content:"";position:absolute;left:0;top:.5em;
  width:4px;height:4px;background:var(--gold)}}
.wide .crule{{width:30px;height:2px;background:var(--gold)}}

/* ---------- footer ---------- */
.foot{{position:absolute;left:18mm;right:18mm;bottom:9mm;
  display:flex;justify-content:space-between;align-items:baseline;
  font-size:8.4px;letter-spacing:.13em;text-transform:uppercase;color:var(--grey)}}
.foot b{{color:var(--navy);font-weight:700}}
.pageno{{position:absolute;right:18mm;bottom:9mm;font-size:8.4px;color:var(--grey)}}
</style>

<div class="sheet">

  <div class="head">
    <div class="headline">
      <h1>{NAME}</h1>
      <p class="role">{ROLE_LINE}</p>
    </div>
    <img class="portrait" alt="Travis Dayton"
         src="data:image/jpeg;base64,{portrait_b64}">
  </div>

  <div class="band">
    <p class="l">{BAND_LABEL}</p>
    <span class="sep">&middot;</span>
    <p class="v">{BAND_VALUE}</p>
  </div>

  <div class="prose">
    <p class="lead">{LEAD}</p>
    <p>{CAREER}</p>
  </div>

  <div class="cards">
{cards_html}
  </div>

  <div class="wide">
    <p class="eyebrow">Credentials and regulatory record</p>
    <div class="rgrid">\n{record_html}\n    </div>
    <div class="crule"></div>
  </div>

  <div class="foot">
    <span><b>Travis Dayton</b></span>
    <span>travis.dayton@realtimedata.ai &nbsp;&middot;&nbsp;
      linkedin.com/in/travisdayton</span>
  </div>
</div>
</body></html>
""", encoding="utf-8")

subprocess.run([
    "/usr/bin/google-chrome", "--headless", "--disable-gpu", "--no-sandbox",
    "--no-pdf-header-footer", f"--print-to-pdf={PDF}", f"file://{HTML}",
], check=True, capture_output=True, timeout=180)

print(f"wrote {HTML}")
print(f"wrote {PDF} ({PDF.stat().st_size} bytes)")

# --------------------------------------------------------------------------
# bio.md, generated from the SAME constants so the two can never drift.
# --------------------------------------------------------------------------
record_md = "\n\n".join(
    f"**{label}**\n\n" + "\n".join(f"{chr(183)} {it}" for it in items)
    for label, items in RECORD_GROUPS)

cards_md = "\n".join(
    f"{chr(183)} **{e}: {t}.** {b}" for e, t, b in CARDS)

MD.write_text(f"""# Bio for Yves

GENERATED FILE. Do not edit by hand, edit the constants in build_bio_pdf.py
and re run it. Designed PDF: Travis_Dayton_Bio_Bartholdi.pdf

No em dashes, no pipes, no hyphens anywhere in the copy below.

## One line

{ONE_LINE}

## Short, about 90 words, for a slide or a team page

{SHORT}

## Full, about 300 words

{LEAD}

{CAREER}

{APPROACH}

{CLOSER}

## The three capability cards, as used in the designed PDF

{cards_md}

## Credentials and regulatory record

{record_md}

## Facts block, for whoever formats it

Name: Travis Edward Dayton
Based: Barcelona, Spain
Email: travis.dayton@realtimedata.ai
WhatsApp: +34 695 651 093
LinkedIn: linkedin.com/in/travisdayton

Certifications: TOGAF. DAMA CDMP and DAMA Data Governance. Microsoft Azure Data Engineer, DP 203. Oracle Certified DBA 12c and SQL Developer. Carnegie Mellon software architecture. SAFe Agile. PMI CAPM.

Education: Master of Science, Information Technology, Western Governors University. Bachelor of Science, Data Analytics, Western Governors University.

Regulatory regimes delivered under: 21 CFR Part 11 and GxP. ITAR and DFARS. HIPAA. NERC and FERC. GDPR.

Selected organisations: Bayer, Gulfstream Aerospace, Portland General Electric, Andor Health.

Portrait: the circular one from the CTO proposal cover, extracted to portrait.jpeg.

## Covering note to Yves

Yves,

Bio attached. The PDF is a single page built in the Bartholdi system so it sits with the rest of your material. There is also a one line and a short version in the notes if you need them for a slide, and a facts block for whoever formats it.

Tell me if you want it angled differently for a specific audience and I will rework it.

Travis
""", encoding="utf-8")

print(f"wrote {MD}")
