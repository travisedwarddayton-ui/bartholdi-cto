/**
 * The LangGraph.
 *
 * The nodes ARE the requirements. One node per requirement in requirements.ts,
 * wired by `dependsOn`, which is runtime execution order rather than document
 * order, so the topology is the product's own sequence: boot, then the morning
 * plan, then the visit, then the follow up, then the cross cutting sizing gate.
 *
 * Each requirement node verifies its own correspondence as it executes:
 *   1  the module it names exists
 *   2  the function it names is exported by that module
 *   3  the layer that module sits in is allowed to do that kind of work
 *   4  the requirement carries evidence, or an explicit derivation
 *
 * Two nodes then run over the whole result:
 *   orphanScan   exported functions no requirement claims  -> warning
 *   gate         any unmapped or unevidenced requirement   -> fail closed
 *
 * Fail closed is the point. A requirement with no module is not a to do item at
 * the bottom of a report, it stops the graph.
 */

import { Annotation, END, START, StateGraph } from "@langchain/langgraph";
import { EXCLUDED, REQUIREMENTS, type Requirement } from "./requirements.js";
import { LAYER_RULES, MODULE_BY_ID, MODULES } from "./modules.js";

export interface TraceRow {
  order: number;
  id: string;
  phase: string;
  status: "stated" | "derived";
  evidence: string;
  module: string;
  fn: string;
  layer: string;
  test: string;
  ok: boolean;
}

export interface Finding {
  severity: "fail" | "warn";
  id: string;
  message: string;
}

const RunState = Annotation.Root({
  executed: Annotation<string[]>({
    reducer: (a, b) => a.concat(b),
    default: () => [],
  }),
  trace: Annotation<TraceRow[]>({
    reducer: (a, b) => a.concat(b),
    default: () => [],
  }),
  findings: Annotation<Finding[]>({
    reducer: (a, b) => a.concat(b),
    default: () => [],
  }),
  verdict: Annotation<string>({
    reducer: (_a, b) => b,
    default: () => "pending",
  }),
});

export type RunStateType = typeof RunState.State;

/** LangGraph node ids must be plain; requirement ids carry dots. */
export const nodeId = (id: string) => id.replace(/\./g, "_");

/**
 * The correspondence check. This is the whole point of the exercise: a
 * requirement is only satisfied when a named function on a named module in an
 * allowed layer exists to carry it, and the requirement itself is traceable to
 * a source or to a written derivation.
 */
export function checkCorrespondence(r: Requirement): Finding[] {
  const out: Finding[] = [];
  const mod = MODULE_BY_ID.get(r.module);

  if (!mod) {
    out.push({
      severity: "fail",
      id: r.id,
      message: `names module "${r.module}", which does not exist in the module map`,
    });
    return out; // nothing further is checkable
  }

  if (!(r.fn in mod.exports)) {
    out.push({
      severity: "fail",
      id: r.id,
      message: `names ${r.module}.${r.fn}, which that module does not export`,
    });
  }

  // Layer rule: only n8n may act outside the system.
  const isOutboundWork = /^(R5\.2|R7\.2|X7)$/.test(r.id) || mod.outbound === true;
  if (mod.outbound && !LAYER_RULES.outboundLayers.has(mod.layer)) {
    out.push({
      severity: "fail",
      id: r.id,
      message: `module ${r.module} is marked outbound but sits in layer "${mod.layer}", which may not act outside the system`,
    });
  }
  if (isOutboundWork && LAYER_RULES.neverOutbound.has(mod.layer) && mod.outbound) {
    out.push({
      severity: "fail",
      id: r.id,
      message: `outbound work assigned to layer "${mod.layer}", which may never hold a credential`,
    });
  }

  // Evidence rule.
  if (r.status === "stated" && r.evidence.length === 0) {
    out.push({
      severity: "fail",
      id: r.id,
      message: "is marked stated but carries no evidence key",
    });
  }
  if (r.status === "derived" && !r.derivation.trim()) {
    out.push({
      severity: "fail",
      id: r.id,
      message: "is marked derived but carries no written derivation",
    });
  }
  if (r.status === "derived" && r.evidence.length === 0) {
    out.push({
      severity: "warn",
      id: r.id,
      message:
        "is derived from no source at all, so it rests entirely on the written derivation. Confirm it with the client before it is priced",
    });
  }

  return out;
}

/** Builds the graph: one node per requirement, edges from dependsOn. */
export function buildGraph() {
  const byId = new Map(REQUIREMENTS.map((r) => [r.id, r]));
  let counter = 0;

  const g = new StateGraph(RunState);

  for (const r of REQUIREMENTS) {
    g.addNode(nodeId(r.id), async (_state: RunStateType) => {
      const findings = checkCorrespondence(r);
      const mod = MODULE_BY_ID.get(r.module);
      const row: TraceRow = {
        order: ++counter,
        id: r.id,
        phase: r.phase,
        status: r.status,
        evidence: r.evidence.length ? r.evidence.join(", ") : "derived only",
        module: r.module,
        fn: r.fn,
        layer: mod?.layer ?? "MISSING",
        test: r.test,
        ok: !findings.some((f) => f.severity === "fail"),
      };
      return { executed: [r.id], trace: [row], findings };
    });
  }

  // Edges are the execution order. The array form of addEdge is a genuine fan
  // in: the node waits for every dependency rather than firing once per
  // incoming edge, which is what keeps each requirement executing exactly once
  // even when its dependencies sit at different depths.
  for (const r of REQUIREMENTS) {
    if (r.dependsOn.length === 0) {
      g.addEdge(START, nodeId(r.id) as never);
      continue;
    }
    for (const dep of r.dependsOn) {
      if (!byId.has(dep)) {
        throw new Error(`${r.id} depends on ${dep}, which is not a requirement`);
      }
    }
    g.addEdge(r.dependsOn.map(nodeId) as never, nodeId(r.id) as never);
  }

  // Terminals feed the scan.
  const hasDependents = new Set(REQUIREMENTS.flatMap((r) => r.dependsOn));
  const terminals = REQUIREMENTS.filter((r) => !hasDependents.has(r.id));

  g.addNode("orphanScan", async (state: RunStateType) => {
    const claimed = new Set(REQUIREMENTS.map((r) => `${r.module}.${r.fn}`));
    const findings: Finding[] = [];
    for (const m of MODULES) {
      for (const fn of Object.keys(m.exports)) {
        if (fn === fn.toUpperCase()) continue; // named constants, not functions
        if (!claimed.has(`${m.id}.${fn}`)) {
          findings.push({
            severity: "warn",
            id: `${m.id}.${fn}`,
            message:
              "is exported but no requirement claims it. Either it is an internal helper, or it is scope nobody asked for",
          });
        }
      }
    }
    // Excluded scope must not be served by any claimed module.
    for (const ex of EXCLUDED) {
      const offenders = REQUIREMENTS.filter((r) => r.module.includes(ex.area));
      for (const o of offenders) {
        findings.push({
          severity: "fail",
          id: o.id,
          message: `is served by a module in excluded area "${ex.area}" (${ex.evidence})`,
        });
      }
    }
    return { findings };
  });

  g.addEdge(terminals.map((t) => nodeId(t.id)) as never, "orphanScan" as never);

  g.addNode("gate", async (state: RunStateType) => {
    const fails = state.findings.filter((f) => f.severity === "fail");
    const covered = new Set(state.executed);
    const missed = REQUIREMENTS.filter((r) => !covered.has(r.id)).map((r) => r.id);
    const verdict =
      fails.length === 0 && missed.length === 0
        ? "PASS"
        : `FAIL: ${fails.length} correspondence failure(s), ${missed.length} requirement(s) never executed`;
    return { verdict };
  });

  g.addEdge("orphanScan" as never, "gate" as never);
  g.addEdge("gate" as never, END);

  return g.compile();
}

/** Graphviz of the same topology, so the order of execution is reviewable. */
export function toDot(): string {
  const lines = [
    "digraph beta_v1_requirements {",
    "  rankdir=TB; node [shape=box, style=rounded, fontname=Helvetica, fontsize=9];",
  ];
  const colour: Record<string, string> = {
    boot: "#6b7280",
    morning: "#2f6b4f",
    visit: "#8a6234",
    followup: "#16233f",
    cross: "#8a6a2f",
  };
  for (const r of REQUIREMENTS) {
    const label = `${r.id}\\n${r.module}.${r.fn}`;
    lines.push(
      `  "${r.id}" [label="${label}", color="${colour[r.phase]}", fontcolor="${colour[r.phase]}"];`,
    );
  }
  for (const r of REQUIREMENTS) {
    for (const d of r.dependsOn) lines.push(`  "${d}" -> "${r.id}";`);
  }
  lines.push("}");
  return lines.join("\n");
}
