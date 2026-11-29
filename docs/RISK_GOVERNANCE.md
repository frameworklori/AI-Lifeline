# Governance, accountability and financing — hypotheses

## Authority versus legal liability

Operational assignments can be designed; legal responsibility is determined by applicable law, contracts, causation and courts. A relative confirming or a clinician accepting a handoff does **not** release an AI provider from an earlier defective instruction, failed call, wrong address, unsafe interface or security negligence. Nor should family be asked to act as a legal liability shield.

| Participant | Assigned function | Limits and exposure to analyze |
|---|---|---|
| Platform / AI provider | Dialog interface, safety controls, deployment/monitoring, accurate status | Negligent undertaking, model/product/service errors, accessibility, cyber |
| Device / OS / telecom | Local hardware, lock-screen permissions, native call routing and connectivity | Reliability, product faults, contract boundaries; varies by vendor |
| Patient / monitored person | Informed permission and preferences where competent | Competent autonomy retained; access not paywalled |
| Authorized relatives | Context, contact, voluntary physical assistance | No veto; negligence when undertaking duties, coercion, privacy |
| Qualified care provider | Triage/telehealth under professional authority | License, protocols, malpractice coverage |
| PSAP / dispatcher | Call handling and authorized emergency dispatch | Agency rules and statutory duties vary |
| Insurers / governance body | Financial risk coverage, independent quality and safety auditing | Exclusions, adverse selection, moral hazard, systemic aggregation |

## Exposure categories

Separate **failure probability**, **severity**, **exposure frequency**, **catastrophic correlated losses**, and **social externalities**. Even Mode A can have low-frequency *catastrophic* failure. Privacy leakage can harm many households simultaneously.

Candidate coverage (not insurance advice): technology E&O, professional liability, product liability, cyber/privacy, commercial general liability, excess liability, pooled loss reserves and reinsurance. Contractual allocation cannot guarantee legal transfer. Family good-faith safe harbors and no-fault compensation schemes would require jurisdiction-specific legal analysis.

## Systemic questions

One faulty model release affecting millions; supply chain/OS outages; simultaneous cell outages; cyber compromise of camera network; family collusion or abuse; workforce/PSAP shortage; insurer incentives to under-dispatch. Explicitly model common-cause dependencies. Separate camera cybersecurity risk from emergency-kernel bodily-injury risk while preserving a coordinated incident-response plan.

## Incident review

After near miss or harm: preserve privacy-limited provenance; convene independent safety investigation; compare counterfactuals and avoid blaming a single end user; distinguish preventable error, system design flaw, underlying disease, and dispatch-resource scarcity. Publish appropriately redacted findings and corrective actions. Protect against misuse of sensitive records.

No financial/actuarial or legal framework has yet been validated for deployment.


## Companion transition risk register (research additions)

| Hazard | Required control | Current evidence / open review |
| --- | --- | --- |
| Request lost when dialogue stops | Separate event/session lifecycles; retain original instruction | In-memory interruption tests only; durable recovery deferred |
| Silence mistaken for unconsciousness | Record unknown cause; no silence-only autonomous escalation | Idle-interruption test; medical incapacity determination not implemented |
| Old or invented medical memory treated as fact | Provenance, verification tiers, review timestamps, conflicts and revocation | Specification and inert-source test; no verified clinical store |
| Wrong saved address or unsafe family contact | Current-location uncertainty, confirmation and independent safe-contact permissions | Design only for location; synthetic contact tests |
| Replayed request or stale retry acknowledgement | Device trust, attempt binding, idempotency, accessible human-request path | Future protocol/security review; model only binds acknowledgement to event |
| Power/network loss during transition | Observable failure; approved fallback and durable reconciliation | Fake transport failure/retry tested; no physical reliability claim |
| Model update misses explicit or indirect request | Independent kernel, subgroup evaluation and rollback | Synthetic context-version tests; no recognizer validation |
| Camera breach or footage used as diagnosis | Scoped household authorization, independent logs, no diagnostic authority | Metadata checks only; household/legal/security review required |
| User trusts simulation as emergency service | Clear no-real-connection status and research-only instructions | Every protocol status labeled; usability research still needed |

Owner roles proposed for review: protocol/security engineers for event integrity,
qualified clinicians for record verification, dispatcher partners for communication,
accessibility/safeguarding experts for children and older adults, and privacy/legal
specialists for consent. No operational duty assignment establishes legal immunity
or guarantees insurance coverage. These additions do not approve deployment.
