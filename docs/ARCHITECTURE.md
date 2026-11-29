# Conceptual architecture and modes

## Logical architecture (not deployed)

```mermaid
flowchart TD
    P[Consent and policy registry] --> V[Optional event-scoped camera and sensor module]
    U[Human voice / child indirect description] --> K[Independent local emergency communication kernel]
    U --> N[Language comprehension / bounded dialogue]
    N --> K
    V --> E[Evidence service: observations, provenance, uncertainty]
    N --> E
    K --> C[Emergency communication gateway - hypothetical integration]
    C --> PSAP[Qualified human dispatcher / PSAP]
    E -. optional supplemental data .-> PSAP
    K --> F[Family notification in parallel]
    K --> H[Professional Care channel - authorized only]
    F --> E
    H --> E
    L[Governance / immutable audit / insurance] -. oversight .-> K
    L -. oversight .-> V
```

**Safety independence:** kernel must remain operable if AI/cloud/camera/family/internet camera module is unavailable, insofar as a working local device, power and compatible emergency telephony path exist. No software can promise rescue after total power and communication loss.

### Four modes

| Mode | Example | AI authority | Validation priority |
|---|---|---|---|
| A — Explicit human-initiated | “Call emergency services,” or immobilized older adult asks for help | Faithfully initiate supported emergency communication; no triage gate | First |
| A+ — Indirect request | Child: “Mommy won't wake up” | Conservative emergency-path **escalation**, not autonomous denial or reassurance | First, but higher NLP risk |
| B — AI-assisted human decision | Ambiguous event, licensed professional reviews context | Gather/contextualize; qualified human makes decision within defined duties | Later |
| C — Autonomous escalation | Patient cannot speak or ask; independently validated fall/respiration detection | Separate high-risk autonomy, monitored protocols and kill switches | Research only |

A child who cannot operate a phone and an adult who can speak after a fall are not automatically Mode C. Physical incapacity and communicative incapacity are distinct.

### Three parallel channels

- **Emergency** — direct human emergency access when supported; never requires camera, family approval, software subscription, or care-channel acceptance. Existing PSAP retains dispatch authority.
- **Care** — opt-in professional nurse/telehealth/community paramedicine/social service; alternatives for nonurgent needs, with warm transfer/escalation ability. Never masquerade as 911.
- **Family** — selected, trusted contacts can communicate, add context or offer help; designate primary acknowledgment and rollover. Family may not veto emergency access. Coercive contacts can be excluded.

### Handover is a process, not a liability transfer

Capture: user instruction (verbatim); model-derived flag; measured vs reported observations; location source and confidence; notifications; PSAP/qualified-human connection status; explicit acknowledgment; operator/dispatch decisions; execution; timeouts; unavailable components; post-incident evidence.

Do not display unvalidated medical diagnoses. Do not claim success before a recipient confirms connection. Log minimal, protected metadata; clinical and child audio/video retention is a separately reviewed decision.

### Deployment topologies to compare

1. Dedicated emergency hardware: far-field microphones, LTE, battery, constrained kernel; cost/adherence burden.
2. Standalone app: faster prototyping, but background/lock-screen calling and location may be OS-limited.
3. Embedded personal AI/OS capability: potential habit/access advantage but concentrated vendor/rollout risk, contracts and OS integration required.

Separate communication kernel updates and signing keys from generative model updates. Rollback or disable unvalidated autonomous triggers without disabling human-requested emergency access.


## Companion transition and emergency memory boundary

Separate dialogue-session state from emergency-event state. Loss of dialogue cannot cancel or certify an event. Add an optional [Emergency Medical Memory](EMERGENCY_MEDICAL_MEMORY.md) service outside the communication kernel: provenance verification, scoped disclosure and revocation never become routing gates. The [transition protocol](EMERGENCY_TRANSITION.md) specifies future durable receipts and recovery; the current model only retains state in process memory. No persistent patient records or real disclosure service exists.
