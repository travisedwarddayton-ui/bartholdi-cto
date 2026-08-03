#!/usr/bin/env python3
"""Groom the Planet Fitness Trello board against the call of 3 August 2026.

Source is the primary transcript, ~/live-transcribe/sessions/20260803-140034,
572 lines, 14:00:34 to 15:06:03 CEST. Everything written here is traceable to a
line in it. Where the call left something unstated, the card says so instead of
guessing.

Idempotent. Cards are matched by exact name, comments by a marker line, so
re-running changes nothing. Nothing is deleted and nothing already on the board
is rewritten; resolved cards move to Done carrying a comment that says what
resolved them.

Board vocabulary is the one already in use:
    C1 Coordination     complex project management        (pillar 03)
    C2 Cost estimation  transport and installation costs  (pillar 01)
    C3 Supplier conditions   named by Vanessa on 31 July  (pillar 04)
    S Structural        middleware and the data platform  (pillar 02)
    Programme           gates that apply across all four  (new prefix)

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

BACKLOG = "6a6c8d8607b6dc29c823dc1f"
AUG = "6a6c8d87b7724200467afe14"
PROG = "6a6c8d8707dade3a45f2a91b"
WAIT = "6a6c8d8980339f42ff3b4774"
DONE = "6a6c8d8a07dade3a45f2af9d"

SRC = "Call 3 Aug 2026, 14:00 to 15:06 CEST, transcript session 20260803-140034"
MARK = "_[groomed from the call of 3 Aug 2026]_"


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


def story(x, y, z, deliverables, measures, source=SRC) -> str:
    d = "\n".join(f"- {i}" for i in deliverables)
    m = "\n".join(f"- {i}" for i in measures)
    return (f"**As a** {x}\n**I need** {y}\n**So that** {z}\n\n"
            f"**Deliverables**\n{d}\n\n**Measure**\n{m}\n\n**Source**\n{source}")


# --------------------------------------------------------------- what resolved
# Three cards were open questions that the call answered. They move to Done with
# the answer attached, rather than being edited in place.
RESOLVE: list[tuple[str, str]] = [
    ("CEO meeting outcome, 2pm 31 Jul",
     "Held Friday 31 July with Vanessa, the CEO, Elric and Pascal. It went well and there was "
     "full buy in on the second proposal, the transport cost estimation tool. Vanessa also added "
     "a fifth candidate on top of the shortlist of four, which is now the third chantier. "
     "Reported back on the call of 3 August."),

    ("Vanessa: confirm use cases 1 and 2",
     "Split, and both halves are settled enough to close this card.\n\n"
     "**Use case 2, transport cost estimation. Approved.** Full buy in on Friday 31 July, "
     "proceeding at 100 percent.\n\n"
     "**Use case 1, coordination of complex projects. Not decided.** It became a build or buy "
     "question on the call: an ad hoc tool for one client against an existing product, Notion "
     "named as the candidate. Verdict due early September, tracked on its own card."),

    ("[C3] Third chantier: Vanessa to choose",
     "**Chosen.** Vanessa named it on Friday 31 July as a late add on, and it is not in the "
     "slides. It is the supplier conditions and catalogue automation: keep track of supplier "
     "catalogues, conditions and product detail, and push technical sheets to clients.\n\n"
     "The card correctly refused to assume the four candidates. For the record, the shortlist "
     "shown on the call was four items out of roughly thirty on the Notion board, and Vanessa's "
     "addition makes five. The four are still not named in anything I hold.\n\n"
     "Scope is now tracked under the [C3 Supplier conditions] cards. It was not examined deeply "
     "on the call and nothing is committed until the scoping session happens."),
]

# ----------------------------------------------------- new detail, no new card
# Where the call added detail to a card that already exists, the detail lands as
# a comment on that card. Creating a second card for it would be duplication.
ANNOTATE: list[tuple[str, str]] = [
    ("[C2 Cost estimation] Centralise historical transport and installation cost data",
     "**Now funded and first in the queue.** Use case 2 was approved on 31 July.\n\n"
     "Thomas collects the history from Vincent Allal, who is not taking holiday, through August. "
     "There is no central store today: a drive of past budgets in PDF, some spreadsheets, and "
     "something that was put in a database, described on the call as probably not rigorous.\n\n"
     "Route in is the governance platform Travis demonstrated on the call, so the client uploads "
     "into a tool they can keep, and we measure who actually engages with it."),

    ("[C2 Cost estimation] Carrier identification and external market data",
     "**Extended by the call.** Some transport providers publish quote estimators on their own "
     "sites, so part of the market view can be pulled rather than asked for.\n\n"
     "The rest is a workflow: send a request to a short list of existing logistics providers, "
     "collect the answers back, and let them enrich the data set and the model over time. Some "
     "of the return leg stays manual at first, which was accepted as good enough."),

    ("[C2 Cost estimation] Special case parameter model",
     "**Companion gap named on the call.** This card covers the installation parameters that "
     "defeated the Salesforce attempt. Transport has its own taxonomy, which nobody has written "
     "down: several transport cases, each with its own specificities and its own quote path.\n\n"
     "Tracked separately as [C2 Cost estimation] Categorise the transport use cases."),

    ("Draft the information request list for the client",
     "**Questions agreed on the call**, to be answered by their IT before the build commits:\n\n"
     "- Do they have a cloud provider, and which one. The architecture in Notion shows Salesforce "
     "and an in house Sage, and no infrastructure cloud at all.\n"
     "- Can they run a Docker container today, and if not, can they run one on their own "
     "infrastructure.\n"
     "- Will they accept an externally hosted solution, or does everything have to sit inside.\n"
     "- Are they open to a subscription model.\n\n"
     "The answers decide whether we host and they subscribe, which is the commercial preference."),
]

# ------------------------------------------------------------------- new cards
CARDS: list[tuple[str, str, str, str | None]] = []


def card(lst, name, desc, due=None):
    CARDS.append((lst, name, desc, due))


# pillar 01, transport cost estimation
card(PROG, "[C2 Cost estimation] Baseline averages from the historical data", story(
    "commercial building a devis",
    "the history loaded and read back as averages and basic statistics before any model exists",
    "the client sees their own data explained to them as the first win, which is what earns the "
    "engagement the room to build the estimator properly",
    ["Historical extract loaded through the governance platform",
     "Averages and coverage by transport case",
     "Engagement measured, who uploads and who returns"],
    ["No target stated on the call. This is the step that proves the data is usable at all."]),
    "2026-08-31")

card(AUG, "[C2 Cost estimation] Categorise the transport use cases", story(
    "Directeur Supply Chain (Vincent Allal)",
    "the transport cases written down with the specificity of each one",
    "the estimator is granular per route, equipment type and weight rather than an overall "
    "average, which is the difference between a usable bracket and a number nobody trusts",
    ["Taxonomy of transport cases from real past shipments",
     "The quote path that differs per case",
     "Gap list against what the parameter model already covers"],
    ["No measure stated. The call states the defect: the cases were never formalised."]),
    "2026-08-31")

# pillar 02, the data platform
card(AUG, "[S Structural] IT meeting with PFG IT, recorded", (
    "Rafael books it. Hold it in French so their IT speaks natively and the granularity survives; "
    "Travis is not in the room and transcribes the recording afterwards. They agreed to being "
    "recorded.\n\n"
    "Questions are on the information request list card. The outcome decides the hosting model, "
    "so this gates the infrastructure decision rather than following it.\n\n"
    f"**Source**\n{SRC}"), "2026-08-07")

card(BACKLOG, "[S Structural] Analytics and insight tab on the governance platform", story(
    "Directrice Générale (Vanessa)",
    "the platform to answer questions about the data it holds, not only collect it",
    "we sell a product on a recurring licence rather than billing advice. The stated position on "
    "the call is that the insight should be the product, not the transaction",
    ["Averages, suggestions and AI insight over the uploaded corpus",
     "Presented inside the same tool the client already uploads to",
     "Recurring licence framing, not a one time build"],
    ["No measure stated. This is the step that converts the collector into something licensable."]))

card(BACKLOG, "[S Structural] Hosting and subscription cost model", story(
    "Bartholdi",
    "the cost of hosting this ourselves set against a client hosted build, with the boundary on "
    "hosting and token exposure fixed before any price is quoted",
    "we can offer a fixed fee the client cannot refuse without moving their cost risk onto us. "
    "The call named the risk directly: a hosting provider or a model vendor raising prices after "
    "the fee is fixed",
    ["Cost per month at their volumes, hosted by us",
     "Same figure for a client hosted deployment on their own infrastructure",
     "Fixed fee proposal with the boundary written down",
     "IP ownership priced separately, as an option they ask for rather than a default"],
    ["Existing ballpark on the cost model card is about 20 USD per terabyte per month storage and "
     "near 1200 USD per month compute. Their real volumes are still outstanding.",
     "The call expects this to be cheap at first: few users, not much data."]),
    "2026-09-04")

# pillar 03, coordination of complex projects
card(AUG, "[C1 Coordination] Interview the users for build or buy bias", (
    "Rafael and Thomas, during August, while the client's teams are away and Vincent Allal is not.\n\n"
    "The point is not to gather requirements. It is to find out whether the likely users already "
    "love a particular tool. A strong existing preference is leverage and we would rather ride it "
    "than argue with it; what matters after that is whether we can be sticky around it.\n\n"
    "Notion is the name in the room. It is not in their architecture diagram, and it is known to "
    "be used personally by Elric, which is not the same as used across the organisation. Confirm "
    "which.\n\n"
    f"**Source**\n{SRC}"), "2026-08-31")

card(BACKLOG, "[C1 Coordination] Reseller and white label route", story(
    "Bartholdi",
    "the commercial terms for reselling an existing product under our own delivery",
    "buying does not mean losing the revenue. We host it, we set it up, we own the requirements "
    "and the data behind it, and we take a margin",
    ["White label or affiliate terms with the vendor",
     "Support model and who the client calls",
     "What we add around it: semantic layer, data repository, hosting, security"],
    ["No measure stated. The call's position is that the tool is rarely the problem; setup, data, "
     "usage and adoption are, and that is the part we sell."]))

card(BACKLOG, "[C1 Coordination] Hybrid proposal for the steering committee", story(
    "Directrice Générale (Vanessa)",
    "one proposal that puts white label and bespoke side by side with their cost of ownership",
    "the committee decides on numbers rather than on preference. The stated expectation is that "
    "the productised option wins on cost of ownership once it is shown honestly",
    ["Option A, white label of the tool the users already want",
     "Option B, bespoke implementation run by Bartholdi Labs",
     "Cost of ownership over both, including the recurring part",
     "Recommendation with the reasoning visible"],
    ["No measure stated. The gate is the committee, first or second week of September."]),
    "2026-09-04")

card(WAIT, "[C1 Coordination] Build or buy verdict on the project management tool", (
    "The decision Vanessa's use case 1 turned into. Build an ad hoc tool for one client, or buy "
    "and wrap something that exists.\n\n"
    "Due early September, ahead of the steering committee in the first or second week of "
    "September. The August interviews and the reseller terms are the inputs.\n\n"
    f"**Source**\n{SRC}"), "2026-09-04")

# pillar 04, supplier conditions and catalogues
card(AUG, "[C3 Supplier conditions] Scoping session with Travis", (
    "45 to 60 minutes, nearest slot. Rafael books it.\n\n"
    "This chantier was raised on the call but not examined deeply enough to commit to anything, "
    "and Travis declined to make the call off the cuff. Nothing is estimated, staffed or promised "
    "until this session has happened.\n\n"
    f"**Source**\n{SRC}"), "2026-08-07")

card(AUG, "[C3 Supplier conditions] Write up the three cases", story(
    "project architect",
    "the three related cases written down, with confirmation of which one Vanessa actually asked "
    "for",
    "the scoping session starts from a shared description instead of rediscovering the problem",
    ["Case A, equipment already broken and the repair terms are unknown",
     "Case B, match supplier conditions, maintenance model and customer support route to the SLA "
     "sold to the client. Vincent Allal is asking for this one actively",
     "Case C, supplier catalogues change constantly and updating theirs is manual and often skipped, "
     "and product technical sheets have to be sent to clients per product",
     "Which of the three Vanessa named on 31 July"],
    ["No measure stated. The call describes the process as totally broken."]),
    "2026-08-07")

card(BACKLOG, "[C3 Supplier conditions] Technical design for the conditions store", story(
    "Directeur Supply Chain (Vincent Allal)",
    "one store holding supplier conditions, maintenance model and support terms per piece of "
    "equipment",
    "supply chain knows where it stands against equipment that sales has already sold, and the "
    "SLA offered to the client can be checked against what the supplier will actually honour",
    ["Entity model for supplier, contract conditions, equipment, maintenance and support terms",
     "Matching between what was sold and what the supplier commits to",
     "Ingestion of conditions that today sit inside PDF contracts"],
    ["No measure stated. The failure named on the call is that a sale is signed at a trade show "
     "and supply chain then discovers the conditions afterwards, if it can find the PDF."]))

card(WAIT, "[C3 Supplier conditions] Process repair with Pascal", (
    "Running in parallel with the tooling and not blocked by it. Pascal, the mentor, is working "
    "the process itself so that supply chain evaluates supplier conditions and pricing before "
    "sales commits, rather than after.\n\n"
    "A tool over a broken process only makes the breakage faster, so the sequencing matters. "
    "Track the process outcome here and reflect it in the conditions store design.\n\n"
    f"**Source**\n{SRC}"))

# programme gates, across all four
card(PROG, "[Programme] Technical design and definition of done per use case", story(
    "Bartholdi",
    "a technical design and a written definition of done for each use case, with payment "
    "milestones attached to them",
    "nobody is onboarded to execute an undefined scope, and there is a moment where we can say it "
    "is done and ask to be paid. Neither document exists today and it was raised as the blocker "
    "before any staffing decision",
    ["Technical design per use case",
     "Definition of done per use case, agreed with the client",
     "Payment milestones mapped onto those definitions",
     "Effort estimate that follows from the design rather than preceding it"],
    ["No measure. This is the gate: no resourcing decision until it exists.",
     "The client is not paying up front. The first phase invoice is being issued, so the "
     "milestones need to mean something."]),
    "2026-08-14")

card(BACKLOG, "[Programme] Front end developer, hire or freelance", (
    "The one resourcing gap named on the call. Data architecture and the infrastructure middle "
    "layer are covered for the next two to three weeks, and that is the real deadline; what is "
    "missing is somebody to make the tool useful, usable and engaging.\n\n"
    "Assessed as the easiest of the three roles to find. Internal hire against freelance is "
    "decided once the technical design exists, not before. The stated preference is to keep part "
    "of the development in house and build the team around it rather than subcontract everything, "
    "which is what has been done up to now.\n\n"
    "User interface requirements will move as the client learns what they want, so this hire can "
    "start before the interface is fully specified.\n\n"
    f"**Source**\n{SRC}"), "2026-08-21")

card(AUG, "[Programme] Notion access for Travis, and the Oreus introduction", (
    "Two small unblocks that Rafael owes.\n\n"
    "Notion access, plus the rest of the internal tooling. The client architecture diagram and "
    "the full use case board both live there and Travis is working without them.\n\n"
    "Introduction to Oreus and their platform. **Decision so far: not in the picture.** No clear "
    "need for their platform has been identified for this project, and there are no sovereignty "
    "constraints on this client that would force it. The introduction happens so the question is "
    "closed on knowledge rather than on absence.\n\n"
    f"**Source**\n{SRC}"), "2026-08-07")

card(PROG, "[Programme] Client proposal, Friday 7 August", (
    "Internal prep at 13:00 on Tuesday 4 August, three of us: Travis, Thomas and Rafael. Thomas "
    "presents his own proposal on Thursday 6 August and has asked Nicolas for a view on the "
    "architecture.\n\n"
    "Everything in the proposal has to hold against the cost of ownership story, because the same "
    "numbers reappear at the steering committee in September.\n\n"
    f"**Source**\n{SRC}"), "2026-08-07")

card(WAIT, "[Programme] First phase invoice", (
    "The client was invoiced but had not paid as of Friday 31 July. The first phase invoice is "
    "being issued and the contract is being re read to confirm the terms.\n\n"
    "Relevant because the payment milestones on the definition of done card have to line up with "
    "what the contract already says.\n\n"
    f"**Source**\n{SRC}"))


def main() -> None:
    cards = api("GET", f"/boards/{BOARD}/cards", fields="name,idList")
    by_name = {c["name"]: c for c in cards}
    lists = {l["id"]: l["name"] for l in api("GET", f"/boards/{BOARD}/lists")}

    def commented(cid: str) -> bool:
        acts = api("GET", f"/cards/{cid}/actions", filter="commentCard", limit=50)
        return any(MARK in a["data"]["text"] for a in acts)

    for name, text in RESOLVE:
        c = by_name.get(name)
        if not c:
            print(f"  skip, not on board: {name}")
            continue
        if c["idList"] != DONE:
            api("PUT", f"/cards/{c['id']}", idList=DONE, pos="top")
            print(f"  done      {name}")
        if not commented(c["id"]):
            api("POST", f"/cards/{c['id']}/actions/comments", text=f"{MARK}\n\n{text}")
            print(f"  comment   {name}")

    for name, text in ANNOTATE:
        c = by_name.get(name)
        if not c:
            print(f"  skip, not on board: {name}")
            continue
        if not commented(c["id"]):
            api("POST", f"/cards/{c['id']}/actions/comments", text=f"{MARK}\n\n{text}")
            print(f"  comment   {name}")
        else:
            print(f"  unchanged {name}")

    # the transport data card is approved work now, not backlog
    c = by_name.get("[C2 Cost estimation] Centralise historical transport and installation cost data")
    if c and c["idList"] != PROG:
        api("PUT", f"/cards/{c['id']}", idList=PROG, pos="top", due="2026-08-31")
        print("  moved     transport cost history, backlog to in progress")

    for lst, name, desc, due in CARDS:
        if name in by_name:
            print(f"  exists    {name}")
            continue
        p = dict(idList=lst, name=name, desc=desc, pos="bottom")
        if due:
            p["due"] = due
        api("POST", "/cards", **p)
        print(f"  created   [{lists[lst]}] {name}")


if __name__ == "__main__":
    main()
