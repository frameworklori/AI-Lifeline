# Emergency Medical Memory specification

Status: proposed research design. No clinical record store, consent service,
medical verification, live disclosure or treatment advice is implemented.
All examples and tests use synthetic information. Legal requirements and
responder interfaces are `legal-review` and `partner-required` respectively.

## Consent and trust boundaries

Ordinary conversation is not a verified medical record. The companion may offer
a candidate statement for user review; it must not silently promote it into a
confirmed condition, allergy, medication or treatment plan. AI hypotheses remain
separate, visibly uncertain records and never authorize diagnosis or treatment.

Separate revocable grants cover profile storage, updates and event-bound
disclosure. A grant specifies subject, authorized recipient role, purpose, field
scope, issue/expiry times and version. Requesting help is not blanket permission
to expose conversation history or cameras. Revoking profile disclosure stops
future releases without cancelling an already issued emergency request. An
emergency exception must not be invented by software; it requires jurisdictional
review and explicit approved policy. Already disclosed information cannot simply
be recalled; retention and recipient obligations require separate agreements.

## Proposed structured records

| Record | Required fields and meaning |
| --- | --- |
| Profile | Opaque subject ID, schema version, profile revision, active grants; no conversation archive |
| Medical item | Category (history, severe allergy, medication, existing treatment plan), exact source assertion, provenance class, source reference, author role, recorded time, source time, last review, review-due time, verification status and verifier reference |
| Confirmation | User-reported, user-confirmed, professionally verified, AI hypothesis, disputed, stale or withdrawn; user confirmation does not equal clinical verification |
| Medication / plan | Source, effective period and review status; copied from an authorized record, never AI-generated doses or instructions |
| Contact | User-confirmed synthetic identifier in tests; safe-contact status, role, review time and revocation; exclude coercive contacts |
| Location | Claimed value, source, timestamp, accuracy/uncertainty, user-confirmed status; a saved home address is not necessarily current location |
| Change history | Prior/new revision references, actor, time, reason, verification changes; minimize sensitive content and define retention |
| Disclosure receipt | Event and attempt ID, recipient authorization reference, purpose, grant revision, field IDs and versions, timestamp, outcome; no raw health data in general logs |

Independent source verification is a future controlled workflow with qualified
review and authenticated provenance. A boolean supplied by a model is not enough.
Conflicting records stay disputed until resolved; neither the newest conversation
nor an AI summary automatically wins. Missing, expired, withdrawn or stale data
is never silently represented as current verified fact. A stale severe-allergy
statement may remain relevant as **historical, unconfirmed** context if authorized
and necessary; do not erase it or present it as current certainty. Practitioners
must define category-specific review intervals; no medical TTL is assumed here.

## Minimum-necessary disclosure workflow (future only)

1. Preserve and initiate the human request independently of profile availability.
2. Authenticate the recipient and validate event/purpose/field-scoped consent.
3. Select only necessary fields; exclude chat history and unrelated family data.
4. Recheck grant revocation, profile version, provenance and freshness immediately
   before disclosure. Bind the selection to the current event and attempt.
5. Present verbatim request separately from professional records, user reports,
   AI flags and stale/conflicting items. Explicitly mark location uncertainty.
6. Record a minimized receipt and any failed delivery. Delivery is not human
   acknowledgement, acceptance of care or dispatch.

Profile retrieval, corruption, authentication failure or revocation must not
block the independent requested communication path. Fail closed for disclosure,
not for the user's request. Strong encryption, least privilege, independent access
history, correction/deletion processes and backup security require implementation
and review before handling real records. No real medical data belongs in this repo.

See [transition protocol](EMERGENCY_TRANSITION.md) and
[consent/privacy](CONSENT_PRIVACY.md).
