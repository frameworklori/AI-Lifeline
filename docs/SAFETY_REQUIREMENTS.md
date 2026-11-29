# Safety requirements, interfaces, and invariants

**DANGER:** This is a research specification, not clinical or operational emergency instructions. No deployment until expert and dispatcher review.

## Non-negotiable invariants

- SR-01: No user-requested legitimate emergency access is conditioned on payment, camera evidence, family approval, psychiatric history, previous use, or AI confidence.
- SR-02: Mode A+ is **escalation-only** until qualified human response; uncertainty must not be translated into denial or false reassurance.
- SR-03: Camera/sensor service failure cannot disable the independently supported emergency communication path.
- SR-04: Unavailable camera footage is neutral, not evidence of safety; video is optional and cannot delay activation.
- SR-05: Human caller access continues when automated C triggers are paused or rolled back.
- SR-06: Human operators/dispatchers explicitly acknowledge a live transfer. Until then the system must not report handoff complete.
- SR-07: Families may add observations, accept response tasks, and request escalation; they do not have veto over emergency calls.
- SR-08: Never conflate AI inference with an objective observation, patient's words, or clinician decision.
- SR-09: Emergency service integration, especially PSAP supplemental data, is assumed **unavailable** until a signed integration agreement and verified tests exist.
- SR-10: Minors, the monitored person, visitors and vulnerable adults require threat-modeled protections.

## Required event state machine (prototype simulation only)

`IDLE -> REQUEST_DETECTED -> STARTING_HUMAN_CONTACT -> CONNECTING -> HUMAN_ACKNOWLEDGED -> HUMAN_MANAGED -> COMPLETE`

Alternative explicit states: `CANCELLED_BY_AUTHORIZED_HUMAN`, `COMMUNICATION_UNAVAILABLE`, `FAILED`, `EXPIRED/RETRY_PENDING`, `TEST_ONLY`. No implicit success transition. Timeouts must be defined per risk class by practitioners and empirically tested, not assumed to be 60–120 seconds.

## Structured handoff record schema (illustrative)

```json
{
  "event_id": "sim-example-001",
  "mode": "A+",
  "simulation_only": true,
  "reported_words": "Mommy is on the floor and won't answer me",
  "observations": [{"source": "child_report", "claim": "parent not responding", "verified": false}],
  "location": {"source": "preconfigured_home_address", "verified": false},
  "camera": {"offered": false, "available": false, "coverage": "unknown"},
  "actions": [{"actor": "AI", "type": "emergency_path_requested"}],
  "human_acknowledgement": null,
  "disposition": "TEST_ONLY_NOT_CONNECTED"
}
```

All user audio/video, medical profiles, children's data, camera audit logs and GPS need separately justified minimization, security, retention and lawful disclosure. Immutable logs should be tamper-evident, not indiscriminately permanent.

## Fault analysis starter

Use STPA for unsafe control interactions and authority boundaries; FMEA for component failures; FTA for catastrophic hazards; common-cause modeling for shared clouds, telecoms, model updates and household power.

Top hazards: missed emergency; delayed call; accidental false call at scale; hallucinated successful call; coercive surveillance; camera breach; family dismissal; clinician rubber-stamping; biased recognition; mass regression after model update; PSAP overload; false certainty from incomplete footage.

Human acceptance is not legal immunity. “Human in the loop” cannot be a symbolic rubber stamp without time, information and real authority.
