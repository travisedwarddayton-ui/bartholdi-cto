# Beta V1 requirement tree

A LangGraph whose **nodes are the software requirements**, decomposed into a
**tree** that reaches down to one implementable function per leaf, executed in
the product's **runtime order**, and gated on **100 percent coherence** between
every node and the function that implements it.

```bash
npm install
npm run gate          # typecheck, then the graph; this is the CI command
npm run verify        # tree in execution order, findings, coherence, assertions
npm run dot > t.dot   # graphviz: tree edges solid, execution edges dashed
```

Current state: **PASS, coherence 100.0 percent, assertions 89 of 89 at 100.0
percent.** 84 nodes, 4 levels, 36 parents each with children, 48 leaves each
resolving to a real callable function, 47 of 47 exports claimed, 48 of 48 leaves
carrying a quality gate, typecheck clean, exit code 0.

## Two relations, deliberately not the same relation

| Relation | Field | Meaning |
| --- | --- | --- |
| Decomposition | `parent` | A node with sub functions **is** a parent node. Depth continues until a node names exactly one implementable function. That is the tree. |
| Execution | `dependsOn` | What must have run first at runtime inside the product. That is the DAG. |

The graph is built from both. Children roll up into their parent, so a parent is
coherent only if every descendant is; and a dependency releases the children of
whatever depends on it, so the traversal order is the representative's own day.
The root `V1` cannot report coherent unless all 48 leaves did.

```
V1
├── P.boot      identity, adapters, data in memory
├── P.morning   cadence, route, injection, calendar, offline cache
├── P.visit     capture, turn machine, transcript, note, grounding, draft
├── P.followup  memo, orders, email, task, appointment, fallback, audit
└── P.cross     language, onboarding, sizing
```

## What coherence means here

A run is coherent when all seven hold, and the gate fails closed otherwise:

1. Every leaf names a module that exists and a function that module exports.
2. **Every leaf resolves through the implementation registry to a callable
   function.** Correspondence is a property of the code, not a claim in a table.
3. **Every leaf has a quality gate, and every assertion in it passes.** A leaf
   with no assertion fails: a new requirement cannot be added without stating how
   you would know it works.
4. Every parent has at least one child, and names no function itself.
5. Every export in the module map is claimed by at least one leaf.
6. Every node carries an evidence key, or a written derivation in its place.
7. The layer that owns a function is allowed to do that work. Only `n8n` may act
   outside the system; `pwa`, `graph` and `adapter` may never hold a credential.

## The quality gates

`src/gates.ts` holds 89 assertions across the 48 leaves. Each one **calls the
function** the node names and checks the behaviour its requirement asks for, and
each names the clause it is checking, so a red assertion points at a source line
rather than at a stack trace. The gate runs *inside* the graph node, not beside
it, so a parent rolls up the conjunction of its children and the root cannot
report coherent unless all 89 passed.

`src/impl/` holds what the assertions call. Two kinds, marked per module:

**Real.** Deterministic logic that needs no client data access and is the actual
phase zero deliverable: cadence debt and ranking, exact Held Karp tour ordering,
slack, prospect ranking and injection reasons, the deterministic plan key, the
five state turn machine, French date inference, the copy rule, note extraction in
the locked field order, grounding verification, approval binding. These are
implementations, not stubs. The Held Karp gate proves exactness by checking no
permutation beats the returned tour.

**Contract.** Boundaries we do not own yet: Microsoft Graph, ProClient, the
catalogue, OSRM, n8n. These enforce the invariant the requirement cares about and
return a shaped result. The invariants that are asserted rather than promised:

| Assertion | Clause |
| --- | --- |
| A draft can never report itself sent | S6.2.2, S11.6 |
| `Mail.Send` is refused at the token exchange | design section 10 |
| A write against ProClient throws in phase one | S12.4 |
| n8n refuses a payload with no approval id | S11.6 |
| An approval bound to one payload will not execute a tampered one | S11.6 |
| An unknown product reference resolves to null, never to a guess | S11.6 |
| An unrecognised French date expression throws rather than guessing | S11.6 |
| A price, a stock claim or a delivery promise is refused | S4.4 |
| A reordered note is refused at the persistence boundary | S6.2.1 |
| A replayed offline capture is a no operation | idempotency rule 1 |
| A harness sized to the acceptance bar alone is not proof | scalability rule 2 |

## Evidence keys

| Key | Source | Authority |
| --- | --- | --- |
| `E1`..`E4` | Rafael Zamora Riesco, email of 5 Aug 2026 16:13 CEST | **Scope. Supersedes everything.** |
| `S n.n` | Complete project specification v2.0 of 3 Aug 2026 | Behaviour, data, constraints |
| `T:line` | Call transcript of 5 Aug 2026 13:16 to 13:29 CEST | Intent only, superseded by E |

77 of 84 nodes carry a source key. The other 7 carry a written derivation and are
reported as warnings every run, because a requirement that rests only on my
reasoning is a question for the client rather than a settled fact:

| Node | Function | Why it exists with no source |
| --- | --- | --- |
| `X1.b` | `bff/auth.onBehalfOf` | Delegated Graph calls need a downstream token |
| `R2.2` | `adapters/osrm.durationMatrix` | An optimised order is not computable without a matrix |
| `R2.3` | `planner/assemble.computeSlack` | Injection needs slack; slack needs a day budget nobody stated |
| `R2.4` | `bff/plan.generatePlan` | Something has to own generating and storing the plan |
| `R3.6` | `pwa/plan.renderDay` | A reason computed and never rendered does not satisfy S6.1.4 |
| `X4.b` | `pwa/offline.enqueue` | The drain has nothing to drain unless captures are queued |
| `R7.3` | `n8n/service-memo.execute` | The memo is the one V1 path where the system acts outbound |

## What reaching 100 percent changed in the design

Driving the unclaimed exports to zero forced two real decisions rather than two
bookkeeping edits.

**`n8n/send-approved-email` was deleted from the module map.** No leaf could claim
it, because nothing in the written scope asks the *system* to send the recap
email. S6.1.5 puts the send with the representative in the evening ritual.
Keeping an unused outbound workflow would have widened the credential surface for
no requirement. V1 needs outbound capability for the customer service memo only,
which is a smaller build and a shorter security conversation with the IT director.

**Four helpers became requirements with their own evidence.** `onBehalfOf`,
`renderDay`, `enqueue` and `generatePlan` were sitting in the module map unclaimed.
Each is now a leaf with a written derivation, which means each is now visible in
the estimate instead of hiding inside somebody's day rate.

## Files

| File | What it holds |
| --- | --- |
| `src/tree.ts` | The tree: nodes, parents, execution dependencies, evidence |
| `src/modules.ts` | The Node and React module map, layers, paths, exported signatures |
| `src/impl/index.ts` | Reference implementations and contract doubles, plus the registry the graph resolves through |
| `src/gates.ts` | 89 assertions, one gate per leaf, each naming its clause |
| `src/graph.ts` | Graph construction from both relations, the checks, the gate |
| `src/index.ts` | Runner: tree render, findings, coherence, assertions, exit code |

Changing a requirement means changing `tree.ts`, and the run tells you
immediately whether the implementation still satisfies it.
