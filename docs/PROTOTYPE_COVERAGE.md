# Initial prototype scope and traceability

Research only. The supplied 15 Markdown files were reviewed; 14 were imported at
their supplied paths. The handoff README's research section was appended to the
existing README instead of replacing it, retaining the original mission and its
Shared Decision-Making and Risk Accountability Framework verbatim. Research
history and prototype links were also appended. Imported evidence claims remain
unverified; this change does not independently validate cited studies or laws.

## Scenario mapping

| Scenario | Artifact / verification | Remaining limitation |
| --- | --- | --- |
| UC-01 speaking older adult | Synthetic English/Japanese fixtures; no-gate tests | Noise, accents, TV, closed doors, wrong location and emergency routing need partner/device studies |
| UC-02 child indirect request | English/Spanish fixtures, empty evidence and injection cases; acknowledgement tests | Mode is fixture-labeled; no child NLP, dialogue or locked-phone implementation |
| UC-03 consent-based camera context | Scope, consent, visible notice, intimate-room exclusions, expiry and revocation tests | Metadata only; no real image or device permission |
| UC-04 frequent requests/unmet care | Exhaustive combinations include request frequency and psychiatric history | Care-channel referrals and clinical decisions deferred |
| UC-05 unsafe relative | No family cancellation; safe-contact rollover and removal; camera independent | No actual messaging, abuse detection or authentication |
| UC-06 total/common-mode outage | Fake unavailable/failed transport, timeout and retry; cloud/camera unavailable context | Cannot execute after real power loss; no native SOS fallback or availability guarantee |

TV playback deliberately follows the pre-labeled simulated request. It exposes an
unresolved false-activation risk; the prototype does not claim to distinguish a
real child from recorded speech. Translations are synthetic and unvalidated.

## Safety mapping

| Requirement | Implemented check or boundary |
| --- | --- |
| SR-01 | 512 combinations of mode, six context flags, model version and confidence never gate A/A+ |
| SR-02 | No classifier or reassurance generator; A+ cannot be denied by evidence; cancellation limited to simulated authorized requester/professional |
| SR-03 / SR-04 | Camera/cloud/family flags unused for routing; no visible-injury finding can cancel |
| SR-05 | B/C explicitly unsupported; independent A/A+ events still work |
| SR-06 | Event-bound simulated live acknowledgement; no direct completion; late/missing acknowledgement cannot succeed |
| SR-07 | Family has no kernel handle or cancellation authority; rollover and revocation modeled separately |
| SR-08 | Six provenance classes retained separately without automatic verification |
| SR-09 | Fake gateway only, import allowlist, socket-blocked demo; no external integration |
| SR-10 | Metadata-only consent/notice/scoping checks, disallowed relative tests; full vulnerable-person protections still require review |

Tests include exact expiry boundaries, invalid times, clock rollback, unavailable
communication, failed communication, explicit retry, illegal state transitions,
inert malicious text, unverified observations and minimized audit metadata.
These are model-level checks, not a complete safety case or security assessment.

## Review gates and next work

This draft combines documentation with the narrowly scoped initial prototype
requested by the repository owner. The broader queueing, capacity, privacy-loss,
economic and comparative outcome simulation remains a separate evaluation task.
Roadmap checkboxes remain a research backlog and are not deployment approvals.

Before any live integration, the unresolved clinical, dispatcher, platform,
accessibility, safeguarding, security and jurisdiction-specific legal questions
require qualified review and separately authorized test infrastructure. No live
calling, triage, camera or deployment capability is enabled by this PR. No license
was selected on the owner's behalf. Do not merge without owner approval.


## UC-07 extension

The follow-up companion-transition request adds `EMERGENCY_TRANSITION.md`,
`EMERGENCY_MEDICAL_MEMORY.md` and six tests in `tests/test_emergency_transition.py`.
`conversation_interrupted` preserves the event and original deadline, records an
unknown cause, and never starts a request while idle. Tests cover reported
anaphylaxis (not diagnosis), camera unavailability, stale unverified source data,
failed communication, late/missing handover and terminal-state preservation.

Medical memory is a specification, not a working verified record store. Tests do
not establish freshness enforcement, real consent, NLP recognition, clinical
validity or persistence through power loss. This extension updates the imported
architecture, use cases, roadmap and risk register; the original handoff remains
available separately in the extracted source package.
