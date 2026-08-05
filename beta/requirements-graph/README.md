# Beta V1 requirements graph

A LangGraph whose **nodes are the software requirements**, wired in **order of
execution**, that verifies every requirement corresponds to a module and a
function, and fails closed when one does not.

```bash
npm install
npm run verify        # traceability matrix, findings, verdict; exit 1 on FAIL
npm run dot > g.dot   # graphviz of the same topology
```

## Why a graph and not a spreadsheet

A traceability matrix in a spreadsheet is a snapshot that rots the moment
somebody renames a function. This is executable: the topology *is* the product's
runtime order, so reading the graph tells you what has to work before what, and
running it tells you whether the code map still matches the requirement baseline.
It exits non zero, so it belongs in the pipeline rather than in a folder.

## The logical process it encodes

1. **Ground each requirement in a source.** Every entry in `src/requirements.ts`
   carries an evidence key. `stated` means it appears in a source in substance.
   `derived` means it does not, and the written derivation is mandatory. The
   TypeScript union makes a requirement with neither unconstructable.
2. **Order by execution, not by document.** `dependsOn` is what must have run
   first at runtime. The result is the representative's own day: boot, morning
   plan, visit, follow up, then the cross cutting sizing gate.
3. **Bind each requirement to exactly one function.** `module` plus `fn`, checked
   against `src/modules.ts`, which also records the path so a reviewer can go and
   look.
4. **Check the credential boundary as data.** Each module declares a `layer`. Only
   `n8n` may act outside the system; `pwa`, `graph` and `adapter` may never hold a
   credential. The rule is enforced in `checkCorrespondence`, not in a comment.
5. **Scan for orphans.** Exported functions no requirement claims are surfaced as
   warnings: either an internal helper, or scope nobody asked for.
6. **Fail closed at the gate.** Any unmapped requirement, any missing function,
   any requirement that never executed, and the run fails.

## Evidence keys

| Key | Source | Authority |
| --- | --- | --- |
| `E1`..`E4` | Rafael Zamora Riesco, email of 5 Aug 2026 16:13 CEST, numbered sections | **Scope. Supersedes everything.** |
| `S n.n` | Complete project specification v2.0 of 3 Aug 2026 | Behaviour, data, constraints |
| `T:line` | Call transcript of 5 Aug 2026 13:16 to 13:29 CEST | Intent only, superseded by E |

## Current state

43 requirements, 33 stated and 10 derived, across 29 modules and 42 claimed
functions. Verdict PASS. Six warnings stand, each of which is a question for the
client rather than a defect:

- **R2.2 and R2.3 rest on derivation alone.** No source states a travel duration
  matrix or a working day in minutes, yet neither route optimisation nor prospect
  injection is computable without them. Confirm before pricing.
- **The two n8n `execute` workflows are unclaimed.** That is the tool telling us
  something real: nothing in the written scope asks the system to *send* the recap
  email. The representative sends it from their own mailbox in the evening ritual.
  If that holds, version one needs outbound capability for the customer service
  memo only, which shrinks both the build and the security surface.
- **`renderDay`, `enqueue`, `onBehalfOf` and `generatePlan`** are internal helpers
  reached through a claimed function. Left visible on purpose: the scan should
  make you justify them rather than assume them.

## Files

| File | What it holds |
| --- | --- |
| `src/requirements.ts` | The evidence keyed baseline and the execution dependencies |
| `src/modules.ts` | The Node and React module map, layers, paths, exported signatures |
| `src/graph.ts` | Graph construction, the correspondence check, orphan scan, gate |
| `src/index.ts` | Runner: matrix, findings, coverage, verdict, exit code |

Changing a requirement means changing `requirements.ts`, and the graph will tell
you immediately whether the code map still satisfies it. That is the whole idea.
