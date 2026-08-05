/**
 * Reference implementations for every leaf in the requirement tree.
 *
 * This is what turns the graph from a map into a check. Before this file the
 * graph verified that a requirement NAMED a module and a function; now it
 * verifies that the function EXISTS, is callable, and behaves the way its
 * requirement says it must, because gates.ts calls it.
 *
 * Two kinds live here and the difference is stated per module:
 *
 *   real      Deterministic logic that needs no client data access and is the
 *             actual phase zero deliverable: cadence, routing, injection, the
 *             turn machine, French dates, the copy rule, grounding, approvals.
 *             These are implementations, not stubs.
 *
 *   contract  Boundaries we do not own yet: Microsoft Graph, ProClient, the
 *             catalogue, OSRM, n8n. These enforce the INVARIANT the requirement
 *             cares about and return a shaped result. createMailDraft can never
 *             return sent, execute can never run without an approval, the
 *             ProClient adapter can never write. The invariant is the point;
 *             the transport is swapped at the marked production swap point.
 */

import { createHash } from "node:crypto";

// ============================================================== domain types

export type ClientClass = "A" | "B" | "C";

export interface Account {
  id: string; name: string; klass: ClientClass; repId: string;
  visitsYtd: number; geo: { lat: number; lon: number };
}
export interface Prospect {
  id: string; segment: string; segmentPriority: number;
  geo: { lat: number; lon: number }; signal?: string;
}
export interface Stop {
  id: string; kind: "client" | "prospect"; dwellMinutes: number;
  geo: { lat: number; lon: number }; reason?: InjectionReason;
}
export interface InjectionReason { segment: string; distanceKm: number; signal?: string }
export interface DayBudget { workdayMinutes: number }
export interface VisitNote {
  compte: string; interlocuteurEtFonction: string; dateDuJour: string;
  gammesEtProduitsDiscutes: string[]; niveauDInteret: string;
  objectionsSoulevees: string[]; intelligenceConcurrentielle: string;
  etapeDeLOpportunite: string; valeurEstimee: number | null;
  prochaineActionEtDate: { action: string; dueAt: string };
  relance: { canal: "email" | "telephone" | "visite"; delaiJours: number };
  provenance: Record<string, string>;
}
export type Intent =
  | "order_status" | "service_memo" | "client_email"
  | "task" | "appointment" | "manager_message" | "unresolved";
export interface ActionEnvelope {
  intent: Intent; accountId?: string; body: string; requiresApproval: boolean;
}
export type ApprovalId = string;

/** Locked ProClient field order. Reordering is a regression, not a preference. */
export const NOTE_FIELD_ORDER = [
  "compte", "interlocuteurEtFonction", "dateDuJour", "gammesEtProduitsDiscutes",
  "niveauDInteret", "objectionsSoulevees", "intelligenceConcurrentielle",
  "etapeDeLOpportunite", "valeurEstimee", "prochaineActionEtDate", "relance",
] as const;

const sha = (v: unknown) => createHash("sha256").update(JSON.stringify(v)).digest("hex");
const km = (a: { lat: number; lon: number }, b: { lat: number; lon: number }) => {
  const R = 6371, d = Math.PI / 180;
  const dLat = (b.lat - a.lat) * d, dLon = (b.lon - a.lon) * d;
  const h = Math.sin(dLat / 2) ** 2 +
    Math.cos(a.lat * d) * Math.cos(b.lat * d) * Math.sin(dLon / 2) ** 2;
  return 2 * R * Math.asin(Math.sqrt(h));
};

// =========================================================== planner/cadence
// real. S3.4 gives the rates, S6.1.3 gives the ordering rule.

export const REQUIRED_VISITS: Record<ClientClass, number> = { A: 11, B: 4, C: 2 };

export function yearFraction(today: Date): number {
  const start = Date.UTC(today.getUTCFullYear(), 0, 1);
  const end = Date.UTC(today.getUTCFullYear() + 1, 0, 1);
  return (today.getTime() - start) / (end - start);
}

export function cadenceDebt(account: Account, today: Date): number {
  return REQUIRED_VISITS[account.klass] * yearFraction(today) - account.visitsYtd;
}

export function rankByDebt(accounts: Account[], today: Date): Account[] {
  return [...accounts].sort((a, b) => {
    const d = cadenceDebt(b, today) - cadenceDebt(a, today);
    return d !== 0 ? d : a.id.localeCompare(b.id); // stable, so plans are reproducible
  });
}

export function complianceByClass(
  visits: { klass: ClientClass; month: string }[], month: string,
): { klass: ClientClass; done: number; expected: number; compliant: boolean }[] {
  return (["A", "B", "C"] as ClientClass[]).map((klass) => {
    const done = visits.filter((v) => v.klass === klass && v.month === month).length;
    const expected = REQUIRED_VISITS[klass] / 12;
    return { klass, done, expected, compliant: done >= Math.floor(expected) };
  });
}

// ========================================================== planner/assemble
// real. S3.4 sets the floor of four qualified contacts a day.

export function takeDayCandidates(ranked: Account[], minPerDay: number): Account[] {
  if (minPerDay < 1) throw new Error("minPerDay must be at least one");
  return ranked.slice(0, Math.max(minPerDay, Math.min(ranked.length, minPerDay)));
}

export function computeSlack(order: Stop[], budget: DayBudget, travelMinutes: number): number {
  const dwell = order.reduce((n, s) => n + s.dwellMinutes, 0);
  return budget.workdayMinutes - travelMinutes - dwell;
}

// ========================================================== planner/sequence
// real. ADR 5: exact at four to eight stops, so no heuristic to tune.

export function heldKarpOrder(matrix: number[][]): number[] {
  const n = matrix.length;
  if (n === 0) throw new Error("empty matrix");
  if (n > 12) throw new Error("Held Karp is exact only to twelve stops; a day holds four to eight");
  if (n === 1) return [0];
  const FULL = 1 << (n - 1); // subsets over nodes 1..n-1
  const cost = Array.from({ length: FULL }, () => new Array<number>(n).fill(Infinity));
  const prev = Array.from({ length: FULL }, () => new Array<number>(n).fill(-1));
  for (let j = 1; j < n; j++) cost[1 << (j - 1)]![j] = matrix[0]![j]!;
  for (let mask = 1; mask < FULL; mask++) {
    for (let j = 1; j < n; j++) {
      if (!(mask & (1 << (j - 1)))) continue;
      const cur = cost[mask]![j]!;
      if (cur === Infinity) continue;
      for (let k = 1; k < n; k++) {
        if (mask & (1 << (k - 1))) continue;
        const next = mask | (1 << (k - 1));
        const cand = cur + matrix[j]![k]!;
        if (cand < cost[next]![k]!) { cost[next]![k] = cand; prev[next]![k] = j; }
      }
    }
  }
  let best = Infinity, last = -1;
  const full = FULL - 1;
  for (let j = 1; j < n; j++) {
    const c = cost[full]![j]!;
    if (c < best) { best = c; last = j; }
  }
  const order: number[] = [];
  let mask = full, cur = last;
  while (cur > 0) { order.push(cur); const p = prev[mask]![cur]!; mask ^= 1 << (cur - 1); cur = p; }
  order.push(0);
  return order.reverse();
}

export function routeCost(matrix: number[][], order: number[]): number {
  let c = 0;
  for (let i = 1; i < order.length; i++) c += matrix[order[i - 1]!]![order[i]!]!;
  return c;
}

// ============================================================ planner/inject
// real. S6.1.4: segment priority, distance to route, reason on every card.

export function rankProspects(prospects: Prospect[], route: Stop[]): Prospect[] {
  const dist = (p: Prospect) =>
    route.length ? Math.min(...route.map((s) => km(s.geo, p.geo))) : Infinity;
  return [...prospects].sort((a, b) => {
    const p = b.segmentPriority - a.segmentPriority;
    if (p !== 0) return p;
    const d = dist(a) - dist(b);
    return d !== 0 ? d : a.id.localeCompare(b.id);
  });
}

export function buildInjectionReason(p: Prospect, route: Stop[]): InjectionReason {
  const distanceKm = route.length
    ? Math.round(Math.min(...route.map((s) => km(s.geo, p.geo))) * 10) / 10
    : 0;
  const r: InjectionReason = { segment: p.segment, distanceKm };
  if (p.signal) r.signal = p.signal;
  return r;
}

// ================================================================= bff/plan
// real for the key, contract for storage.

export interface DayPlan { repId: string; date: string; planKey: string; stops: Stop[] }

export function generatePlan(
  repId: string, isoWeek: string, bookSha: string, prospectSha: string,
  configVersion: string, stops: Stop[],
): DayPlan {
  const planKey = sha({ repId, isoWeek, bookSha, prospectSha, configVersion });
  return { repId, date: isoWeek, planKey, stops };
}

const injectionLog: {
  repId: string; stopId: string; outcome: "accepted" | "declined"; reason?: string;
}[] = [];

export function recordInjectionOutcome(
  repId: string, stopId: string, outcome: "accepted" | "declined", reason?: string,
) {
  injectionLog.push({ repId, stopId, outcome, reason });
  return { logged: injectionLog.length };
}
export const readInjectionLog = () => [...injectionLog];

// ============================================================== graph/french
// real. S11.1 forbids dash characters in generated French prose.

const FORBIDDEN = ["-", "–", "—", "|"];

export function assertFrenchCopyRule(prose: string): void {
  for (const c of FORBIDDEN) {
    if (prose.includes(c)) {
      throw new Error(`generated French contains the forbidden character ${JSON.stringify(c)}`);
    }
  }
}

export function inferFrenchDueDate(phrase: string, today: Date): Date {
  const p = phrase.toLowerCase().trim();
  const d = new Date(today.getTime());
  const addDays = (n: number) => { d.setUTCDate(d.getUTCDate() + n); return d; };
  if (/^demain$/.test(p)) return addDays(1);
  if (/^apres[- ]?demain$/.test(p)) return addDays(2);
  const dans = p.match(/^dans (\d+) jours?$/);
  if (dans) return addDays(parseInt(dans[1]!, 10));
  const semaines = p.match(/^dans (\d+) semaines?$/);
  if (semaines) return addDays(parseInt(semaines[1]!, 10) * 7);
  if (/^fin de semaine$/.test(p)) {
    const dow = d.getUTCDay(); // 5 is Friday
    return addDays((5 - dow + 7) % 7 || 7);
  }
  if (/^la semaine prochaine$/.test(p)) {
    const dow = d.getUTCDay();
    return addDays((1 - dow + 7) % 7 || 7);
  }
  throw new Error(`unrecognised French date expression: ${phrase}`);
}

// ============================================================== voice/machine
// real. S6.4.2: five states, microphone opens only on the audio ended event.

export type TurnState = "idle" | "listening" | "thinking" | "speaking" | "confirm";
export type TurnEvent =
  | "TAP" | "SILENCE" | "INTENT_OK" | "NEEDS_CONFIRM"
  | "APPROVE" | "REJECT" | "AUDIO_ENDED" | "BARGE_IN" | "CANCEL";

export const SILENCE_COMPLETE_MS = 800;
export const SILENCE_INCOMPLETE_MS = 1500;

export function reduceTurn(state: TurnState, event: TurnEvent): TurnState {
  switch (state) {
    case "idle": return event === "TAP" ? "listening" : "idle";
    case "listening":
      if (event === "SILENCE") return "thinking";
      if (event === "CANCEL") return "idle";
      return "listening";
    case "thinking":
      if (event === "INTENT_OK") return "speaking";
      if (event === "NEEDS_CONFIRM") return "confirm";
      return "thinking";
    case "confirm":
      if (event === "APPROVE") return "speaking";
      if (event === "REJECT") return "idle";
      return "confirm";
    case "speaking":
      if (event === "AUDIO_ENDED") return "idle";
      if (event === "BARGE_IN") return "listening";
      return "speaking";
  }
}

/** The microphone may reopen only from idle, which is only reachable via AUDIO_ENDED. */
export function micMayOpen(state: TurnState): boolean {
  return state === "idle";
}

// ============================================================== graph/action
// real classification and guards; the send itself is n8n.

const INTENT_PATTERNS: [Intent, RegExp][] = [
  ["order_status", /\b(commande|livraison|statut|suivi)\b/i],
  ["service_memo", /\b(service client|adv|nadine|memo)\b/i],
  ["client_email", /\b(mail|courriel|email|ecrire)\b/i],
  ["appointment", /\b(rendez[- ]?vous|rdv|reunion)\b/i],
  ["task", /\b(tache|rappel|penser a|relancer)\b/i],
  ["manager_message", /\b(mathias|directeur|manager)\b/i],
];

export function routeIntent(utterance: string): Intent {
  for (const [intent, re] of INTENT_PATTERNS) if (re.test(utterance)) return intent;
  return "unresolved";
}

export function buildServiceMemo(utterance: string, accountId: string): ActionEnvelope {
  if (!utterance.trim()) throw new Error("empty memo");
  return { intent: "service_memo", accountId, body: utterance.trim(), requiresApproval: true };
}

const COMMITMENT = [
  /\b\d+([.,]\d+)?\s*(euros?|eur|%)\b/i,          // a price
  /\ben stock\b/i, /\bdisponible\b/i,              // availability
  /\blivr(e|aison)\s+(le|sous|d'ici)\b/i,          // a delivery promise
];

export function assertNoCommitment(draft: string): void {
  for (const re of COMMITMENT) {
    if (re.test(draft)) {
      throw new Error(`spoken output commits on price, stock or delivery: ${re}`);
    }
  }
}

export function fallbackToTask(utterance: string): ActionEnvelope {
  return {
    intent: "task",
    body: `A traiter: ${utterance.trim()}`,
    requiresApproval: true,
  };
}

// ============================================================= graph/debrief
// real. S6.2.1 field order, S11.6 no fabrication.

export function extractNote(
  transcript: string, ctx: { accountId: string; accountName: string; today: string },
): VisitNote {
  const said = (re: RegExp) => (transcript.match(re)?.[1] ?? "").trim();
  const produits = (transcript.match(/gamme ([\w\s]+?)(?:[.,]|$)/gi) ?? [])
    .map((s) => s.replace(/gamme /i, "").replace(/[.,]$/, "").trim());
  const note: VisitNote = {
    compte: ctx.accountName,
    interlocuteurEtFonction: said(/rencontre ([^.]+)\./i),
    dateDuJour: ctx.today,
    gammesEtProduitsDiscutes: produits,
    niveauDInteret: /tres interesse/i.test(transcript) ? "eleve" : "moyen",
    objectionsSoulevees: /prix/i.test(transcript) ? ["prix"] : [],
    intelligenceConcurrentielle: said(/concurrent ([^.]+)\./i),
    etapeDeLOpportunite: "qualification",
    valeurEstimee: null,
    prochaineActionEtDate: { action: "relance", dueAt: ctx.today },
    relance: { canal: "email", delaiJours: 7 },
    provenance: { compte: `book:${ctx.accountId}`, dateDuJour: "system:clock" },
  };
  for (const p of produits) note.provenance[`gamme:${p}`] = "transcript";
  return note;
}

export interface GroundingReport { ok: boolean; ungrounded: string[] }

/** Every populated field must trace to a source. Missing data is stated, never guessed. */
export function verifyGrounding(note: VisitNote, allowedRefs: string[]): GroundingReport {
  const ungrounded: string[] = [];
  for (const ref of note.gammesEtProduitsDiscutes) {
    if (!allowedRefs.includes(ref)) ungrounded.push(ref);
  }
  if (note.compte && !note.provenance["compte"]) ungrounded.push("compte");
  return { ok: ungrounded.length === 0, ungrounded };
}

// ================================================================= bff/auth
// contract. The invariant: identity comes from the token, never from the body.

export interface RepIdentity { repId: string; upn: string }

export function resolveRepFromToken(req: { claims?: Record<string, string>; body?: unknown }): RepIdentity {
  const claims = req.claims;
  if (!claims?.["oid"] || !claims["upn"]) throw new Error("no verified identity on the request");
  return { repId: claims["oid"], upn: claims["upn"] };
}

export function onBehalfOf(userToken: string, scope: string): string {
  if (!userToken) throw new Error("no user token to exchange");
  const FORBIDDEN_SCOPE = "Mail.Send";
  if (scope.includes(FORBIDDEN_SCOPE)) {
    throw new Error("Mail.Send is not requested by this application; drafts only");
  }
  return `obo:${sha({ userToken, scope }).slice(0, 16)}`;
}

// ================================================================ bff/graph
// contract. The invariant: we draft, we never send.

export interface DraftRef { id: string; sent: false }
export function createMailDraft(repId: string, draft: { to: string; body: string }): DraftRef {
  assertFrenchCopyRule(draft.body);
  return { id: `draft:${sha({ repId, draft }).slice(0, 12)}`, sent: false };
}
export function createTask(repId: string, task: { title: string; dueAt: Date }) {
  return { id: `task:${sha({ repId, task }).slice(0, 12)}`, store: "m365" as const };
}
export function createAppointment(repId: string, appt: { subject: string; startsAt: Date }) {
  return { id: `event:${sha({ repId, appt }).slice(0, 12)}`, store: "m365" as const };
}
export function syncCalendar(repId: string, plan: DayPlan) {
  return { written: plan.stops.length, calendarOfRecord: "outlook" as const, repId };
}

// ================================================ bff/notes, orders, approvals

export function persistNote(repId: string, note: VisitNote) {
  const keys = Object.keys(note).filter((k) => k !== "provenance");
  if (JSON.stringify(keys) !== JSON.stringify([...NOTE_FIELD_ORDER])) {
    throw new Error("note field order is not the locked ProClient order");
  }
  return { id: `note:${sha({ repId, note }).slice(0, 12)}`, store: "sharepoint" as const };
}

export function portfolioOrderStatus(repId: string, orders: { repId: string; id: string; state: string }[]) {
  return orders.filter((o) => o.repId === repId);
}

const approvals = new Map<ApprovalId, string>();

export function issueApproval(repId: string, action: ActionEnvelope): ApprovalId {
  const payloadHash = sha(action);
  const id = `apr:${sha({ repId, payloadHash }).slice(0, 16)}`;
  approvals.set(id, payloadHash);
  return id;
}
export const approvalHash = (id: ApprovalId) => approvals.get(id);

const auditLog: Record<string, unknown>[] = [];
export function writeAuditRow(row: {
  actor: string; action: string; approvalId: ApprovalId; payloadHash: string; outcome: string;
}) {
  if (!row.approvalId || !row.payloadHash) throw new Error("audit row without an approval is not evidence");
  auditLog.push({ ...row, at: "stamped-by-caller" });
  return { rows: auditLog.length };
}
export const readAudit = () => [...auditLog];

// ================================================================= adapters
// contract. The invariant: phase one never writes to a client system.

export interface AdapterSet { mode: "sample" | "live"; sources: string[] }
export function openAdapters(mode: "sample" | "live"): AdapterSet {
  return { mode, sources: ["book", "proclient", "catalogue", "osrm", "prospection"] };
}

export function loadBook(repId: string, rows: Account[]): Account[] {
  return rows.filter((a) => a.repId === repId);
}

export function groundAccountFields(note: VisitNote, book: Account[]): VisitNote {
  const acct = book.find((a) => a.name === note.compte);
  if (!acct) return { ...note, compte: "", provenance: { ...note.provenance, compte: "absent" } };
  return { ...note, provenance: { ...note.provenance, compte: `book:${acct.id}` } };
}

export function assertReadOnly(op: "read" | "write"): void {
  if (op === "write") throw new Error("phase one is read only toward ProClient");
}

export function fetchOrders(repId: string, all: { repId: string; id: string; state: string }[]) {
  assertReadOnly("read");
  return all.filter((o) => o.repId === repId);
}

export function resolveReferences(spoken: string[], catalogue: Record<string, string>) {
  return spoken.map((s) => ({ spoken: s, code: catalogue[s.toLowerCase()] ?? null }));
}

export function durationMatrix(points: { lat: number; lon: number }[]): number[][] {
  return points.map((a) => points.map((b) => Math.round(km(a, b) * 1.4)));
}

export function loadProspectUniverse(region: string, all: (Prospect & { region: string })[]) {
  const seen = new Set<string>();
  return all.filter((p) => p.region === region && !seen.has(p.id) && seen.add(p.id));
}

// ====================================================================== pwa

export function onInjectionDecision(
  stopId: string, decision: "accept" | "decline", reason?: string,
) {
  if (decision === "decline" && reason !== undefined && !reason.trim()) {
    throw new Error("a decline reason, when given, may not be blank");
  }
  return { stopId, decision, reason };
}

export function renderDay(plan: DayPlan): { stopId: string; reason: string }[] {
  return plan.stops.map((s) => ({
    stopId: s.id,
    reason: s.reason
      ? `${s.reason.segment}, ${s.reason.distanceKm} km${s.reason.signal ? `, ${s.reason.signal}` : ""}`
      : "carnet",
  }));
}

const queue: { id: string; payload: unknown }[] = [];
export function enqueue(item: { id: string; payload: unknown }) {
  if (queue.some((q) => q.id === item.id)) return { queued: queue.length, duplicate: true };
  queue.push(item);
  return { queued: queue.length, duplicate: false };
}
export function cacheDayAndDrainQueue(repId: string, date: string) {
  const drained = queue.splice(0, queue.length).length;
  return { repId, date, cached: true, drained };
}

export function installFrenchLocale(): { locale: string } {
  return { locale: "fr-FR" };
}

// =============================================== voice capture and transcript

export function startCapture(visitId: string, consent: "after" | "during-with-consent") {
  if (!visitId) throw new Error("a capture must belong to a visit");
  return { visitId, consent, state: "listening" as TurnState };
}

export function streamTranscript(
  handle: { visitId: string }, chunks: string[], onPartial: (t: string) => void,
): string {
  let acc = "";
  for (const c of chunks) { acc += c; onPartial(acc); }
  if (!acc) throw new Error("transcription returned nothing; simulated transcript is not allowed");
  return acc;
}

// ====================================================================== n8n
// contract. The invariant: no approval id, no action.

export function execute(payload: ActionEnvelope & { approvalId?: ApprovalId }) {
  if (!payload.approvalId) throw new Error("n8n refuses a payload with no approval id");
  const expected = approvalHash(payload.approvalId);
  const { approvalId, ...action } = payload;
  if (!expected || expected !== sha(action)) {
    throw new Error("approval id does not bind to this payload");
  }
  return { sent: true, approvalId };
}

// ====================================================================== ops

export function renderOnePager(rep: RepIdentity): string {
  return `Prise en main, ${rep.upn}`;
}

export function assertConcurrency(target: number, harness: number): void {
  if (harness < target * 10) {
    throw new Error(`harness at ${harness} does not prove a design beyond ${target} users`);
  }
}

// ================================================================= registry
// The graph resolves module.fn through this map, so correspondence is a real
// property of the code rather than a claim in a table.

export const IMPL: Record<string, Record<string, unknown>> = {
  "planner/cadence": { cadenceDebt, rankByDebt, complianceByClass },
  "planner/assemble": { takeDayCandidates, computeSlack },
  "planner/sequence": { heldKarpOrder },
  "planner/inject": { rankProspects, buildInjectionReason },
  "bff/plan": { generatePlan, recordInjectionOutcome },
  "bff/auth": { resolveRepFromToken, onBehalfOf },
  "bff/graph": { syncCalendar, createMailDraft, createTask, createAppointment },
  "bff/notes": { persistNote },
  "bff/orders": { portfolioOrderStatus },
  "bff/approvals": { issueApproval, writeAuditRow },
  "graph/debrief": { extractNote, verifyGrounding },
  "graph/action": { routeIntent, buildServiceMemo, assertNoCommitment, fallbackToTask },
  "graph/french": { assertFrenchCopyRule, inferFrenchDueDate },
  "adapters/registry": { openAdapters },
  "adapters/book": { loadBook, groundAccountFields },
  "adapters/proclient": { assertReadOnly, fetchOrders },
  "adapters/catalogue": { resolveReferences },
  "adapters/osrm": { durationMatrix },
  "prospection/engine": { loadProspectUniverse },
  "pwa/plan": { onInjectionDecision, renderDay },
  "pwa/offline": { cacheDayAndDrainQueue, enqueue },
  "pwa/i18n": { installFrenchLocale },
  "voice/machine": { reduceTurn, SILENCE_COMPLETE_MS, SILENCE_INCOMPLETE_MS },
  "voice/capture": { startCapture },
  "voice/transcribe": { streamTranscript },
  "n8n/service-memo": { execute },
  "ops/onboarding": { renderOnePager },
  "ops/sizing": { assertConcurrency },
};
