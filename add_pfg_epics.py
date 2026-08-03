#!/usr/bin/env python3
"""Add the epic layer to the Planet Fitness Trello board.

Trello free has no native epic. Verified against this board rather than assumed:

    workspace offering            trello.free
    premiumFeatures on the board  backgrounds, stickers, emoji, plugins only.
                                  No Timeline, Table, Dashboard or Calendar view,
                                  which is where a portfolio rollup would live.
    POST /customFields            403, "Custom Fields Power-Up disabled for board"
    labels                        six slots, all unnamed, unused on all 35 cards

So the epic level is carried by the three things a free board does have:

    1. the board description, the only true board level context slot
    2. named labels, which turn the [C1] style prefix into a one click filter
    3. a leftmost list of pillar cards holding the business context

Idempotent. Labels are matched by colour, cards by exact name, so a re-run
changes nothing. Existing cards keep their descriptions; only labels are added.

Copy rule: no em dashes, no en dashes, no pipes and no hyphens in my own prose.
"""
from __future__ import annotations

import json
import pathlib
import urllib.parse
import urllib.request

env = dict(l.split("=", 1) for l in
           (pathlib.Path.home() / ".config/trello/credentials.env").read_text().splitlines()
           if l.strip() and not l.startswith("#"))
KEY, TOKEN = env["TRELLO_KEY"], env["TRELLO_TOKEN"]
BOARD = env["TRELLO_BOARD_PFG"]

SRC = "Call 3 Aug 2026, transcript session 20260803-140034"


def api(method: str, path: str, **params):
    params.update(key=KEY, token=TOKEN)
    url = f"https://api.trello.com/1{path}"
    data = urllib.parse.urlencode(params).encode()
    if method == "GET":
        req = urllib.request.Request(f"{url}?{data.decode()}")
    else:
        req = urllib.request.Request(url, data=data, method=method)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read() or "{}")


# ------------------------------------------------------------- board context
BOARD_DESC = """PFG engagement. Four pillars, one objective.

**Win the reference account, then sell the same thing again.** Planet Fitness is \
strategic rather than ordinary work: it becomes the southern reference, it carries an \
upsell list of around 30 use cases with four already shortlisted, and it opens a 2027 \
roadmap. Client success ranks above architectural perfection, and delivery has to be premium.

- **Outcome, not a POC.** A working solution, ROI confirmed after implementation.
- **Cost of ownership held.** We own the target AI architecture as a deliverable. The choice \
made now must not let cost run away later, on hosting or on tokens.
- **Product, not advice.** Each automation ships as a hosted subscription with a fixed fee on \
the core, so the client carries no software cost surprises and we carry recurring revenue.
- **Built to be resold.** The architecture serves today's scope and tomorrow's, when PFG \
resells services to its 2 500 partner clubs. Oreus and Dev-ID stay out until a need is proven.

Labels are the pillars. Filter by one to see its whole chantier. The pillar cards in the \
first list carry the business context and the definition of success for each."""

# colour, label name, name prefixes that map to it
LABELS: list[tuple[str, str, tuple[str, ...]]] = [
    ("green",  "C2 Cost estimation",     ("[C2",)),
    ("purple", "S Structural",           ("[S ",)),
    ("blue",   "C1 Coordination",        ("[C1",)),
    ("orange", "C3 Supplier conditions", ("[C3",)),
    ("red",    "Programme",              ("[Programme",)),
]

# cards whose names carry no prefix, mapped by hand
BY_HAND = {
    "Draft the information request list for the client": "S Structural",
    "Get actual data volumes to firm up the cost model": "S Structural",
    "GCP VS Snowflake architecture and semantic layer prototype": "S Structural",
    "Vanessa: confirm use cases 1 and 2": "Programme",
    "CEO meeting outcome, 2pm 31 Jul": "Programme",
}

EPIC_LIST = "Pillars and business context"


def epic(n, title, status, context, done, commercial, measure, cards) -> tuple[str, str]:
    return (f"{n} {title}",
            f"**Status** {status}\n\n"
            f"**Why it exists**\n{context}\n\n"
            f"**What done looks like**\n{done}\n\n"
            f"**Why it matters commercially**\n{commercial}\n\n"
            f"**Measure**\n{measure}\n\n"
            f"**Its cards**\nFilter the board by the {cards} label.\n\n"
            f"**Source**\n{SRC}, plus the corpus already cited on the cards below it.")


EPICS = [
    epic("01", "Logistics cost estimation", "Approved 31 July, proceeding at 100 percent",
         "PFG cannot price transport. A budget is built by hand, case by case, and quote "
         "construction depends on whoever happens to know. The Equipements audit records a "
         "limited standardisation of port and installation cost rules, causing inconsistencies "
         "and delays. There is no central store of what past shipments actually cost: a drive of "
         "budgets in PDF, some spreadsheets, and something in a database that nobody expects to "
         "be rigorous.",
         "A commercial asks what it costs to move ten electric bikes from the supplier in Poland "
         "to a gym in Paris, and gets a bracket good enough to put in a client budget. Granular "
         "by route, equipment type and weight, not an overall average. Labelled as not "
         "contractual.",
         "First delivery and the reference. It is also the wedge for the platform, because it is "
         "the reason their data gets centralised at all, and it puts us next to Vincent Allal "
         "before the September committee.",
         "Equipements KPI M6, roughly 30 percent reduction in devis time. KPI M12, devis to order "
         "cycle roughly 25 percent. Both figures render damaged in the source PDF and are flagged "
         "on the cards; confirm before either is quoted to the client.",
         "**C2 Cost estimation**"),

    epic("02", "The data platform underneath", "In build, POC shown to the client on 3 August",
         "Their own IT synthesis says it plainly: no real data warehouse. Data is doubled into "
         "Salesforce, Sage, Excel and SharePoint, reports land at J+10 to J+15, and ungoverned AI "
         "use is ranked defect 5 of 5 in the audit Pareto. Elric Plumeau asked explicitly that "
         "this reach Vanessa: the POCs must not become two more islands.",
         "One place the client uploads to, that classifies and stores what it receives, shows "
         "lineage and quality, compiles their written policies into rules, keeps an audit log, "
         "and then answers questions about their own data.",
         "This is the product. It is what turns a fixed price build into a recurring licence, and "
         "it is the layer the other three pillars stand on. It gives them the benefit of a data "
         "warehouse without the price of one, and it is what we would resell to the club network.",
         "Baseline zero. No AI interaction logging is recorded as operating anywhere in the "
         "corpus. Hosting economics are still a ballpark and are tracked on their own card.",
         "**S Structural**"),

    epic("03", "Coordination of complex projects", "Build or buy, verdict early September",
         "A club is built from an empty shell: layout, several suppliers on different lead times, "
         "delivery, installation. The corpus records that PFG runs these projects without an "
         "adapted tracking tool, and that no tactical decision is steerable in real time. "
         "Alexandre set the condition: not a chatbot, something visual and calendar based, and "
         "validate the UX before choosing the architecture.",
         "Milestones, deliveries and installations visible in one place across every supplier on "
         "a project, with sub contractors uploading their own status through restricted access, "
         "and slippage visible inside the week rather than at J+15.",
         "The open question is whether to build it at all. Buying does not mean losing the "
         "revenue: if we host it, set it up, own the requirements and the data behind it, we take "
         "the margin either way. A tool the users already want is leverage, not a defeat.",
         "Baseline stated: reporting latency J+10 to J+15. No target latency is stated anywhere; "
         "set it with Vanessa before build.",
         "**C1 Coordination**"),

    epic("04", "Supplier conditions and catalogues", "Named by Vanessa on 31 July, not yet scoped",
         "A sales person signs an MOU at a trade show and sells the equipment. Supply chain then "
         "has to discover what was actually agreed, usually out of a PDF, if the PDF can be "
         "found. Meanwhile supplier catalogues change constantly, updating theirs is manual and "
         "often skipped, and product technical sheets have to be sent to clients by hand.",
         "Supply chain can check, per piece of equipment, what the supplier commits to on "
         "maintenance and support before an SLA is offered to a client. Catalogues stay current "
         "and technical sheets reach clients without anyone retyping them.",
         "This is the third chantier, so it completes the contracted three. Vincent Allal is "
         "asking for the conditions matching actively, which makes it the fastest route to a "
         "supply chain sponsor who speaks well of us to Vanessa.",
         "No measure yet. The process is described as totally broken, and Pascal is repairing the "
         "process itself in parallel. A tool over a broken process only makes the breakage faster.",
         "**C3 Supplier conditions**"),

    epic("05", "Programme gates", "Standing, applies to all four pillars",
         "Three automations are committed under the contract and a fourth sits on top. There is "
         "no technical design and no written definition of done for any of them, and the client "
         "was invoiced but had not paid as of 31 July. Development has been subcontracted up to "
         "now, so there is no internal team to hand work to yet.",
         "A technical design and a definition of done per use case, with payment milestones "
         "mapped onto them, before anybody is onboarded to execute. A named front end resource. "
         "A cost of ownership story that survives the September committee.",
         "This is where the account is won or lost. The stated priority is client success over "
         "architectural perfection, because a premium delivery here opens the 2027 roadmap and "
         "the resale into the club network. Oreus and Dev-ID stay out until a need is proven.",
         "No measure. These are gates, not outcomes: no resourcing decision until the design "
         "exists, and no fixed fee quoted until the hosting boundary is written down.",
         "**Programme**"),
]


def main() -> None:
    # 1. board level context
    b = api("GET", f"/boards/{BOARD}", fields="desc")
    if b.get("desc", "").strip() != BOARD_DESC.strip():
        api("PUT", f"/boards/{BOARD}", desc=BOARD_DESC)
        print("  board description set")
    else:
        print("  board description unchanged")

    # 2. name the label slots
    labels = api("GET", f"/boards/{BOARD}/labels", fields="name,color", limit=50)
    by_colour = {l["color"]: l for l in labels}
    ids: dict[str, str] = {}
    for colour, name, _ in LABELS:
        l = by_colour.get(colour)
        if not l:
            l = api("POST", "/labels", idBoard=BOARD, name=name, color=colour)
            print(f"  label created  {name}")
        elif l["name"] != name:
            api("PUT", f"/labels/{l['id']}", name=name)
            print(f"  label named    {colour} to {name}")
        ids[name] = l["id"]

    prefix_to_label = {p: name for _, name, ps in LABELS for p in ps}

    # 3. apply the pillar label to every card
    cards = api("GET", f"/boards/{BOARD}/cards", fields="name,idList,labels")
    applied = 0
    pillar_ids = set(ids.values())
    for c in cards:
        if any(l["id"] in pillar_ids for l in c["labels"]):
            continue  # already placed, including the pillar cards themselves
        want = BY_HAND.get(c["name"])
        if not want:
            for pref, name in prefix_to_label.items():
                if c["name"].startswith(pref):
                    want = name
                    break
        if not want:
            print(f"  no pillar      {c['name']}")
            continue
        if any(l["id"] == ids[want] for l in c["labels"]):
            continue
        api("POST", f"/cards/{c['id']}/idLabels", value=ids[want])
        applied += 1
    print(f"  labels applied to {applied} cards")

    # 4. the pillar cards themselves, leftmost list
    lists = api("GET", f"/boards/{BOARD}/lists")
    lst = next((l for l in lists if l["name"] == EPIC_LIST), None)
    if not lst:
        lst = api("POST", "/lists", idBoard=BOARD, name=EPIC_LIST, pos="top")
        print(f"  list created   {EPIC_LIST}")
    by_name = {c["name"]: c for c in cards}
    for name, desc in EPICS:
        if name in by_name:
            print(f"  exists         {name}")
            continue
        pillar = next(k for k in ids if f"**{k}**" in desc)
        api("POST", "/cards", idList=lst["id"], name=name, desc=desc,
            idLabels=ids[pillar], pos="bottom")
        print(f"  pillar card    {name}")


if __name__ == "__main__":
    main()
