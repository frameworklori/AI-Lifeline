# Codex implementation handoff — 2026-11-29

Repository: `https://github.com/frameworklori/AI-Lifeline` (main branch currently contains a single README).

## Your immediate assignment

Read all Markdown files in this handoff, preserve the mission and original README material, create a documentation-focused feature branch, add the design documentation, tests and development scaffolding described here, then open a **draft PR for review**. Do not merge without human approval.

Files to import are at the same relative paths as this package. Review against current remote `main`; avoid overwriting later changes. `AGENTS.md` contains safety constraints.

## Full design summary

- Core: personal AI embedded in existing AI/OS ecosystems when possible, not another proprietary device by default.
- Mode A: explicit voice rescue request, even when user cannot physically touch phone.
- Mode A+: child/other user's indirect statements indicating a possible emergency, without requiring medical terms. Act to establish human assistance; no AI-only denial.
- Mode B: professional human triage supported by context, not replaced.
- Mode C: autonomous recognition when no human can communicate, research-only until separately validated.
- Three channels: Emergency (unblocked), Care (nurse/telehealth/community paramedicine), Family (opt-in and never veto).
- Perception vs interpretation: report what was said/seen/heard/sensed with provenance and uncertainty; do not have LLM diagnose or issue an “all clear.”
- Optional IoT: pre-authorized, short-lived, room-scoped, visible camera access, with monitored-person autonomy and protections against coercion. Video is NEVER a condition of emergency contact.
- Human transfer requires live acknowledgement; family duty must have designated responder and rollover, with no displacement of emergency channel.
- Financial and institutional: operational duty mapping, independent incidents, E&O/cyber/product/clinical cover as appropriate, systemic correlated-risk stress tests, possible pooling and reinsurance, no assumed legal immunity.
- Research: compare baseline, AI, family/professional, and optional camera/sensor variants using evidence hierarchy, queueing and uncertainty; do not claim benefits without data.

## Work packages, in order

1. **Documentation PR**: introduce README navigation, architecture diagrams, risk register, governance, privacy and threat models, simulation plan and issue-ready roadmap. Maintain `Research only` warning.
2. **Prototype PR**: build fully isolated typed test/simulation package with mock phone gateway that **cannot** contact real 911/119; event-state unit tests; synthetic scenarios for child and older adult; no cloud integration.
3. **Evaluation PR**: add reproducible simulation assumptions, PSAP capacity/family availability outage sensitivity analyses, privacy incident model; label all numbers hypothetical.
4. **External-review proposals**: formal approvals and partner outreach before any live integration, with issues tagged clinical, PSAP, security, accessibility, legal, insurance.

## Acceptance checks

- Every reviewed user scenario appears in tests or scenario documentation.
- No code path can send emergency calls, text messages, video, images or identifiable health data to external services.
- Failure modes are observable; no fake success; emergency kernel independent of camera/family/cloud.
- Safety invariants tested under adverse inputs, model updates, network failure, empty evidence, and malicious family access.
- Source claims remain labeled unverified until original studies are checked.
- Draft PR description clearly states this is a concept and not a deployable rescue tool.

## IMPORTANT about Codex invocation

This file is a handoff **for** Codex, not evidence that Codex has started or accepted the job. A human must open the repository in a Codex-enabled environment or connect a supported task-runner with GitHub write permission.
