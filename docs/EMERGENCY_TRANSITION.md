# Continuous AI Companion to Emergency Rescue Transition

Research-only specification; no operational rescue capability. The existing
prototype models synthetic events in memory and cannot contact emergency services.

**When a human can no longer continue communicating, a previously authorized
emergency request should not disappear with the conversation.**

## Motivating use case: UC-07

During ordinary conversation, a synthetic user says: “I'm having trouble
breathing. I think I'm going into anaphylactic shock. Call emergency services.”
This is a user-reported concern and explicit request, not an AI diagnosis.
An authorized profile may contain independently verified severe-allergy history;
its existence, completeness or freshness is not a precondition to communication.

The future system should preserve the request even if speech stops. The cause
could be network loss, a closed app, silence, device failure or medical incapacity.
Record that cause as unknown unless a qualified source establishes otherwise.
Silence without a prior request does not activate an autonomous workflow.

## Two independent lifecycles

```mermaid
stateDiagram-v2
    [*] --> Conversation
    Conversation --> RequestPreserved: explicit request or separately validated A+ pathway
    RequestPreserved --> Connecting: supported authorized communication
    Connecting --> HumanAcknowledged: live authorized acknowledgement
    HumanAcknowledged --> HumanManaged
    HumanManaged --> Complete: explicit professional closure
    Connecting --> UnavailableOrFailed: transport failure
    Connecting --> Expired: acknowledgement deadline
    UnavailableOrFailed --> RetryPending: explicit bounded fallback decision
    Expired --> RetryPending: explicit bounded fallback decision
    RetryPending --> Connecting
```

Dialogue availability is separate from this protocol. Conversation interruption
does not cancel, complete, restart or reclassify a request, and does not reset its
deadline. Existing deadlines still expire visibly. Completed and cancelled
events cannot restart because of silence. Explicit authorized cancellation is a
distinct event; family, AI guesses and camera observations cannot issue it.

In a future implementation, create a minimal durable request receipt independently
of the conversation session: event ID, exact human instruction, source/time,
authorization basis, attempt IDs, acknowledgement and failure history. Define
encryption, retention, recovery and deduplication before persistence. Recovered
events must reconcile actual transport status before retrying; avoid duplicate
calls and stale acknowledgements from earlier attempts. **The current prototype
does not persist across process restart or power loss** and has no real transport.

## Failure and fallback requirements

| Condition | Required behavior / current simulation boundary |
| --- | --- |
| Dialogue interruption after request | Preserve words, event and protocol state; expiry still applies; executable test |
| Silence without request | No diagnosis or automatic contact; idle remains idle; executable test |
| Network unavailable / failed attempt | Explicit unavailable/failed state, retain request; bounded retry under approved future policy; fake gateway test |
| No live professional acknowledgement | No handover success; explicit expiry and retry pending; executable test |
| App crash / power loss | Future durable recovery and native supported fallback require engineering and partner review; impossible to promise rescue without power/communications |
| Wrong/stale medical memory or location | Label uncertainty; continue communication; restrict disclosure; no inferred treatment; source-record tests only |
| Camera unavailable or consent withdrawn | No delay, denial, cancellation or diagnosis; existing metadata tests only |
| Model regression | Human request kernel independent of generative model; tested with synthetic context versions, not actual model rollout |
| Replay/spoofed request or false recognition | Preserve uncertainty; future endpoint authentication and replay protections must coexist with child/account-free accessibility; unresolved research |

Timeouts and retry limits must be defined with dispatch partners. The test values
are hypothetical ticks, not recommended emergency intervals. No automatic live
fallback, repeated dialer or dispatcher guidance is implemented. Ordinary chat,
queued attempts, delivered data and family replies are never proof of a completed
emergency call. Even simulated completion remains labeled no real connection.

## Three channels and authority

Emergency communication is independent of profile, camera, family and care
availability. Authorized dispatchers retain dispatch authority. Care is a
separate opt-in professional service; it cannot silently replace an emergency
request. Family receives only separately authorized parallel information, with
safe-contact exclusions, explicit task acknowledgement and rollover. Family
cannot veto or acknowledge a professional handover on the dispatcher's behalf.

Optional event-scoped camera context requires monitored-person and applicable
household consent, notice, short authorization, independent logs and revocation.
Preserve coverage gaps and uncertainty. Footage alone cannot diagnose anaphylaxis,
establish consciousness, or dismiss the reported emergency. The current camera
model checks metadata only; household-consent adjudication, secure logs and live
device access are not implemented or authorized.

## Accountability and validation

Keep separate records of human instructions, uncertain AI flags, source facts,
connection attempts, live acknowledgements, professional decisions, family tasks,
failures and fallback outcomes. Independent incident review must distinguish
operational duties from legal liability and insurance financing; a handover
cannot erase earlier defects. Legal/insurance conclusions remain `legal-review`.

Evaluate false activations and missed explicit/indirect requests separately,
including children, older adults, accents, device authentication and inaccessible
locked screens. Do not infer recognition accuracy from pre-labeled text fixtures.
Correlated model/device failures and unsafe reliance require dedicated evaluation.
No clinical benefit, safety certification or available platform integration is
claimed. See [memory specification](EMERGENCY_MEDICAL_MEMORY.md),
[risk register](RISK_GOVERNANCE.md) and [roadmap](ROADMAP.md).
