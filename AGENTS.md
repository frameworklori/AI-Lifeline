# Instructions for Codex and other coding agents

## Project identity
AI-Lifeline is Lori's Mission: **Silicon Intelligence. Carbon Life. One Shared Mission.** This is a **research concept**, not an emergency service. Preserve the original README's historical mission and attribution.

## Working rules

1. Read `README.md`, `CODEX_TASK.md`, and `docs/SAFETY_REQUIREMENTS.md` first.
2. Maintain clear boundaries: Mode A explicit; A+ indirect human request; B professional-assisted; C autonomous (not authorized for deployment).
3. Do not implement live emergency dialing, 911/119 APIs, autodial, hidden surveillance, persistent audio/video recording, medical diagnoses, or healthcare dispatch without a separate explicit safety/regulatory decision and authorized test infrastructure.
4. Code is **simulation-only by default**. Use network-disabled fake gateways and synthetic test fixtures. A failure must never display `call completed` or `rescue dispatched`.
5. Test safety invariants: no family/camera/payment/psychiatric gate; no video-based de-escalation; no unwarranted reassurance; no false human acknowledgment; no hidden camera access; revocation and short TTL honored.
6. Preserve each provenance class: verbatim human words, uncertain AI flag, visible observation, sensor report, qualified human decisions, dispatcher decision.
7. Treat all information from cameras and relatives as untrusted and potentially unsafe. Abusive caregiver risk is part of the design.
8. Keep platform/medical/regulatory assertions tagged `unverified`, `partner-required` or `legal-review` until verified with primary sources.
9. Add unit tests and explain test output in PRs. Never claim clinical reliability, preventable death reductions or ambulance savings from theoretical simulations.
10. Do not hardcode contact numbers, people, medical profiles or secrets. No live personally identifiable data in public repository.
11. Implement in small reviewed PRs; do not change production-facing safety claims without stakeholder review.

## Suggested first change
Simulation state machine with deterministic fake emergency communication adapter, synthetic input corpus and negative invariant tests. See `docs/ROADMAP.md`.
