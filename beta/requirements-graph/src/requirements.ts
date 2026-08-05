/**
 * Beta France field sales copilot, version one requirement baseline.
 *
 * Every entry carries the source that produced it. `status: "stated"` means the
 * requirement appears in a source in substance; `status: "derived"` means it does
 * not, and `derivation` says why it is still a requirement. A requirement with
 * neither cannot be constructed: the type forbids it.
 *
 * Evidence keys
 *   E1..E4  Rafael Zamora Riesco, email of 5 Aug 2026 16:13 CEST, numbered
 *           sections 1 to 4. AUTHORITATIVE ON SCOPE.
 *   S n.n   Complete project specification v2.0 of 3 Aug 2026, section numbers
 *           as printed. AUTHORITATIVE ON BEHAVIOUR.
 *   T:line  Call transcript of 5 Aug 2026 13:16 to 13:29 CEST. Intent only.
 *
 * `dependsOn` is execution order, not document order: it is what must have run
 * before this requirement can run inside the product. That is what makes the
 * graph in graph.ts a real DAG rather than a numbered list.
 */

export type Phase =
  | "boot"
  | "morning"
  | "visit"
  | "followup"
  | "cross";

export type TestClass =
  | "T1-approval"
  | "T2-contract"
  | "T3-grounding"
  | "T4-planning"
  | "T5-m365"
  | "T6-voice"
  | "T7-load"
  | "T8-security"
  | "T9-offline";

interface Base {
  id: string;
  statement: string;
  phase: Phase;
  /** Requirement ids that must execute before this one, at runtime. */
  dependsOn: string[];
  /** Module id from modules.ts. Verified to exist. */
  module: string;
  /** Exported function on that module. Verified to exist on it. */
  fn: string;
  test: TestClass;
}

export type Requirement =
  | (Base & { status: "stated"; evidence: string[] })
  | (Base & { status: "derived"; evidence: string[]; derivation: string });

export const REQUIREMENTS: Requirement[] = [
  // ---------------------------------------------------------------- boot ---
  {
    id: "X1",
    statement: "Authenticate the representative and scope every read to their identity",
    phase: "boot",
    dependsOn: [],
    status: "derived",
    evidence: ["E3", "S14.1"],
    derivation:
      "E3 names Microsoft 365 and S14.1 names Entra ID B2B and Conditional Access. " +
      "Without identity, R5.1 cannot write to a mailbox and R6.1 cannot scope a portfolio.",
    module: "bff/auth",
    fn: "resolveRepFromToken",
    test: "T8-security",
  },
  {
    id: "X5",
    statement: "One adapter per source, each shipping sample data plus a real wiring stub",
    phase: "boot",
    dependsOn: ["X1"],
    status: "derived",
    evidence: ["S11.5"],
    derivation:
      "S11.5 requires the product stay demonstrable with any live system down, " +
      "which is what keeps phase zero alive while data access is still gated.",
    module: "adapters/registry",
    fn: "openAdapters",
    test: "T8-security",
  },
  {
    id: "X2",
    statement: "Ingest and normalise the client book and the sales extracts",
    phase: "boot",
    dependsOn: ["X5"],
    status: "derived",
    evidence: ["S16.1"],
    derivation:
      "S16.1 states phase zero runs on the files already provided. Every planner " +
      "requirement reads that data, so somebody has to shape it first.",
    module: "adapters/book",
    fn: "loadBook",
    test: "T4-planning",
  },
  {
    id: "R6.3",
    statement: "Read only toward ProClient and BI; no write in phase one",
    phase: "boot",
    dependsOn: ["X5"],
    status: "stated",
    evidence: ["S12.4"],
    module: "adapters/proclient",
    fn: "assertReadOnly",
    test: "T8-security",
  },

  // ------------------------------------------------------------- morning ---
  {
    id: "R1.1",
    statement: "Cadence by client class: eleven visits a year for A, four for B, two for C",
    phase: "morning",
    dependsOn: ["X2"],
    status: "stated",
    evidence: ["E1", "S3.4"],
    module: "planner/cadence",
    fn: "cadenceDebt",
    test: "T4-planning",
  },
  {
    id: "R1.2",
    statement: "Late accounts are surfaced before accounts merely due",
    phase: "morning",
    dependsOn: ["R1.1"],
    status: "stated",
    evidence: ["S6.1.3"],
    module: "planner/cadence",
    fn: "rankByDebt",
    test: "T4-planning",
  },
  {
    id: "R1.3",
    statement: "Four qualified contacts a day is the planning floor",
    phase: "morning",
    dependsOn: ["R1.2"],
    status: "stated",
    evidence: ["S3.4"],
    module: "planner/assemble",
    fn: "takeDayCandidates",
    test: "T4-planning",
  },
  {
    id: "R2.2",
    statement: "A travel duration matrix between geocoded stops",
    phase: "morning",
    dependsOn: ["R1.3"],
    status: "derived",
    evidence: [],
    derivation:
      "R2.1 asks for an optimised order. An order is not computable without a " +
      "duration matrix, and no source names where it comes from. ADR 5 answers " +
      "it with self hosted OSRM to keep geography inside the European boundary.",
    module: "adapters/osrm",
    fn: "durationMatrix",
    test: "T4-planning",
  },
  {
    id: "R2.1",
    statement: "Stops of a day ordered to minimise travel",
    phase: "morning",
    dependsOn: ["R2.2"],
    status: "stated",
    evidence: ["E1"],
    module: "planner/sequence",
    fn: "heldKarpOrder",
    test: "T4-planning",
  },
  {
    id: "R2.3",
    statement: "A working day expressed in minutes, and a dwell time per visit",
    phase: "morning",
    dependsOn: ["R2.1"],
    status: "derived",
    evidence: [],
    derivation:
      "Injection needs slack and slack needs a budget. No source states the " +
      "working window. It is configuration, and it is an open question for Rafael.",
    module: "planner/assemble",
    fn: "computeSlack",
    test: "T4-planning",
  },
  {
    id: "R3.5",
    statement: "A prospect universe to inject from, geocoded and deduplicated against the book",
    phase: "morning",
    dependsOn: ["X2"],
    status: "derived",
    evidence: ["S9.2", "S9.3"],
    derivation:
      "E1 requires injection; E2 neither includes nor excludes the prospection " +
      "engine that produces the universe. Injection without it is not " +
      "implementable. OPEN QUESTION, and the injection line cannot be priced " +
      "until Rafael answers it.",
    module: "prospection/engine",
    fn: "loadProspectUniverse",
    test: "T4-planning",
  },
  {
    id: "R3.1",
    statement: "Prospects filtered by segment priority and distance to the active route",
    phase: "morning",
    dependsOn: ["R3.5", "R2.3"],
    status: "stated",
    evidence: ["E1", "S6.1.4"],
    module: "planner/inject",
    fn: "rankProspects",
    test: "T4-planning",
  },
  {
    id: "R3.2",
    statement: "Each injection card carries its reason: segment, distance, known signal",
    phase: "morning",
    dependsOn: ["R3.1"],
    status: "stated",
    evidence: ["S6.1.4"],
    module: "planner/inject",
    fn: "buildInjectionReason",
    test: "T4-planning",
  },
  {
    id: "R1.4",
    statement: "Cadence compliance computed per class per month, stored not shown in V1",
    phase: "morning",
    dependsOn: ["R3.2"],
    status: "stated",
    evidence: ["S6.1.3"],
    module: "planner/cadence",
    fn: "complianceByClass",
    test: "T4-planning",
  },
  {
    id: "R3.3",
    statement: "One tap accept into plan and calendar, one tap decline with optional reason",
    phase: "morning",
    dependsOn: ["R1.4"],
    status: "stated",
    evidence: ["S6.1.4"],
    module: "pwa/plan",
    fn: "onInjectionDecision",
    test: "T4-planning",
  },
  {
    id: "R3.4",
    statement: "Accept and decline both logged; acceptance rate is the adoption signal K3",
    phase: "morning",
    dependsOn: ["R3.3"],
    status: "stated",
    evidence: ["S3.6", "S6.1.1"],
    module: "bff/plan",
    fn: "recordInjectionOutcome",
    test: "T4-planning",
  },
  {
    id: "R10.2",
    statement: "Outlook is the calendar of record and changes flow both ways",
    phase: "morning",
    dependsOn: ["R3.4"],
    status: "stated",
    evidence: ["S6.1.2"],
    module: "bff/graph",
    fn: "syncCalendar",
    test: "T5-m365",
  },
  {
    id: "X4",
    statement: "Morning cache of the day; captures made offline queue and reconcile once",
    phase: "morning",
    dependsOn: ["R10.2"],
    status: "derived",
    evidence: ["S11.4"],
    derivation:
      "S11.4 requires the daily payload survive a coverage hole. A debrief lost " +
      "to a network gap ends adoption, so the queue is not optional.",
    module: "pwa/offline",
    fn: "cacheDayAndDrainQueue",
    test: "T9-offline",
  },

  // --------------------------------------------------------------- visit ---
  {
    id: "R4.1",
    statement: "Debrief recorded after the visit, or during it with the counterpart's consent",
    phase: "visit",
    dependsOn: ["X4"],
    status: "stated",
    evidence: ["E1", "S6.2.1"],
    module: "voice/capture",
    fn: "startCapture",
    test: "T6-voice",
  },
  {
    id: "C7",
    statement: "Five state turn machine, microphone opens only on the audio ended event",
    phase: "visit",
    dependsOn: ["R4.1"],
    status: "stated",
    evidence: ["S6.4.2"],
    module: "voice/machine",
    fn: "reduceTurn",
    test: "T6-voice",
  },
  {
    id: "R4.2",
    statement: "Transcription is real, not simulated, and streams",
    phase: "visit",
    dependsOn: ["C7"],
    status: "stated",
    evidence: ["S6.2.1"],
    module: "voice/transcribe",
    fn: "streamTranscript",
    test: "T6-voice",
  },
  {
    id: "R4.3",
    statement: "Note emitted in the locked ProClient field order, closed by a suggested relance",
    phase: "visit",
    dependsOn: ["R4.2"],
    status: "stated",
    evidence: ["S6.2.1"],
    module: "graph/debrief",
    fn: "extractNote",
    test: "T2-contract",
  },
  {
    id: "R4.5",
    statement: "Spoken product references resolve to real codes against the full catalogue",
    phase: "visit",
    dependsOn: ["R4.3"],
    status: "stated",
    evidence: ["S6.2.2"],
    module: "adapters/catalogue",
    fn: "resolveReferences",
    test: "T3-grounding",
  },
  {
    id: "R4.6",
    statement: "Account fields grounded in the client book, not in the transcript alone",
    phase: "visit",
    dependsOn: ["R4.5"],
    status: "stated",
    evidence: ["S6.2.2"],
    module: "adapters/book",
    fn: "groundAccountFields",
    test: "T3-grounding",
  },
  {
    id: "R4.4",
    statement: "Only stated information is filled; nothing is invented, missing data is stated plainly",
    phase: "visit",
    dependsOn: ["R4.6"],
    status: "stated",
    evidence: ["S6.2.1", "S11.6"],
    module: "graph/debrief",
    fn: "verifyGrounding",
    test: "T3-grounding",
  },
  {
    id: "R4.7",
    statement: "Note persisted to SharePoint until the write back connector exists",
    phase: "visit",
    dependsOn: ["R4.4"],
    status: "stated",
    evidence: ["S6.2.3"],
    module: "bff/notes",
    fn: "persistNote",
    test: "T2-contract",
  },
  {
    id: "R5.3",
    statement: "Formal professional French, no dash or hyphen characters in generated prose",
    phase: "visit",
    dependsOn: ["R4.4"],
    status: "stated",
    evidence: ["S1.3", "S11.1"],
    module: "graph/french",
    fn: "assertFrenchCopyRule",
    test: "T2-contract",
  },
  {
    id: "R5.1",
    statement: "Recap email drafted into the representative's own mailbox",
    phase: "visit",
    dependsOn: ["R5.3", "R4.7"],
    status: "stated",
    evidence: ["E1", "S6.2.2"],
    module: "bff/graph",
    fn: "createMailDraft",
    test: "T5-m365",
  },
  {
    id: "R5.2",
    statement: "Nothing is sent in the representative's name without a one tap approval",
    phase: "visit",
    dependsOn: ["R5.1"],
    status: "stated",
    evidence: ["S6.1.5", "S11.6"],
    module: "bff/approvals",
    fn: "issueApproval",
    test: "T1-approval",
  },

  // ------------------------------------------------------------ followup ---
  {
    id: "R7.1",
    statement: "Memo to customer service captured by voice with no intermediate questions",
    phase: "followup",
    dependsOn: ["R5.2"],
    status: "stated",
    evidence: ["E1", "S6.4.1"],
    module: "graph/action",
    fn: "buildServiceMemo",
    test: "T6-voice",
  },
  {
    id: "R7.2",
    statement: "Order intents route to customer service rather than being actioned",
    phase: "followup",
    dependsOn: ["R7.1"],
    status: "stated",
    evidence: ["S10.2"],
    module: "graph/action",
    fn: "routeIntent",
    test: "T1-approval",
  },
  {
    id: "R6.1",
    statement: "Order status from the representative's own portfolio, with delivery state",
    phase: "followup",
    dependsOn: ["R6.3", "R7.2"],
    status: "stated",
    evidence: ["E1", "S6.4.1"],
    module: "bff/orders",
    fn: "portfolioOrderStatus",
    test: "T3-grounding",
  },
  {
    id: "R6.2",
    statement: "Order data is sourced from ProClient as the module on SAP",
    phase: "followup",
    dependsOn: ["R6.1"],
    status: "stated",
    evidence: ["E3"],
    module: "adapters/proclient",
    fn: "fetchOrders",
    test: "T3-grounding",
  },
  {
    id: "R6.4",
    statement: "No spoken commitment on price, stock, availability or delivery",
    phase: "followup",
    dependsOn: ["R6.2"],
    status: "stated",
    evidence: ["S4.4"],
    module: "graph/action",
    fn: "assertNoCommitment",
    test: "T3-grounding",
  },
  {
    id: "R8.1",
    statement: "Client email drafted by voice into the mailbox",
    phase: "followup",
    dependsOn: ["R6.4"],
    status: "stated",
    evidence: ["E1", "S6.4.1"],
    module: "bff/graph",
    fn: "createMailDraft",
    test: "T1-approval",
  },
  {
    id: "R9.1",
    statement: "Task capture with French date inference, for example fin de semaine",
    phase: "followup",
    dependsOn: ["R8.1"],
    status: "stated",
    evidence: ["E1", "S6.4.1"],
    module: "graph/french",
    fn: "inferFrenchDueDate",
    test: "T5-m365",
  },
  {
    id: "R9.2",
    statement: "Tasks land in Microsoft 365 natively, not in a local store",
    phase: "followup",
    dependsOn: ["R9.1"],
    status: "stated",
    evidence: ["S6.1.2"],
    module: "bff/graph",
    fn: "createTask",
    test: "T5-m365",
  },
  {
    id: "R10.1",
    statement: "Appointments created into Microsoft 365 by voice",
    phase: "followup",
    dependsOn: ["R9.2"],
    status: "stated",
    evidence: ["E1", "S6.4.1"],
    module: "bff/graph",
    fn: "createAppointment",
    test: "T5-m365",
  },
  {
    id: "R12.1",
    statement: "Unresolvable requests never dead end; they create a follow up task",
    phase: "followup",
    dependsOn: ["R10.1"],
    status: "stated",
    evidence: ["S6.4.1"],
    module: "graph/action",
    fn: "fallbackToTask",
    test: "T6-voice",
  },
  {
    id: "X7",
    statement: "Append only audit row for every external action: actor, approval, payload hash",
    phase: "followup",
    dependsOn: ["R12.1"],
    status: "derived",
    evidence: ["S11.6", "S14.1"],
    derivation:
      "S11.6 makes the approval gate absolute and S14.1 promises audit trails to " +
      "the IT director. An absolute gate with no record is not evidence of anything.",
    module: "bff/approvals",
    fn: "writeAuditRow",
    test: "T8-security",
  },

  // --------------------------------------------------------------- cross ---
  {
    id: "X3",
    statement: "French language interface and generated artifacts throughout",
    phase: "cross",
    dependsOn: ["X1"],
    status: "derived",
    evidence: ["S11.1"],
    derivation:
      "S11.1. The working language of the engagement is English; the product is not.",
    module: "pwa/i18n",
    fn: "installFrenchLocale",
    test: "T2-contract",
  },
  {
    id: "X6",
    statement: "Onboarding material, one page per representative, for the wider test",
    phase: "cross",
    dependsOn: ["X3"],
    status: "derived",
    evidence: ["S19.5", "S4.1"],
    derivation:
      "S19.5 requires it for the end of August wider test, and R11.1's ten users " +
      "is that wider population rather than the two representative pilot.",
    module: "ops/onboarding",
    fn: "renderOnePager",
    test: "T7-load",
  },
  {
    id: "R11.1",
    statement: "Ten users in version one",
    phase: "cross",
    dependsOn: ["X6", "X7"],
    status: "stated",
    evidence: ["E1"],
    module: "ops/sizing",
    fn: "assertConcurrency",
    test: "T7-load",
  },
];

/** Scope exclusions, so a module claiming to serve one fails the gate. */
export const EXCLUDED = [
  { area: "catalogue-ui", evidence: "E2", note: "Lookup and search surface is out. The catalogue ADAPTER stays, because R4.5 needs it." },
  { area: "cockpit", evidence: "E2", note: "Dashboard, alerts and pre visit briefs are out. R1.4 still computes compliance and stores it." },
  { area: "inbound-capture", evidence: "E2", note: "Voice receptionist is out. Cleanly separable; nothing in V1 depends on it." },
] as const;
