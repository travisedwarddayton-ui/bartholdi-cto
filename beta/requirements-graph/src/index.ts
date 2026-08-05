/**
 * Runner. Invokes the graph, prints the tree in execution order with the
 * implementation target beside every node, then the findings, the coherence
 * arithmetic, and the verdict. Exit code is non zero on a fail, so this sits in
 * a pipeline as a gate rather than in a folder as a report.
 */

import { buildGraph, toDot, type Finding, type TraceRow } from "./graph.js";
import { NODES, childrenOf, isLeaf } from "./tree.js";
import { GATES, assertionCount } from "./gates.js";
import { MODULES } from "./modules.js";

const pad = (s: string, n: number) => (s.length > n ? s.slice(0, n - 1) + "…" : s.padEnd(n));

async function main() {
  if (process.argv.includes("--dot")) {
    console.log(toDot());
    return;
  }

  const app = buildGraph();
  const result = await app.invoke({}, { recursionLimit: NODES.length + 20 });

  const trace = (result.trace as TraceRow[]).sort((a, b) => a.order - b.order);
  const findings = result.findings as Finding[];

  console.log("\nBETA V1 REQUIREMENT TREE, EXECUTION ORDER");
  console.log("=".repeat(132));
  console.log(
    pad("#", 4) + pad("NODE", 46) + pad("KIND", 12) + pad("EVIDENCE", 17) +
    pad("IMPLEMENTED BY", 40) + pad("TEST", 13) + pad("GATE", 9) + "OK",
  );
  console.log("-".repeat(132));
  for (const t of trace) {
    const indent = "  ".repeat(t.depth);
    console.log(
      pad(String(t.order), 4) + pad(indent + t.id, 46) + pad(t.kind, 12) +
      pad(t.evidence, 17) + pad(t.target, 40) + pad(t.test, 13) +
      pad(t.assertions ? `${t.passed}/${t.assertions}` : "", 9) +
      (t.coherent ? "yes" : "NO"),
    );
  }

  const fails = findings.filter((f) => f.severity === "fail");
  const warns = findings.filter((f) => f.severity === "warn");

  console.log("\nFINDINGS");
  console.log("=".repeat(132));
  if (!fails.length && !warns.length) console.log("  none");
  for (const f of fails) console.log(`  FAIL  ${pad(f.id, 30)} ${f.message}`);
  for (const f of warns) console.log(`  warn  ${pad(f.id, 30)} ${f.message}`);

  const leaves = NODES.filter(isLeaf);
  const parents = NODES.filter((n) => !isLeaf(n));
  const claimed = new Set(leaves.map((l) => `${l.module}.${l.fn}`));
  const exportedFns = MODULES.flatMap((m) =>
    Object.keys(m.exports).filter((k) => k !== k.toUpperCase()).map((k) => `${m.id}.${k}`),
  );
  const unclaimed = exportedFns.filter((e) => !claimed.has(e));
  const maxDepth = Math.max(...trace.map((t) => t.depth));
  const withEvidence = NODES.filter((n) => n.evidence.length > 0).length;

  console.log("\nCOHERENCE");
  console.log("=".repeat(132));
  console.log(`  nodes executed              ${trace.length} of ${NODES.length}`);
  console.log(`  tree depth                  ${maxDepth + 1} levels (root, phase, requirement, function)`);
  console.log(`  parent nodes                ${parents.length}`);
  console.log(`  leaf nodes, one function    ${leaves.length}`);
  console.log(`  parents with children       ${parents.filter((p) => childrenOf(p.id).length > 0).length} of ${parents.length}`);
  console.log(`  leaves resolving to code    ${leaves.length - fails.filter((f) => leaves.some((l) => l.id === f.id)).length} of ${leaves.length}`);
  console.log(`  exports claimed by a leaf   ${exportedFns.length - unclaimed.length} of ${exportedFns.length}`);
  console.log(`  nodes with a source key     ${withEvidence} of ${NODES.length}, remainder carry a written derivation`);
  const leafRows = trace.filter((t) => t.kind === "function");
  const totalA = leafRows.reduce((n, r) => n + r.assertions, 0);
  const passA = leafRows.reduce((n, r) => n + r.passed, 0);
  const gated = leafRows.filter((r) => r.assertions > 0).length;
  console.log(
    `  node to function coherence  ${(((exportedFns.length - unclaimed.length) / exportedFns.length) * 100).toFixed(1)} percent`,
  );

  console.log("\nQUALITY GATES");
  console.log("=".repeat(132));
  console.log(`  leaves with a gate          ${gated} of ${leaves.length}`);
  console.log(`  assertions declared         ${assertionCount()}`);
  console.log(`  assertions executed         ${totalA}`);
  console.log(`  assertions passed           ${passA}`);
  console.log(`  assertion success           ${totalA ? ((passA / totalA) * 100).toFixed(1) : "0.0"} percent`);
  const perNode = leafRows.map((r) => r.assertions);
  console.log(`  assertions per leaf         min ${Math.min(...perNode)}, max ${Math.max(...perNode)}`);

  console.log(`\nVERDICT  ${result.verdict}\n`);
  if (String(result.verdict).startsWith("FAIL")) process.exitCode = 1;
}

main().catch((e) => {
  console.error(e);
  process.exitCode = 1;
});
