# Bartholdi CTO engagement

Private. Client confidential material, compensation negotiation, and named candidate
assessments. Do not make this repository public.

Travis Dayton's CTO engagement with Bartholdi Advisory, and the Planet Fitness Group
(PFG) client work that runs underneath it.

## Deliverables

| PDF | Built by | What it is |
|---|---|---|
| `Travis_Dayton_CTO_Proposal_Bartholdi.pdf` | (hand authored) | Original CTO proposal |
| `Travis_Dayton_CTO_Scenarios_Bartholdi.pdf` | `build_scenarios_pdf.py` | Three compensation scenarios, terms note, payment panel |
| `Bartholdi_CTO_Debrief_30Jul2026.pdf` | `build_debrief_pdf.py` | Six page debrief drawn from the whole document corpus |
| `PFG_Current_State_Architecture.pdf` | `build_pfg_architecture.py` | PFG current state architecture, A4 landscape |
| `PFG_MCP_Governance_Business_Case.pdf` | `build_mcp_governance_pdf.py` | Ten page business case: hosted MCP servers as a governance service |
| `PFG_MCP_Governed_Server_Offer.pdf` | `build_mcp_offer_pdf.py` | Two page CTO decision note, internal: sell or not, and at what price |
| `PFG_MCP_Proposal.pdf` | `build_mcp_proposal_pdf.py` | Two page client facing proposal. Hosted vs self hosted, split on who owns the maintenance risk |
| `PFG_MCP_Devis.pdf` | `build_mcp_devis_pdf.py` | **Two page quotation.** Three options, licence bands by TB, terms, signature block. Re-derived from the database, not from any prior deliverable |
| `Travis-Dayton-Bio.pdf` | `build_bio_pdf.py` | Bio |

Each `build_*.py` writes an HTML intermediate then renders it with headless Chrome.
The intermediates are gitignored; run the script to regenerate.

```
python3 build_mcp_governance_pdf.py     # writes mcp_governance.html then the PDF
```

## Evidence base

Every claim about PFG traces to `Bartholdi.project_documents` in the Deathstar
lakehouse: **53 documents, roughly 1.46M characters**, extracted from two Notion
workspaces and their attachments. Twelve directorate audits, the Bartholdi Pareto
review of April 2026, the IT service synthesis, and the IT and Marketing meeting
record of 19 May 2026.

Meeting transcripts land in `Bartholdi.conversations`, channel `meeting`, written by
the `live-transcribe` app at `/mnt/projects/dev/live-transcribe`.

### `verify_claims.py`

A claim harness. Each factual assertion in the MCP governance business case is a
`(id, description, test)` triple that runs against the corpus and returns
SUPPORTED, PARTIAL, UNSUPPORTED or EXTERNAL. Run it before shipping any revision.

```
python3 verify_claims.py
```

Last run: **31 SUPPORTED, 4 PARTIAL, 1 EXTERNAL, 0 UNSUPPORTED.**

Two traps it exists to catch, both of which bit during drafting:

1. **The audits write target state in the present tense.** Present tense is not
   evidence of current state. Several passages describe systems as operating that
   the same document's diagnostic section says do not exist.
2. **Several source PDFs are set in three columns and the extractor interleaves
   them.** A sentence that reads coherently after de interleaving may never appear
   in the document. The harness normalises whitespace before matching, and any
   quote it cannot reproduce contiguously is downgraded to a cited finding.

### Qualification rule: no data warehouse, no self hosting

The governance layer reads a **warehouse**, never live production systems. DuckDB 1.5.4
attaches only to Postgres, MySQL, SQLite, ODBC and files; there is no connector for
Salesforce, SharePoint, Wrike, Digiforma, GA4 or Sage. Salesforce real time is impossible
regardless: *"limitations par requete API tres contraignantes, impossibilite de faire du
temps reel"* (Alexandre, 7 July 2026, validating Elric's export and job approach). Sage is
on premise against a stated cryptovirus risk, so nothing dials in.

**PFG has no warehouse.** Elric: *"Pas de vrai data warehouse : Power BI en substitut, a
structurer."* So Option B, self hosting, is closed to them today. The devis says so on its
face. See `feedback_ai_governance_requires_warehouse` in auto memory.

| Option | Warehouse | Governance layer | Year one | Qualifies today |
|---|---|---|---|---|
| A | ours | ours | 64 400 EUR HT | **Yes**, recommended |
| B | PFG's | PFG's | 63 000 plus a warehouse build | **No** |
| C | ours | PFG's | 79 800 EUR HT | Yes, dearest, no data residency |

### Live defects, 31 July 2026

**1. The MCP current state claim is FALSE and is live in two shipped PDFs.**
`build_mcp_governance_pdf.py` asserts *"PFG's teams already use it, on the client side"*
and *"Claude configured as an MCP client"*; `build_mcp_offer_pdf.py` escalates it to
*"already run Claude as an MCP client ... in production"*. Nothing in the corpus supports
either. All 17 MCP mentions are: a label on box 3 of a four box diagram under
*"Chantier #3 Le workflow standardise"*, inside *"les 4 chantiers en cours"*, whose own
caption reads *"Prompts pre-etablis + skills metier"*; an unresolved vendor question
(*"MCP Oreus a reconfirmer"*, *"Pas de connecteur MCP natif"*); or Dev-id's offered scope.
**Root cause:** a prior deliverable was used as a source. See
`feedback_never_source_from_prior_deliverable` in auto memory. `PFG_MCP_Devis.pdf` was
re-derived from the database and states the true current state explicitly. **The other two
PDFs still need fixing.**

**2. Correction to a note previously recorded here.** An earlier revision of this README
claimed *"premiers resultats concluants"* is not contiguous. That is wrong. It is not
contiguous in `IA_IT_Marketing_19052026.pdf` (two column slide) but **is** contiguous in
`IT_PFG_Synthese_2.pdf`, where it attaches to *"Generation de landings & emails depuis
Figma"*, the Claude generation item, and NOT to the MCP methodology item. `verify_claims.py`
scores it SUPPORTED. Run the harness before recording a defect.

### Commercial anchors in the corpus

Prices in any PFG proposal are built from documents in the estate, never from a rate card:

| Anchor | Value | Source |
|---|---|---|
| Signed forfait, twelve weeks | 60 000 EUR HT, paid 18 000 / 24 000 / 18 000 | `Contrat-Planet-Fitness-V3-Letztec-Bartholdi Labs.docx` |
| Day rates | 1 500 Director, 1 200 Mentor, expenses capped at 5 percent | same |
| Outsourced engineer day, pilotage at 15 percent | 600 EUR HT, half an engineer for three months is 20 700 | `Devis Letztec Plateau Agents IA.pdf` |
| Claude premium licence, escalated to the CEO for approval | roughly 90 EUR per month per licence | `IA_IT_Marketing_19052026.pdf` |
| DSI capacity ceiling | 261 tickets and 68,85 person days, March to June 2026 | `IT_PFG_Synthese_2.pdf` |
| Already promised in writing | sovereign European hosting **and source code remittance** | Audit Pareto deck, April 2026 |

**What the corpus does NOT contain.** Checked explicitly, twice:

- **No storage volume figure.** Not one GB or TB number anywhere in the 53 documents. The
  terabyte bands in `PFG_MCP_Proposal.pdf` are engineering estimates derived from the
  infrastructure map in `IT_PFG_Synthese_2.pdf` (70 PC + 24 Mac, Salesforce, Sage 100C,
  marketing NAS, Vimeo OTT, GA4 + BigQuery). Central case ~1.5 TB, band 0.5 to 3 TB, which
  puts PFG in the 1 to 5 TB tier. The proposal states this is an estimate and makes the band
  a variable reviewed annually rather than a fixed assumption.
- **No infrastructure run cost.** The only figure in reach is Travis's own ballpark in
  `email_yves_31jul2026.md` (20 USD per TB per month, near 1 200 a month compute), explicitly
  flagged as pending volumes.
- **Precedent is to pass infrastructure through, not bundle it.** Letztec excludes it:
  *"La prestation Dev-id n'inclut pas les coûts Oreus (abonnement plateforme, puissance de
  calcul, tokens), refacturés séparément."* The hosted option in the proposal bundles it and
  therefore carries that risk. Deliberate, and it is what the monthly fee is buying.

## Key findings

- **Marketing Cloud is not deployed.** Two documents call it *"projet en cours de
  déploiement"* and *"en cours d'évaluation"*. The module list is a scope, not an
  inventory.
- **No feedback loop exists anywhere in demand creation.** Ad performance does not
  reach the CRM, email engagement does not reach the send engine, and no conversions
  are pushed back to Meta or Google. PFG generates demand, measures the click, and
  stops.
- **Wrike is deployed and islanded.** *"il ne joue pas encore le rôle de système
  nerveux complet, car il n'est pas pleinement articulé au CRM et aux données de
  performance."* Wrike Work Intelligence is licensed and switched off.
- **AI is in production in seven departments, ungoverned.** *"Usage IA non gouverné.
  ChatGPT individuels, prompts non partagés, données potentiellement sensibles vers
  IA publiques. Risque RGPD."* PFG uses both ChatGPT and Claude, plus Claude Code,
  MCP, custom Claude Skills (`pfg.brainstorm`, `pfg.landing-page`) and n8n agents.
- **PFG already wrote the specification for the governance layer, twice**, in the DSI
  and RAF audits, and implemented it zero times.
- **The centralised platform was already rejected as too big.** *"le programme de
  déploiement initial était surdimensionné pour la DSI réelle."* Any proposal that
  asks the DSI to build a platform is dead on arrival.
- **No BI warehouse.** Their own IT lead: *"Pas de vrai data warehouse : Power BI en
  substitut."* Reports arrive J+10 to J+15.
- **No campaign production cycle time exists.** The audiovisual audit commits to a
  30 percent reduction in production time against no measured baseline. Wrike already
  holds the timestamps to compute it.

## Live work

- **Trello board:** Planet Fitness, https://trello.com/b/E5syMI6s
- **Workspace:** Bartholdi, https://trello.com/w/bartholdi30435
- Credentials in `~/.config/trello/credentials.env`, mode 600, never committed.
  Free workspace caps at 10 collaborators including guests and pending invites.

`email_yves_31jul2026.md` is the CTO reply to Yves Cabanac confirming the 31 July
calls, written to mirror his priorities back rather than assert a separate agenda.

## Copy rule

Outbound documents and email carry no em dashes, no en dashes, no pipes and no
hyphens in visible text. Verbatim French quotations keep their original orthography
so they remain citable. Audit before sending:

```
grep -nE '—|–|\||[a-zA-Z]-[a-zA-Z]' <file>
```
