# Project brief and decision register

**Date:** 2026-11-29. **Owner:** Lori's Mission. **Maturity:** early design.

## Mission

AI-Lifeline explores how everyday personal AI can enable access to human emergency assistance when a child, older adult, person with disability, or other person cannot operate a phone, does not know the proper command, or is incapacitated. It is **not** intended to manufacture another voice dialer as its primary value proposition.

Motto: **Silicon Intelligence. Carbon Life. One Shared Mission.**

Principle: *A person should not need to understand an emergency in order to receive help.*

## Problem and motivating examples

1. A speaking older adult has fallen and cannot reach a phone. They can ask a smart speaker or personal AI for help. **This is communicative access (Mode A), not autonomous detection.**
2. A child sees their parent lying unresponsive, does not know the medical condition, lacks a phone or cannot unlock a parent's device. They say, “Mommy is on the floor and won't answer me.” The AI should recognize the possible need for urgent human assistance (**Mode A+**) using accessible, brief, child-friendly dialogue, not demand medical vocabulary.
3. Family members may already have access to household cameras. With the **monitored person's own meaningful prior consent**, event-triggered access can provide optional, uncertain visual context; no visible evidence is not an all-clear.
4. Repeated 911 callers may need non-emergency assistance, community paramedicine, care coordination, or social support. Frequency, mental-health diagnoses, or refusal of transport **do not establish abuse** and never justify emergency blocking.

## Goals (hypotheses, not established results)

- Improve accessible, hands-free and age-appropriate emergency *communication*.
- Reduce time from genuine need to qualified human contact without increasing catastrophic misses.
- Provide optional multimodal context, accurate provenance and uncertainty to humans.
- Offer parallel Emergency / Care / Family paths, with appropriate professional authority.
- Study societal outcomes: mortality/injury, dispatch capacity, unnecessary utilization, unmet care, caregiver burden, accessibility, privacy harms, cyber harms, cost.
- Make duties, auditability, insurance and risk-financing explicit; no party becomes immune from liability merely because another participant accepts a handoff.

## Scope exclusions / non-claims

- No autonomous production calls to 911/119 or actual dispatch in this repository.
- No medical diagnosis, independent treatment or triage, no patient risk score authorizing denial.
- No continuous household surveillance or unconstrained family watching.
- No claim that video reduces ambulance use or that the hybrid architecture reduces mortality.
- No assumption that Siri, ChatGPT, Gemini, Alexa or other assistants can actually place emergency calls via API; validate platform specifics.
- No guarantee that emergency PSAPs accept app-generated multimedia packets, third-party VoIP, or unsolicited video.

## Decision register

| ID | Decision | Rationale / open dependency |
|---|---|---|
| D1 | Preserve original project mission and README | Extend rather than replace original authored concept |
| D2 | Embed as a safety capability in everyday AI where feasible | Adoption/access hypothesis; compare with standalone app and dedicated PERS |
| D3 | Mode A and A+ first, B/C later | Explicit/indirect communication with human authority is more tractable; A+ still requires validation |
| D4 | Emergency pathway cannot be gated by camera, family, subscription or psychiatric history | Prevent delay and discriminatory exclusion |
| D5 | Camera is optional, event-scoped, separated from safety kernel | Physical safety vs privacy/abuse tradeoff |
| D6 | Parallel human escalation with acknowledged handover and expiry | Family can fail, collude, be unavailable, or be unsafe |
| D7 | Professional humans decide dispatch resource allocation | AI shares observations and uncertainty; humans exercise their authority |
| D8 | Start with simulated/role-play and observational evaluation | Real-world safety and partnership prerequisites not yet satisfied |

## Unresolved questions

OS lock-screen access, children under 13, account-free child emergency interfaces, voice enrollment and different voices, PSAP partnerships, video permissions, remote device and power outage response, emergency exceptions to consent, caregiver abuse, risk financing / regulatory regime, and comparative cost-effectiveness.
