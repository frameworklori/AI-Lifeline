# Preliminary threat model

## Assets and trust boundaries

Assets: human safety, phone/PSAP routing, caller voice, child images, medical profile, home address, camera access token, emergency logs, family contact map, clinician/dispatcher identity, signed safety-kernel firmware/model policy.

Boundaries: speech recognition -> safety classifier -> deterministic kernel; local device -> OS/carrier -> PSAP; family app -> camera access; home camera network -> cloud vendors; professional triage contractor -> system; telemetry -> audit/investigation.

| Threat | Impact | First mitigation and test |
|---|---|---|
| Model update downgrades indirect child emergencies | Delayed rescue / fatality | Deterministic emergency kernel; test corpus; staged release and rollback |
| Attacker plays TV/audio that sounds like a child | False call and PSAP overload | Adversarial audio test, response safeguards; cannot gate legitimate child callers |
| Cloud outage or device loses power | No voice access | Native call fallback where supported; explicit inability states; resilience tests |
| Camera account credential stuffing / insider access | Coercion, exposure of home/children | MFA, scoped tokens, least privilege, audit and breach notification |
| Coercive family contact monitors user | Physical/psychological harm | Monitored-person consent, safe-contact list, discreet exit, independent consent review |
| Family primary responder doesn't acknowledge | Delay, responsibility diffusion | Timed rollover; family never gates PSAP access |
| Incorrect image interpretation | False reassurance or wrong prioritization | Observation-only, visible coverage gaps, human interpretation |
| Single regional telecom/OS incident | Correlated loss across users | Multi-path engineering, geographic pilot isolation, catastrophe modeling |
| Malicious prompt or transcript injection | Unauthorized disclosure or blocked communication | Untrusted inputs, bounded templates, allowlisted actions, independent kernel |
| Unauthorized data retention/training | Privacy/legal harm | Data minimization, deletion rules, separate consent, audit |
| Insurer/vendor rewards dispatch suppression | Missed emergencies | Outcome-oriented audits and balanced safety metrics, independent review |

Model threats via STRIDE/LINDDUN and STPA; test with elder- and domestic-abuse advocates and dispatch representatives. This is not a completed security assessment.
