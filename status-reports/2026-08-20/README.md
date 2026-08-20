# CTO portfolio status pack, 20 August 2026

74 one-page project status reports plus a one-page index, ordered alphabetically.
Every page carries status, latest update, deliverables, timeline, revenue and
commercials, risks, next actions and the evidence each claim rests on.

## Files

- `00_Portfolio_Index.pdf` — all 74 projects on one page: name, status, commercial line.
- `01_*.pdf` … `74_*.pdf` — one A4 page per project, alphabetical.
- `ALL_Project_Status_Reports.pdf` — index plus all 74 pages, 75 pages total.
- `src/projects.py` — the data. One dict per project, every field sourced.
- `src/render.py` — the renderer. Auto-fits type size (10.4pt down to 6.4pt) so
  each project fits exactly one page, then merges.

Rebuild: `cd src && python3 render.py`. It clears stale numbered PDFs first, so a
project added or removed does not leave an orphan behind.

## Where the facts came from

Nothing here was written from memory. Each page was built from primary state on
this box, read on 20 August 2026:

- `git log`, branch, commit count, working-tree cleanliness and remote for every repository.
- `systemctl` for running units, and each unit's own `ExecStart`/`WorkingDirectory`
  to attribute a service to the right project. That sweep is what caught two
  misattributions and one missed project (see below).
- `docker ps` for the ~30 running containers and their published ports.
- `crontab -l` for the scheduled work, including which lines are armed and which
  are commented out with a pause or takedown marker.
- `ss -ltn` for listening ports, `df` for the volume, `nvidia-smi` for the card.
- Row counts read directly from the lakehouse tenants.
- Signed and issued documents in this repository: the mission letter, the invoice,
  the client proposals.

## What the sweep corrected

Three findings that a memory-based report would have got wrong:

1. **Barcelona real estate was reported as paused. It is not.** `bri-webapp.service`
   pointed at `~/reversing/bri`, a 53-commit repository on `main`, clean, serving
   publicly at `bri.realtimedata.ai`. Only the listing scrape stopped. A prospect
   who has never been quoted has a live application running for them.
2. **`whisper-transcribe.service` is not Live Transcribe.** Its unit file describes a
   CAO voice-note transcriber under the client platform. Corrected on both pages.
3. **Beta moved under the report.** The state file said the gate was red; a direct
   check found three commits from earlier the same day, all 16 gates passing, and
   two new warnings worth more than the old one: the live container runs a stale
   image whose reasoning path returned nothing, and the final proposal exists only
   in Drive and lapses around 6 September.

## What is deliberately not in here

- **Private legal and family matters.** Not Bartholdi Labs work and not stakeholder
  material. Excluded on purpose, not overlooked.
- **Third-party checkouts** kept for reference rather than built here: the game
  engine clone, the upstream agent framework clone, the diffusion UI, the talking-head
  research checkout, the decision-record and twelve-factor corpora.
- **Scratch directories** with no stated purpose or owner: model weight caches,
  fixture folders, the parked directory, virtual environments.

Everything else on this machine with a stated purpose has a page.

## The five things a stakeholder should read first

1. **Winin Deposit Automation** is armed for automatic posting 24 hours a day while
   its execution path is down. The monitor read DEGRADED at 16:40 on 20 August.
2. **Invoice 2026-001**, EUR 6,000, sent 14 August, unpaid, payer has slipped twice.
   It is the largest single commercial risk in the pack.
3. **Beta pricing does not reconcile.** The client sees EUR 28k to 34k; the package
   table totals 163 to 240 person days; the pricing grid is anchored to 121 to 178.
   The IT meeting is 27 or 28 August.
4. **Sending is blocked and it suppresses three loaded campaigns.** 55 verified
   institutions, 50 grounded dealer proposals, a warm Barcelona lead. Unblocking
   the send domain is the cheapest revenue action available.
5. **The volume is at 86 percent** and roughly 130 GB of it is uncommitted
   generative-video material. One machine and one card sit under every live client
   system in this pack.
