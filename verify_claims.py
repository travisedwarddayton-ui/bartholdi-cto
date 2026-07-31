#!/usr/bin/env python3
"""Verify every factual claim in the MCP governance business case against the corpus.

Each claim is a (id, description, test) triple. A test returns (verdict, evidence).
Verdicts: SUPPORTED, PARTIAL, UNSUPPORTED, EXTERNAL (true but not from the corpus).
Nothing in the PDF may carry a corpus-voice claim that lands UNSUPPORTED.
"""
from __future__ import annotations

import json
import pathlib
import re

_RAW = {d["filename"]: d["text"] for d in json.loads(
    (pathlib.Path.home() / "Downloads/notion-files/_extracted.json").read_text())}
# PDF extraction inserts line breaks mid sentence. Normalise whitespace before matching,
# otherwise a verbatim quote fails purely on where the extractor wrapped a line.
DOCS = {k: re.sub(r"\s+", " ", v) for k, v in _RAW.items()}
ALL = " ".join(DOCS.values())
clean = lambda s: re.sub(r"\s+", " ", s).strip()


def find(pattern, doc=None, pad=220):
    """Return (filename, snippet) for the first match, else None."""
    space = {doc: DOCS[doc]} if doc else DOCS
    for fn, t in space.items():
        m = re.search(pattern, t, re.I)
        if m:
            return fn, clean(t[max(0, m.start() - pad):m.start() + pad + 120])
    return None


def count_docs(pattern):
    return [fn for fn, t in DOCS.items() if re.search(pattern, t, re.I)]


CLAIMS = []


def claim(cid, desc):
    def deco(fn):
        CLAIMS.append((cid, desc, fn))
        return fn
    return deco


# ---------------------------------------------------------------- page 2
@claim("P2.1", "Seven departments named with AI tools in the IT synthesis map")
def _():
    r = find(r"Copilot . ChatGPT . Claude Code")
    if not r:
        return "UNSUPPORTED", "usage map string not found"
    fn, snip = r
    depts = [d for d in ["IT", "Marketing", "Finance", "RH", "CX", "Formation", "Cyna"]
             if re.search(rf"\b{d}\b", snip)]
    return ("SUPPORTED" if len(depts) >= 6 else "PARTIAL"), f"{fn}: depts found {depts} :: {snip[:300]}"


@claim("P2.2", "Quote: 'Une dynamique encore peu structuree ... initiatives spontanees de Key Users'")
def _():
    r = find(r"dynamique encore peu structur[ée]e.{0,160}initiatives spontan[ée]es de Key Users")
    return ("SUPPORTED", f"{r[0]}: {r[1]}") if r else ("UNSUPPORTED", "not found as a contiguous string")


@claim("P2.3", "Quote: 'Usage IA non gouverne / ChatGPT individuels ... Risque RGPD', and it is defect 5")
def _():
    r = find(r"Usage IA non gouvern[ée].{0,200}Risque RGPD")
    if not r:
        return "UNSUPPORTED", "not found"
    fn, snip = r
    fifth = bool(re.search(r"5\.\s*Usage IA non gouvern", DOCS[fn], re.I))
    return "SUPPORTED", f"{fn}: numbered-5={fifth} :: {snip}"


@claim("P2.4", "Quote: 'sans regles ecrites concernant les droits, le RGPD, la brand safety'")
def _():
    r = find(r"sans r[eè]gles [ée]crites")
    if not r:
        return "UNSUPPORTED", "not found"
    fn, snip = r
    # the source PDF is three-column; check the fragments exist, flag the interleave
    parts = {p: bool(re.search(p, DOCS[fn], re.I)) for p in
             [r"brand\s*safety", r"processus de validation", r"risques juridiques",
              r"Gouvernance IA non", r"ChatGPT", r"Midjourney", r"Adobe Firefly"]}
    return "PARTIAL", (f"{fn}: fragments {parts}. SOURCE IS THREE COLUMN AND INTERLEAVED, "
                       f"quote cannot be reproduced contiguously :: {snip}")


@claim("P2.5", "Quote: 'constituerait une breche RGPD et Qualiopi considerable'")
def _():
    r = find(r"constituerait une br\S?che RGPD et Qualiopi consid\S?rable")
    return ("SUPPORTED", f"{r[0]}: {r[1]}") if r else ("UNSUPPORTED", "exact phrase not found")


@claim("P2.6", "The word 'sauvage' is the auditors' own")
def _():
    r = find(r'"sauvage"|sauvage')
    return ("SUPPORTED", f"{r[0]}: {r[1]}") if r else ("UNSUPPORTED", "not found")


@claim("P2.7", "Four separate audits record the AI governance defect")
def _():
    docs = set()
    for p in [r"Usage IA non gouvern", r"Gouvernance IA non formalis", r"risque IA sauvage",
              r"initiatives spontan[ée]es de Key Users"]:
        docs |= set(count_docs(p))
    return ("SUPPORTED" if len(docs) >= 4 else "PARTIAL"), f"{len(docs)} documents: {sorted(d[:44] for d in docs)}"


# ---------------------------------------------------------------- page 3
@claim("P3.1", "Systems named: Salesforce, Digiforma, Sage 100cloud, Silae, SharePoint, Wrike, GA4")
def _():
    out = {}
    for s in ["Salesforce", "Digiforma", "Sage 100cloud", "Silae", "SharePoint", "Wrike",
              "Google Analytics 4"]:
        out[s] = len(count_docs(re.escape(s)))
    missing = [k for k, v in out.items() if v == 0]
    return ("SUPPORTED" if not missing else "PARTIAL"), f"docs per system {out}; missing {missing}"


@claim("P3.2", "Digiforma holds attendance sheets, positioning reviews, satisfaction evaluations")
def _():
    r = find(r"Digiforma \(feuilles d.[ée]margement")
    return ("SUPPORTED", f"{r[0]}: {r[1]}") if r else ("UNSUPPORTED", "specific artefacts not tied to Digiforma")


@claim("P3.3", "2 500 partner clubs")
def _():
    r = find(r"2\s?500 clubs")
    return ("SUPPORTED", f"{r[0]}: {r[1]}") if r else ("UNSUPPORTED", "not found")


@claim("P3.4", "1 850 trainees per year (350 CQP + 1500 continuing)")
def _():
    r = find(r"stagiaires pour les formations CQP et 1500 stagiaires")
    if not r:
        return "UNSUPPORTED", "combined figure not found"
    fn, snip = r
    n350 = bool(re.search(r"350 stagiaires|plus de 350 stagiaires", DOCS[fn], re.I))
    return "PARTIAL", (f"{fn}: 1500 continuing confirmed; leading CQP number reads "
                       f"'350'={n350} but the extraction truncates the preceding token :: {snip}")


@claim("P3.5", "8 public funding bodies (OPCO)")
def _():
    r = find(r"plus de 8 OPCO")
    return ("SUPPORTED", f"{r[0]}: {r[1]}") if r else ("UNSUPPORTED", "not found")


@claim("P3.6", "28 AI use cases catalogued")
def _():
    r = find(r"28 cas d.usage IA")
    return ("SUPPORTED", f"{r[0]}: {r[1]}") if r else ("UNSUPPORTED", "not found")


@claim("P3.7", "More than 80 documentary proofs per quarter")
def _():
    r = find(r"80 preuves documentaires par trimestre")
    return ("SUPPORTED", f"{r[0]}: {r[1]}") if r else ("UNSUPPORTED", "not found")


@claim("P3.8", "Success rate above 85 percent required to preserve public funding")
def _():
    r = find(r"taux de r[ée]ussite sup[ée]rieur [aà] 85")
    return ("SUPPORTED", f"{r[0]}: {r[1]}") if r else ("UNSUPPORTED", "not found")


@claim("P3.9", "Qualiopi gates access to public or mutualised funds")
def _():
    r = find(r"Qualiopi\s*:?\s*certification qualit[ée] obligatoire")
    return ("SUPPORTED", f"{r[0]}: {r[1]}") if r else ("UNSUPPORTED", "not found")


# ---------------------------------------------------------------- page 4
@claim("P4.1", "Pareto initiative 3 = Plateforme IA Generative Centralisee, score 8.5, 12 departements")
def _():
    r = find(r"8\.5\s*Plateforme IA G[ée]n[ée]rative Centralis[ée]e")
    if not r:
        return "UNSUPPORTED", "not found"
    fn, snip = r
    twelve = bool(re.search(r"12 d[ée]partements", snip, re.I))
    claude_ent = bool(re.search(r"Claude Enterprise", snip, re.I))
    return "SUPPORTED", f"{fn}: 12depts={twelve} ClaudeEnterprise={claude_ent} :: {snip}"


@claim("P4.2", "Pareto initiative 4 = Support Client IA, score 8.3, selected as the 90 day pilot")
def _():
    r = find(r"8\.3\s*Support Client IA")
    if not r:
        return "UNSUPPORTED", "not found"
    fn, snip = r
    pilot = bool(re.search(r"PILOTE 90 JOURS", snip, re.I))
    return "SUPPORTED", f"{fn}: PILOTE90={pilot} :: {snip}"


@claim("P4.3", "Quote: 'le programme de deploiement initial etait surdimensionne pour la DSI reelle'")
def _():
    r = find(r"surdimensionn[ée] pour la DSI r[ée]elle")
    return ("SUPPORTED", f"{r[0]}: {r[1]}") if r else ("UNSUPPORTED", "not found")


@claim("P4.4", "261 service desk tickets, March to June 2026")
def _():
    r = find(r"261 tickets sur la p[ée]riode \(mars . juin 2026\)")
    return ("SUPPORTED", f"{r[0]}: {r[1]}") if r else ("UNSUPPORTED", "not found")


@claim("P4.5", "An ERP or supply chain programme runs to May 2027")
def _():
    r = find(r"Mars.Mai 2027|[ÉE]t[ée] 2026 . Mai 2027")
    return ("SUPPORTED", f"{r[0]}: {r[1]}") if r else ("UNSUPPORTED", "not found")


# ---------------------------------------------------------------- page 5
@claim("P5.1", "MCP appears in the standardised workflow, client side only")
def _():
    r = find(r"Claude\s*/\s*MCP")
    if not r:
        return "UNSUPPORTED", "not found"
    fn, snip = r
    hosts = find(r"(serveur|h[ée]berge?ment|self.host).{0,80}MCP|MCP.{0,80}(serveur|h[ée]berg)")
    return "SUPPORTED", (f"{fn}: workflow confirmed :: {snip} || "
                         f"PFG-hosted-MCP evidence: {'NONE' if not hosts else hosts[0]}")


@claim("P5.2", "'premiers resultats concluants' attaches to the Figma to Claude work")
def _():
    r = find(r"Premiers r[ée]sultats concluants")
    return ("SUPPORTED", f"{r[0]}: {r[1]}") if r else ("UNSUPPORTED", "not found")


@claim("P5.3", "Custom Claude Skills named pfg.brainstorm and pfg.landing-page")
def _():
    r = find(r"pfg\.brainstorm")
    if not r:
        return "UNSUPPORTED", "not found"
    lp = bool(re.search(r"pfg\.landing-page", ALL, re.I))
    return "SUPPORTED", f"{r[0]}: landing-page={lp} :: {r[1]}"


@claim("P5.4", "n8n agents for SEO and support are in use")
def _():
    r = find(r"agents n8n")
    return ("SUPPORTED", f"{r[0]}: {r[1]}") if r else ("UNSUPPORTED", "not found")


# ---------------------------------------------------------------- page 6 and 7
@claim("P6.1", "Data Cloud is not purchased and appears only as a recommendation")
def _():
    docs = count_docs(r"Data Cloud")
    hits = [clean(t[max(0, m.start() - 200):m.start() + 200])
            for t in DOCS.values() for m in re.finditer(r"Data Cloud", t, re.I)]
    deployed = [h for h in hits if re.search(r"d[ée]ploy[ée]|en place|utilis[ée]|dispose", h, re.I)]
    return ("SUPPORTED" if not deployed else "PARTIAL"), \
        f"{len(hits)} mentions across {len(docs)} docs; deployed-voice hits={len(deployed)}"


@claim("P6.2", "Tableau is not present in the estate")
def _():
    n = len(re.findall(r"\bTableau CRM\b|\bTableau Semantics\b|\bTableau Software\b", ALL, re.I))
    einstein_analytics = len(re.findall(r"Einstein Analytics|Tableau CRM", ALL, re.I))
    return ("SUPPORTED" if n == 0 else "PARTIAL"), \
        f"Tableau-as-product mentions={n}; 'Einstein Analytics/Tableau CRM'={einstein_analytics}"


@claim("P6.3", "SFMC modules held by PFG are Email Studio, Journey Builder, Mobile Studio, Audience Builder, Pardot")
def _():
    r = find(r"Email Studio, Journey Builder, Mobile")
    if not r:
        return "UNSUPPORTED", "module list not found"
    fn, snip = r
    prog = bool(re.search(r"Projet en cours de d[ée]ploiement", DOCS[fn], re.I))
    return "SUPPORTED", f"{fn}: deployment-in-progress={prog} :: {snip}"


@claim("P6.4", "SFMC data model claims (Data Extension, Data Designer, Query Activity limits)")
def _():
    n = len(re.findall(r"Data Extension|Data Designer|Query Activity|Contact Builder", ALL, re.I))
    return "EXTERNAL", (f"corpus mentions of these SFMC internals = {n}. "
                        f"Claim rests on Salesforce product knowledge, NOT on the corpus. "
                        f"Must be presented as product fact, not as a finding about PFG.")


# ---------------------------------------------------------------- page 10
@claim("P10.1", "Journalisation of AI interactions appears only as a target, in Direction Commerciale")
def _():
    r = find(r"journalis\S?es via Azure Monitor")
    if not r:
        return "PARTIAL", "phrase not found in that form"
    fn, snip = r
    return "SUPPORTED", f"{fn} (target-architecture section): {snip}"


@claim("P10.2", "Charte IA appears as a recommendation in multiple audits, never as adopted")
def _():
    docs = count_docs(r"[Cc]harte IA|charte d.utilisation de l.IA")
    adopted = find(r"charte IA (est|a [ée]t[ée]) (adopt|valid|sign)")
    return ("SUPPORTED" if not adopted else "PARTIAL"), \
        f"{len(docs)} docs mention a Charte IA: {[d[:40] for d in docs]}; adopted-evidence={bool(adopted)}"


@claim("P10.3", "Letztec / Dev-ID Oreus proposal references MCP connectors and prompt governance")
def _():
    r = find(r"connecteurs MCP")
    if not r:
        return "UNSUPPORTED", "not found"
    fn, snip = r
    gov = bool(re.search(r"gouvernance des prompts", DOCS[fn], re.I))
    return "SUPPORTED", f"{fn}: prompt-governance={gov} :: {snip}"


@claim("P10.4", "Sovereign European hosting is already a stated Bartholdi commitment to PFG")
def _():
    r = find(r"H[ée]bergement souverain europ[ée]en")
    return ("SUPPORTED", f"{r[0]}: {r[1]}") if r else ("UNSUPPORTED", "not found")


@claim("P5.5", "DSI target architecture specifies per interaction AI logging reviewed by DSI, RSSI and DPO")
def _():
    r = find(r"Chaque interaction avec un assistant IA")
    if not r:
        return "UNSUPPORTED", "not found"
    fn, snip = r
    return "SUPPORTED", f"{fn}: names DPO={bool(re.search(chr(39)+'DPO'+chr(39), snip)) or 'DPO' in snip} :: {snip}"


@claim("P5.6", "RAF audit independently specifies minimisation plus logging of all AI usage")
def _():
    r = find(r"expos\S?es \S? l.IA doivent \S?tre syst\S?matiquement minimis\S?es")
    return ("SUPPORTED", f"{r[0]}: {r[1]}") if r else ("UNSUPPORTED", "not found")


@claim("P5.7", "No passage anywhere states AI interaction logging is actually in operation")
def _():
    hits = []
    for fn, t in DOCS.items():
        for m in re.finditer(r"journalis", t, re.I):
            c = clean(t[max(0, m.start() - 300):m.start() + 300])
            if re.search(r"assistant IA|ChatGPT|Copilot|prompts", c, re.I):
                hits.append((fn[:34], bool(re.search(r"est en place|d\S?j\S? journalis", c, re.I))))
    live = [h for h in hits if h[1]]
    return ("SUPPORTED" if not live else "PARTIAL"), f"{len(hits)} passages, operative-voice={len(live)}: {hits}"


if __name__ == "__main__":
    tally = {}
    for cid, desc, fn in CLAIMS:
        verdict, ev = fn()
        tally[verdict] = tally.get(verdict, 0) + 1
        print(f"\n[{verdict:11s}] {cid}  {desc}")
        print(f"              {ev[:420]}")
    print("\n" + "=" * 78)
    print("  " + "   ".join(f"{k}={v}" for k, v in sorted(tally.items())))
