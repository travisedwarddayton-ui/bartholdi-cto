/**
 * Runner. Invokes the graph and prints the traceability matrix in execution
 * order, then the findings, then the verdict. Exit code is non zero on a fail
 * so this can sit in a pipeline as a gate rather than as a report nobody reads.
 */

import { buildGraph, toDot, type Finding, type TraceRow } from "./graph.js";
import { REQUIREMENTS } from "./requirements.js";
import { MODULES } from "./modules.js";

const pad = (s: string, n: number) => (s.length > n ? s.slice(0, n - 1) + "…" : s.padEnd(n));

async function main() {
  if (process.argv.includes("--dot")) {
    console.log(toDot());
    return;
  }

  const app = buildGraph();
  // One superstep per dependency level plus the two scan nodes. The chain is
  // deliberately deep: it is the product's own execution order, not a fan out.
  const result = await app.invoke({}, { recursionLimit: REQUIREMENTS.length + 10 });

  const trace = (result.trace as TraceRow[]).sort((a, b) => a.order - b.order);
  const findings = result.findings as Finding[];

  console.log("\nBETA V1 REQUIREMENTS GRAPH, EXECUTION ORDER");
  console.log("=".repeat(118));
  console.log(
    pad("#", 4) + pad("ID", 8) + pad("PHASE", 10) + pad("STATUS", 9) +
    pad("EVIDENCE", 16) + pad("MODULE.FUNCTION", 44) + pad("LAYER", 9) + pad("TEST", 14) + "OK",
  );
  console.log("-".repeat(118));
  let phase = "";
  for (const t of trace) {
    if (t.phase !== phase) {
      phase = t.phase;
      console.log(`  ── ${phase} ${"─".repeat(100 - phase.length)}`);
    }
    console.log(
      pad(String(t.order), 4) + pad(t.id, 8) + pad(t.phase, 10) + pad(t.status, 9) +
      pad(t.evidence, 16) + pad(`${t.module}.${t.fn}`, 44) + pad(t.layer, 9) +
      pad(t.test, 14) + (t.ok ? "yes" : "NO"),
    );
  }

  const fails = findings.filter((f) => f.severity === "fail");
  const warns = findings.filter((f) => f.severity === "warn");

  console.log("\nFINDINGS");
  console.log("=".repeat(118));
  if (!fails.length && !warns.length) console.log("  none");
  for (const f of fails) console.log(`  FAIL  ${pad(f.id, 26)} ${f.message}`);
  for (const f of warns) console.log(`  warn  ${pad(f.id, 26)} ${f.message}`);

  const stated = REQUIREMENTS.filter((r) => r.status === "stated").length;
  const derived = REQUIREMENTS.length - stated;
  const claimedFns = new Set(REQUIREMENTS.map((r) => `${r.module}.${r.fn}`)).size;
  const totalFns = MODULES.reduce(
    (n, m) => n + Object.keys(m.exports).filter((k) => k !== k.toUpperCase()).length,
    0,
  );

  console.log("\nCOVERAGE");
  console.log("=".repeat(118));
  console.log(`  requirements executed      ${trace.length} of ${REQUIREMENTS.length}`);
  console.log(`  stated in a source         ${stated}`);
  console.log(`  derived, derivation shown  ${derived}`);
  console.log(`  modules in the map         ${MODULES.length}`);
  console.log(`  functions claimed          ${claimedFns} of ${totalFns} exported`);
  console.log(`  test classes referenced    ${new Set(REQUIREMENTS.map((r) => r.test)).size}`);

  console.log(`\nVERDICT  ${result.verdict}\n`);
  if (String(result.verdict).startsWith("FAIL")) process.exitCode = 1;
}

main().catch((e) => {
  console.error(e);
  process.exitCode = 1;
});
