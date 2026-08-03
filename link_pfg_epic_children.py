#!/usr/bin/env python3
"""Make each pillar card show its own stories.

Trello has no parent and child relationship at any tier, so an epic card cannot
contain anything. What it can do is carry linked card attachments, which render
on the card back as live previews showing each child's board, list and status.
That is the closest Trello gets to an epic with visible children, and unlike a
checklist it does not duplicate anything: the preview updates itself when the
child card moves.

Children are resolved by label, which is the pillar taxonomy, so this stays
correct as cards are added. Ordering follows the board, left list first, so the
attachments read as a queue rather than an unordered pile.

Idempotent. Attachments are matched by URL, so a re-run adds nothing.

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

PILLAR_CARD = {
    "C2 Cost estimation":     "01 Logistics cost estimation",
    "S Structural":           "02 The data platform underneath",
    "C1 Coordination":        "03 Coordination of complex projects",
    "C3 Supplier conditions": "04 Supplier conditions and catalogues",
    "Programme":              "05 Programme gates",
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


def main() -> None:
    lists = api("GET", f"/boards/{BOARD}/lists")
    order = {l["id"]: i for i, l in enumerate(lists)}
    cards = api("GET", f"/boards/{BOARD}/cards", fields="name,idList,labels,shortUrl,shortLink")
    by_name = {c["name"]: c for c in cards}

    for label, parent_name in PILLAR_CARD.items():
        parent = by_name.get(parent_name)
        if not parent:
            print(f"  missing pillar card: {parent_name}")
            continue

        children = sorted(
            (c for c in cards
             if c["name"] != parent_name
             and any(l["name"] == label for l in c["labels"])),
            key=lambda c: (order.get(c["idList"], 99), c["name"]))

        have = {a["url"] for a in api("GET", f"/cards/{parent['id']}/attachments",
                                      fields="url")}
        added = 0
        for ch in children:
            if ch["shortUrl"] in have:
                continue
            api("POST", f"/cards/{parent['id']}/attachments", url=ch["shortUrl"])
            added += 1
        print(f"  {parent_name}: {len(children)} stories, {added} newly linked")


if __name__ == "__main__":
    main()
