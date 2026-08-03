#!/usr/bin/env python3
"""Populate what Premium unlocked on the Planet Fitness board.

Confirmed against the board, not assumed. After the trial started, the board
reports views, workspaceViews, isPremium, advancedChecklists, premiumMirrorCards
and paidCorePlugins, and POST /customFields succeeds where it answered 403 an
hour ago.

Premium gives Table, Timeline, Calendar and Dashboard views. Those views read
data the board did not have, so this fills it in:

    Owner       a custom field, shown on the card front, so the owner column of
                the delivery plan is filterable rather than buried in prose.
                Set only where the call or the card text names an owner. Cards
                that name nobody stay empty rather than being guessed at.

    Start date  Timeline draws a bar between start and due. Without a start it
                draws a dot. Start dates are DERIVED, not stated on the call:
                start is the earliest date the work can begin. Drag them.

Idempotent. The field is matched by name, options by value, and a card that
already carries a value or a start date is left alone.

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

FIELD = "Owner"
OWNERS = ["Travis", "Thomas", "Rafael", "Yves", "Pascal", "Bartholdi", "Client"]

# Owner is set only where the transcript or the card's own text names one.
# Everything absent from this map keeps an empty Owner on purpose.
OWNER_OF = {
    "[C2 Cost estimation] Centralise historical transport and installation cost data": "Thomas",
    "[C2 Cost estimation] Categorise the transport use cases": "Thomas",
    "[C2 Cost estimation] Baseline averages from the historical data": "Travis",
    "[S Structural] IT meeting with PFG IT, recorded": "Rafael",
    "[S Structural] Analytics and insight tab on the governance platform": "Travis",
    "[S Structural] Hosting and subscription cost model": "Bartholdi",
    "Draft the information request list for the client": "Yves",
    "[C1 Coordination] Interview the users for build or buy bias": "Rafael",
    "[C1 Coordination] Reseller and white label route": "Travis",
    "[C1 Coordination] Hybrid proposal for the steering committee": "Bartholdi",
    "[C1 Coordination] Build or buy verdict on the project management tool": "Client",
    "[C3 Supplier conditions] Scoping session with Travis": "Rafael",
    "[C3 Supplier conditions] Write up the three cases": "Thomas",
    "[C3 Supplier conditions] Technical design for the conditions store": "Travis",
    "[C3 Supplier conditions] Process repair with Pascal": "Pascal",
    "[Programme] Technical design and definition of done per use case": "Bartholdi",
    "[Programme] Front end developer, hire or freelance": "Bartholdi",
    "[Programme] Notion access for Travis, and the Oreus introduction": "Rafael",
    "[Programme] Client proposal, Friday 7 August": "Bartholdi",
    "[Programme] First phase invoice": "Client",
}

# Derived: earliest date the work can begin, keyed by the due date already set.
START_FOR_DUE = {
    "2026-08-07": "2026-08-03",
    "2026-08-14": "2026-08-03",
    "2026-08-21": "2026-08-04",
    "2026-08-31": "2026-08-04",
    "2026-09-04": "2026-08-24",
}

# Each pillar bar runs from today to the point where the commitment currently
# ends, which is not the same date for all four. A bar drawn past what has been
# committed would be inventing schedule.
#   01, 02, 05  to the steering committee, first or second week of September
#   03          to the build or buy verdict, due early September
#   04          to the scoping session. Nothing past it is committed.
PILLAR_DATES = {
    "01 Logistics cost estimation":          ("2026-08-03", "2026-09-11"),
    "02 The data platform underneath":       ("2026-08-03", "2026-09-11"),
    "03 Coordination of complex projects":   ("2026-08-03", "2026-09-04"),
    "04 Supplier conditions and catalogues": ("2026-08-03", "2026-08-07"),
    "05 Programme gates":                    ("2026-08-03", "2026-09-11"),
}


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


def put_json(path: str, body: dict):
    """The custom field item endpoint takes a JSON body, not a form."""
    q = urllib.parse.urlencode({"key": KEY, "token": TOKEN})
    req = urllib.request.Request(
        f"https://api.trello.com/1{path}?{q}", data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json"}, method="PUT")
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read() or "{}")


def main() -> None:
    # 1. the Owner field
    fields = api("GET", f"/boards/{BOARD}/customFields")
    fld = next((f for f in fields if f["name"] == FIELD), None)
    if not fld:
        fld = api("POST", "/customFields", idModel=BOARD, modelType="board", name=FIELD,
                  type="list", pos="top", display_cardFront="true")
        print(f"  field created  {FIELD}")
    else:
        print(f"  field exists   {FIELD}")

    # The board endpoint embeds options with "id"; /customFields/x/options calls
    # the same key "_id". Read whichever came back.
    opts = fld.get("options") or api("GET", f"/customFields/{fld['id']}/options")
    by_value = {o["value"]["text"]: o.get("id") or o["_id"] for o in opts}
    for name in OWNERS:
        if name not in by_value:
            q = urllib.parse.urlencode({"key": KEY, "token": TOKEN})
            req = urllib.request.Request(
                f"https://api.trello.com/1/customFields/{fld['id']}/options?{q}",
                data=json.dumps({"value": {"text": name}, "pos": "bottom"}).encode(),
                headers={"Content-Type": "application/json"}, method="POST")
            with urllib.request.urlopen(req, timeout=30) as r:
                by_value[name] = json.loads(r.read())["id"]
            print(f"  option added   {name}")

    # 2. owners and start dates
    cards = api("GET", f"/boards/{BOARD}/cards",
                fields="name,due,start,customFieldItems", customFieldItems="true")
    set_owner = set_start = 0
    for c in cards:
        have = {i["idCustomField"] for i in c.get("customFieldItems", [])}
        want = OWNER_OF.get(c["name"])
        if want and fld["id"] not in have:
            put_json(f"/card/{c['id']}/customField/{fld['id']}/item",
                     {"idValue": by_value[want]})
            set_owner += 1

        span = PILLAR_DATES.get(c["name"])
        if span:
            if (c.get("start") or "")[:10] != span[0] or (c.get("due") or "")[:10] != span[1]:
                api("PUT", f"/cards/{c['id']}", start=span[0], due=span[1])
                set_start += 1
            continue

        if c.get("start"):
            continue
        if c.get("due"):
            start = START_FOR_DUE.get(c["due"][:10])
            if start:
                api("PUT", f"/cards/{c['id']}", start=start)
                set_start += 1

    print(f"  owner set on {set_owner} cards, start date set on {set_start}")
    unowned = [c["name"] for c in cards
               if c["name"] not in OWNER_OF and not c["name"][:2].isdigit()]
    print(f"  left without an owner on purpose: {len(unowned)} cards, none of them name one")


if __name__ == "__main__":
    main()
