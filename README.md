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
