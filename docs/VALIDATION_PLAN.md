# Evaluation framework, empirical study and simulation

## Hypotheses

H1: bounded AI-assisted human communication reduces missed contact among people unable to operate phones.
H2: A+ identifies children’s indirect distress requests with high sensitivity and low false reassurance across languages and speech patterns.
H3: consent-based camera information improves professional handoff usefulness without delaying dispatch or undermining privacy.
H4: availability of family/qualified care alternatives reduces *inappropriate* emergency utilization without increasing under-triage or unmet care.
H5: benefits exceed privacy, cyber, surveillance and caregiver burdens at population scale. All remain **unproven**.

## Comparison arms

A. Existing emergency services with no AI; B. AI-based accessible emergency communication; C. B + qualified care and authorized family; D. C + optional, event-triggered visual/sensor context. Compare with traditional PERS and embedded OS solutions where applicable.

## Research-only simulation

- Generate **hypothetical** incident streams: event acuity, request frequency, words used, user ability to speak, location, language, camera coverage, family response, PSAP capacity, system outage, cyber events.
- Use event-state logic with human acknowledgment; queues for PSAP/triage/ambulances, correlated outage scenarios, and sequential comparison of four arms.
- Show sensitivity analyses over unverified parameters; do **not** label estimates of lives saved, medical effects, false-call reduction, cost savings, or insurance premium as established.
- Explicitly model opportunity costs: false dispatch may delay other patients; delayed or missed dispatch may harm index patients. Do not impose unsupported weighting as fact.
- Study family assistance substitution and correlated human error.

## Metrics, with safety first

Time to qualified human connection; percentage of explicit/indirect emergencies successfully routed; sensitivity and false reassurance; caller comprehension; full acknowledgment; unsupported-success statements; accidental alarm rate; non-emergency diversions only when clinically reviewed; PSAP burden; dispatch latency for other callers; consent violation; coercion; inappropriate notification; breach incidence; caregiver burden; equity across ages, disabilities, accents and languages. Larger appropriately designed studies for mortality/injury/ED visits.

## Phases

0. Confirm regulations, safety constraints and PSAP stakeholder access; audit currently available Siri/Android/Alexa/ChatGPT capabilities using **no live emergency calls**.
1. Simulated state machine and child-friendly role-play scripts with qualified review; adversarial speech/vision tests.
2. PSAP tabletop and video-handoff role-play; test false alarms without placing a real 911 call.
3. Controlled, independently overseen opt-in camera micro-pilot **without real dispatch automation**; explicit exit/privacy mechanisms.
4. Larger multi-site approved study only when lawful, insured, partnered, and validated; predefined stopping criteria.

## Stop / no-go criteria

Any camera consent breach, unauthorized household viewing, emergency delay caused by camera/family approval, false confirmation of a successful 911 connection, child-directed unsafe reassurance, unacceptable subgroup disparity, uncontained systemic regression, failed auditability.

## Evidence discipline

Create parameter registry with `value`, `population`, `source`, `date`, `confidence`, and `assumption=true/false`. Never reuse property alarm false-positive rates as medical alarm rates. Video presence is not medical verification. An observed reduction in 911 calls could signal access barriers rather than improved care.
