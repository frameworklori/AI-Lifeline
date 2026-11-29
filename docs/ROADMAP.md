# Roadmap and Codex-ready backlog

## Phase 0: documentation and risk controls (now)

- [ ] Confirm repository mission and current README; improve navigation without erasing original words.
- [ ] Consolidate design docs, decision register, evidence ledger, safety invariants and unresolved questions.
- [ ] Independent review by emergency dispatcher, clinician, accessibility expert, elder- and domestic-abuse advocates, privacy/security counsel.
- [ ] Inventory actual OS/assistant/API capabilities and limitations; distinguish public demos from supported integrations.

## Phase 1: harmless software artifacts (Codex can implement now)

- [ ] Typed **simulation-only** event model and Mode A/A+/B/C state transitions.
- [ ] Input corpus for child and elder phrases, languages, accents, indirect descriptions, misleading TV audio; **synthetic text only**.
- [ ] Standalone mock emergency gateway that categorically cannot call 911/119, send SMS, or reach external APIs.
- [ ] Deterministic interface test of no-gate invariants and failure/timeout states.
- [ ] Mock family notification and professional handover acknowledgment.
- [ ] Privacy threat tests for scoped camera tokens, expiry and revocation using generated metadata **without real video**.
- [ ] Simulated dispatch/care queue and societal-risk tradeoff dashboard, with assumptions conspicuously labeled.

## Phase 2: partnership-dependent

- [ ] Signed OS integration and lock-screen audio capabilities; consent, children's data, accessibility.
- [ ] Local voice endpoint and independent emergency kernel safety case.
- [ ] Native emergency telephony and location testing only with approved emergency providers on test systems.
- [ ] PSAP/clinician-defined handover and data interfaces.
- [ ] Platform/vendor camera interoperability feasibility, camera privacy micro-pilot.

## Phase 3: legally and clinically reviewed trials

- [ ] Independent evaluation, stop criteria, insurance and accountable governance.
- [ ] Regional controlled evaluation, subgroup safety and correlated-failure drills.
- [ ] Compare existing emergency, AI-only, family-care, and consented camera models.

## First development PR suggested scope

Create `simulation/` with typed event definitions, fake phone adapter, privacy-safe mock audit logs and invariant unit tests; README must display an explicit *simulation only* banner. **Do not implement real calling, recording, ongoing surveillance or autonomous patient classification.**
