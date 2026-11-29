# User journeys and acceptance criteria (research only)

## UC-01 — Speaking older adult after fall (Mode A)

- Preconditions: person can speak; phone out of reach; compatible voice endpoint, permissions and communications available.
- Utterance: “I fell. I can't get up. Please help me.”
- Desired simulated behavior: recognize clear help request; start human-contact workflow; identify current address/source and uncertainty; offer support without medical reassurances; optional camera only when properly pre-authorized; family notified in parallel when safe and authorized.
- Failure tests: noise, TV playback, power/network outage, closed door, emergency number mismatch, caregiver unavailable, wrong home address.
- No camera confirmation gate.

## UC-02 — Child, unresponsive parent (Mode A+)

- Preconditions: child may have no account, no device, or a locked parent's phone; voice endpoint needs OS/device support.
- Child: “Mommy is on the floor and won't answer me.”
- Desired behavior: treat as potential emergency without a medical diagnosis; immediate emergency communication path; simple one-question-at-a-time dialogue; provide child's own words to human; optional in-session video at authorized/legally established scope; no need to photograph before calling.
- Never say “she is probably sleeping,” ask the child to assess complex clinical signs, or promise survival. Prompt for immediate hazards and personal safety only according to validated dispatcher-designed scripts.
- Evaluate child-voice speech recognition and language diversity via ethically approved role-play, not real distress.

## UC-03 — Remote relatives and consent-based cameras

- Event-scoped viewing only after meaningful, current consent by monitored adult; camera owner is not necessarily the consent subject.
- Explicit video-active notice; limited room, viewers and duration; redact or avoid visitors, children and intimate spaces; independent audit; easy revocation and coercive-control safety planning.
- Coverage gaps explicitly shown; absence of visible injury cannot downgrade an emergency.

## UC-04 — Frequent requests with unmet care needs

- Never label frequent requests, mental illness, disability, anxiety or refusal of transport as intentional abuse.
- Emergency request is honored through supported channel.
- Separately, with consent, offer social supports, clinician triage, family assistance and community paramedicine as alternatives for nonurgent care.
- Whether services change 911 demand is a measurable hypothesis, never a prerequisite to deployment claims.

## UC-05 — Unsafe relative

- The monitored user can privately remove a coercive contact. No automatic emergency notification to disallowed relatives.
- A family member who controls the camera cannot disable the independently available human-requested emergency pathway.

## UC-06 — Total outage / common-mode failure

- Test partial failures and transparently indicate that the device cannot communicate.
- If local fallbacks exist (native cellular/SOS, Wi-Fi calling, hardware alarm, offline address notice), evaluate separately. Never fabricate a successful handoff.


## UC-07 — Continuous companion to emergency communication

A synthetic user reports suspected anaphylaxis and explicitly requests emergency help during ordinary conversation, then stops responding. Preserve their words and request independently of dialogue. Do not diagnose from the words or optional video; no medical memory, camera or family gate. Silence without a request remains an unknown interruption.

Executable scenarios in `tests/test_emergency_transition.py` cover interrupted conversation after the request, silence while idle, unavailable camera, stale unverified history, network failure and explicit fake retry, unsuccessful handover, and silence after authorized cancellation/completion. Recognition is fixture-labeled, not an implemented NLP capability. See [transition specification](EMERGENCY_TRANSITION.md).
