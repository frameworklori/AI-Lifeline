# Consent-based emergency vision and household participation

## Separate permissions

1. Emergency communication requested by a person: must remain accessible even without camera consent; exact telephony operation depends on hardware/OS/regional capabilities.
2. Personal profile disclosure: advance scoped authorization or lawful emergency exception, with jurisdiction review.
3. Household camera access: **monitored person's** informed, revocable, purpose-bound consent; consider other household members, caregivers, regular visitors, and bystanders. Family camera-account ownership alone is inadequate.
4. Camera feed offered to an emergency professional: separately review legal basis, activation, delivery method and role. PSAP ingestion is not universally available.
5. Nonemergency family viewing: independent, separately consented opt-in; no covert always-on access bundled into rescue feature.

## Event-triggered camera lifecycle

`DISABLED -> ELIGIBILITY_CHECK -> EXPLICIT EVENT -> SHORT-LIVED ACCESS GRANT -> VISUAL NOTICE -> ACCESS -> AUTO_EXPIRY/REVOKE -> MINIMIZED AUDIT`

Scope tokens by camera/room, purpose, viewer, time, device and session. Revoke promptly; establish safe exception handling for acute incapacity with counsel and emergency stakeholders; do not invent blanket implied permission. Exclude bedrooms and bathrooms by default; audio separately controlled; protect child images and intimate scenes.

## Privacy/abuse threat cases

- Abusive household member registers as “primary carer”, receives emergency notifications or uses the intercom to threaten.
- Coerced consent, compromised account, insider snooping, consent/revocation spoofing, unintended video outside event.
- Domestic co-resident withdraws camera consent to block rescue: kernel stays independent.
- Vulnerable user needs a discreet suppression/safety-plan mode for notifications to unsafe persons; safety review required.
- PSAP or family records become discoverable, retained or distributed beyond intent.

## Security requirements to research

Local/on-device processing where feasible; encrypt streams and stored secrets; unique event tokens; MFA for caregiver consoles; least-privilege service accounts; independent access history that family cannot erase; explicit video-use indicators; opt-out, correction and breach response; no training reuse of private footage without separate explicit consent.

## Standards status

Matter camera capabilities, ONVIF/RTSP and operating-system assistant entitlements need a **current vendor-specific feasibility audit**. Mention of a standard is not proof that an existing device exposes an interoperable feed. Regional privacy, recording, children's data and telehealth rules require qualified legal review.
