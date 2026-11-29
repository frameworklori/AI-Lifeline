# Simulation only — not an emergency service

This standard-library Python 3.11+ prototype is a deterministic protocol model.
It cannot place calls, send notifications, access cameras, diagnose, triage, or
dispatch help. Do not rely on it in an emergency. Use synthetic data only.

From the repository root:

```sh
python -m simulation
python -m unittest discover -s tests -v
```

No dependencies, credentials, cloud setup, phone numbers or camera URLs are
needed. The demo reads bundled synthetic fixtures and prints simulated timeout
states. Each output explicitly says there is no real connection or dispatch.

## Implemented boundary

`model.py` separates inert source evidence from the deterministic A/A+ protocol.
The fixture author supplies the mode: this is **not** speech recognition or an
emergency classifier. Empty evidence, untrusted words, low confidence, payment,
psychiatric history, camera availability and family opinion cannot gate it.
Modes B/C stop at `TEST_ONLY`; no autonomous decision logic is implemented.

Only `FakeGateway` is accepted. It returns an in-memory state without transports,
destinations, SDKs, callbacks or network imports. No transport extension interface
is provided. Import tests guard this boundary; they are not an OS sandbox or a
proof against malicious code modifications. Run only the reviewed source.

The trusted test driver supplies synthetic professional acknowledgements tied to
an event before management and completion. These strings and booleans are test
fixtures, **not authentication or proof of a real person**. All state changes are
marked simulated. Unavailable/failed/expired events require explicit retry.
Timeout values are hypothetical clock ticks selected by the test author, not
validated response intervals. Family rollover is an explicit test-driver event.

`CameraGrant` checks metadata for consent, notice, event/room/viewer/device/session/
purpose, expiry and revocation. A true result only means a metadata check passed:
no camera is opened. There are no credentials, tokens, audio, images or streams.
Family contacts are synthetic IDs supplied by a trusted driver after simulated
safe-contact selection. No real consent or identity system is implemented.

Audit entries contain only simulated state names in memory. They omit transcripts,
profiles and locations and disappear with the process. They are not durable,
tamper-evident operational logs. Evidence remains in memory with its provenance;
there is no upload or persistence API.

## Deferred research

Speech/accents, locked-screen access, hardware/power failures, safe dialogue,
identity verification, camera interoperability, dispatcher integration, real
consent, queue/capacity simulation and clinical/economic evaluations remain
unimplemented. See [coverage](../docs/PROTOTYPE_COVERAGE.md) and the
[roadmap](../docs/ROADMAP.md). Test success demonstrates software behavior only;
it does not establish clinical reliability or any benefit to patients.


## Companion transition scenarios

`tests/test_emergency_transition.py` adds synthetic reported-anaphylaxis and
conversation-interruption cases. `conversation_interrupted(now=...)` records
unknown cause without cancelling the request or resetting its deadline. Silence
while idle never starts contact. State survives only within the running process,
not restart or power loss. Stale medical statements remain unverified inert
source evidence; no medical-memory database or clinical verification is present.
