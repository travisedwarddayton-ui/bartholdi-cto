#!/usr/bin/env python3
"""Groom the Planet Fitness Trello backlog from the corpus.

Every card is a deliverable. Every description is "As a X, I need Y, so that Z"
where X is a role named in the corpus, Y is the deliverable, and Z is tied to a
measure that the corpus actually states. Where no measure exists, the card says
so rather than inventing one.

Sources are cited per card so the grooming can be re-checked against
Bartholdi.project_documents without re-reading 53 documents.
"""
from __future__ import annotations

import os
import pathlib
import urllib.parse
import urllib.request

env = dict(l.split("=", 1) for l in
           (pathlib.Path.home() / ".config/trello/credentials.env").read_text().splitlines()
           if l.strip() and not l.startswith("#"))
KEY, TOKEN = env["TRELLO_KEY"], env["TRELLO_TOKEN"]
BOARD = env["TRELLO_BOARD_PFG"]

BACKLOG = "6a6c8d8607b6dc29c823dc1f"
AUG = "6a6c8d87b7724200467afe14"
PROG = "6a6c8d8707dade3a45f2a91b"
WAIT = "6a6c8d8980339f42ff3b4774"


def api(method: str, path: str, **params):
    params.update(key=KEY, token=TOKEN)
    url = f"https://api.trello.com/1{path}"
    data = urllib.parse.urlencode(params).encode()
    if method == "GET":
        req = urllib.request.Request(f"{url}?{data.decode()}")
    else:
        req = urllib.request.Request(url, data=data, method=method)
    with urllib.request.urlopen(req, timeout=30) as r:
        import json
        return json.loads(r.read() or "{}")


def story(x: str, y: str, z: str, deliverables: list[str], measures: list[str],
          source: str) -> str:
    d = "\n".join(f"- {i}" for i in deliverables)
    m = "\n".join(f"- {i}" for i in measures)
    return (f"**As a** {x}\n**I need** {y}\n**So that** {z}\n\n"
            f"**Deliverables**\n{d}\n\n**Measure**\n{m}\n\n**Source**\n{source}")


CARDS: list[tuple[str, str, str]] = []


def card(lst, name, desc):
    CARDS.append((lst, name, desc))


# ---------------------------------------------------------------- chantier 1
C1 = "C1 Coordination"
card(BACKLOG, f"[{C1}] Validate the UX before choosing the architecture", story(
    "responsable opérations in the Equipements pole",
    "the way the pole actually tracks a turnkey project observed and agreed before any tool is designed",
    "the build is not a chatbot nobody uses. Alexandre's explicit condition on this chantier",
    ["Observation sessions with the responsable opérations, the coordinatrice and the technicien déploiement",
     "Agreed screen flow, visual and calendar based rather than conversational",
     "Written UX decision record"],
    ["No measure stated in the corpus for UX validation. Gate is Alexandre's sign off, not a number."],
    "Synthèse — Architecture technique avec Alexandre (7 juil 2026): \"Pas un simple chatbot, quelque chose de "
    "plus visuel et calendarisé est plus adapté. Valider l'UX d'abord.\""))

card(BACKLOG, f"[{C1}] Turnkey project data model, multi supplier", story(
    "Directeur Équipement Pro (Clément Lucas)",
    "one data model covering conception, équipement and installation across several suppliers with different lead times",
    "a project has a single source of truth instead of being reassembled per report, which the DSI audit names as the cause of the group's missing single source of truth",
    ["Entity model for project, supplier, milestone, delivery, installation",
     "Mapping to what Elric already holds in Salesforce",
     "Access model by actor"],
    ["No target number stated. The corpus states the defect: \"l'absence d'une source unique de vérité pour "
     "les indicateurs clés\", and \"chaque département est contraint de réassembler et de nettoyer les données\"."],
    "Direction des Systèmes d'Information; Notes — Sync IT Elric Plumeau (23 juil 2026)"))

card(BACKLOG, f"[{C1}] Supplier portal with differentiated access", story(
    "sous traitant delivering to a PFG site",
    "a restricted way to upload my own delivery and installation information",
    "PFG stops chasing suppliers by email. The corpus records that today PFG runs these projects \"sans outil de suivi adapté\"",
    ["Per actor access rights",
     "Upload of delivery status, dates and proof",
     "No visibility across suppliers"],
    ["No target number stated in the corpus for supplier onboarding or upload rates."],
    "Synthèse — Architecture technique avec Travis Dayton (23 juil 2026): \"accès limité à donner aux "
    "sous-traitants pour qu'ils uploadent leurs infos de livraison\""))

card(BACKLOG, f"[{C1}] Milestone, delivery and installation tracking", story(
    "Directrice Générale (Vanessa)",
    "milestones, deliveries and installations visible in one place across every supplier on a project",
    "tactical decisions become possible inside the week. Today reports arrive at J+10 to J+15 and the Pareto review states \"aucune décision tactique pilotable en temps réel\"",
    ["Milestone and delivery timeline per project",
     "Slippage alerts",
     "Cross project portfolio view"],
    ["Baseline stated: reporting latency J+10 to J+15 (Audit Pareto, irritant 2).",
     "No target latency is stated in the corpus. Set it with Vanessa before build."],
    "Audit Pareto, irritant 2; Notes — Sync IT Elric Plumeau (23 juil 2026)"))

card(AUG, f"[{C1}] Obtain Elric's Salesforce scoping data", story(
    "project architect",
    "the project and supplier data Elric already holds in Salesforce",
    "scoping is grounded in their real records rather than assumptions, and August is used rather than lost",
    ["Extract or schema of the existing Salesforce objects",
     "Gap list against the data model"],
    ["No measure. This is an input, not an outcome."],
    "Notes — Sync IT Elric Plumeau (23 juil 2026): \"Elric dispose déjà de données dans Salesforce pour aider au cadrage\""))

# ---------------------------------------------------------------- chantier 2
C2 = "C2 Cost estimation"
card(BACKLOG, f"[{C2}] Centralise historical transport and installation cost data", story(
    "commercial building a devis",
    "historical port and installation costs in one governed place",
    "quote construction stops depending on individual expertise. The Equipements audit records \"une standardisation limitée des règles de coûts port/installation\" causing \"des inconsistances et des délais\"",
    ["Historical cost extract from Sage and Salesforce",
     "Normalised cost rules by parameter",
     "Coverage report on which project types have usable history"],
    ["Equipements KPI M6: at least 30 percent reduction in devis time via CPQ.",
     "Extraction note: this figure appears as \"330%\" in the source PDF, which is a damaged rendering of "
     "a target near 30 percent. Confirm with the original before quoting it to the client."],
    "Direction des Equipements, Fragilité 3 and KPIs M6"))

card(BACKLOG, f"[{C2}] Estimation engine V1, explicitly non contractual", story(
    "commercial building a devis",
    "a draft cost estimate produced automatically, labelled clearly as not contractual",
    "quote production accelerates without exposing PFG to a price it cannot honour. Elric validated exactly this framing after his own Salesforce attempt failed on special cases",
    ["Estimation model over the historical data",
     "Explicit non contractual notice on every output",
     "Confidence or coverage indicator per estimate"],
    ["Equipements KPI M12: devis to order cycle reduction, stated in the source as \"cycle devis commande 3 25%\", "
     "a damaged rendering of roughly 25 percent. Confirm before use.",
     "Travis effort estimate: 1.5 to 2 weeks of technical work."],
    "Synthèse — Sync IT Elric Plumeau (23 juil 2026): \"un outil d'estimation V1/draft avec mention explicite "
    "que le chiffre n'est pas contractuel\"; Architecture technique avec Travis Dayton (23 juil 2026)"))

card(BACKLOG, f"[{C2}] Special case parameter model", story(
    "Responsable IT (Elric Plumeau)",
    "building type, floor, basement and urban regulation handled as model parameters",
    "the estimator survives the cases that defeated the Salesforce attempt, which is the specific reason that attempt was abandoned",
    ["Parameter taxonomy from real past projects",
     "Rules or model per parameter",
     "Fallback behaviour when a case is out of scope"],
    ["No target number stated. The corpus states the failure mode: \"trop de cas particuliers (type de bâtiment, "
     "étage, sous-sol, réglementation urbaine)\"."],
    "Synthèse — Sync IT Elric Plumeau (23 juil 2026)"))

card(BACKLOG, f"[{C2}] Carrier identification and external market data", story(
    "Directeur Supply Chain (Vincent Allal)",
    "carriers identified automatically and live market rates pulled in alongside our own history",
    "margin is set against the market rather than against our own past. Travis framed this as the difference between historical pricing and a real time market view",
    ["Carrier identification agent",
     "External rate source and refresh cadence",
     "Margin comparison against historical baseline"],
    ["No target number stated for this specific capability.",
     "Adjacent Equipements KPI M12: MAPE below 15 percent on the supply forecasting model."],
    "Synthèse — Architecture technique avec Travis Dayton (23 juil 2026); Direction des Equipements KPIs M12"))

# ---------------------------------------------------------------- structural
S = "S Structural"
card(BACKLOG, f"[{S}] Scope the global middleware", story(
    "Responsable IT (Elric Plumeau)",
    "the middleware connecting the data sources scoped as a chantier in its own right",
    "the two POCs do not become two more islands. Elric asked explicitly that this message reach Vanessa",
    ["Source inventory and integration pattern",
     "Sequencing against the two POCs",
     "Effort and staffing estimate"],
    ["No measure stated. The corpus states the risk in Elric's own words."],
    "Synthèse — Sync IT Elric Plumeau (23 juil 2026): \"les deux POC sont une bonne première étape, mais le "
    "middleware global reste un chantier structurant incontournable à cadrer\""))

card(BACKLOG, f"[{S}] Governed AI access layer, semantic plus audit log", story(
    "Directrice Générale (Vanessa)",
    "our teams to keep using Claude and ChatGPT with a record of what data they touched",
    "the group closes the fifth transversal irritant, ungoverned AI use, which the Jobifit audit says would be a breach of both RGPD and Qualiopi, and Qualiopi is what gates public training funding",
    ["Approved function catalogue agreed with the Direction Juridique",
     "Semantic definitions for customer, video and engagement",
     "Immutable access log with retention"],
    ["Baseline: zero. No AI interaction logging is recorded as operating anywhere in the corpus.",
     "The DSI and RAF audits both specify this control as required. Neither records it as built."],
    "Audit Pareto irritant 5; Jobifit \"Le risque IA sauvage\"; Direction des Systèmes d'Information; RAF"))

# ---------------------------------------------------------------- open
card(WAIT, "[C3] Third chantier: Vanessa to choose", story(
    "project architect",
    "Vanessa's choice of the third chantier",
    "September development starts against a settled scope",
    ["Vanessa selects from the candidate set",
     "Candidate set to be confirmed in writing"],
    ["No measure until the chantier is named."],
    "Call 31 Jul 13:15: Vanessa picks a third from four candidates. "
    "The four are NOT named anywhere in the corpus. Yves stated he prefers not to impose it "
    "(Point Yves x Rafael, 21 juil 2026). Do not assume which four."))


if __name__ == "__main__":
    print(f"grooming {len(CARDS)} cards")
    for lst, name, desc in CARDS:
        r = api("POST", "/cards", idList=lst, name=name, desc=desc)
        print(f"  ok  {r['name']}")
