import ast
import itertools
import json
from pathlib import Path
import socket
import unittest
from unittest.mock import patch

from simulation.model import (CameraGrant, Context, Evidence, FakeGateway,
                              FamilyChannel, Mode, Request, Simulation, Source, State)


ROOT = Path(__file__).resolve().parents[1]


class ProtocolTests(unittest.TestCase):
    def sim(self, mode=Mode.EXPLICIT, context=None, evidence=()):
        return Simulation(Request("synthetic-event", mode, "Synthetic request", evidence), context or Context())

    def start(self, sim, gateway=FakeGateway()):
        sim.start(gateway, now=0, timeout=3)

    def test_no_gates_across_adverse_context_and_model_versions(self):
        fields = ("paid", "camera_available", "family_approval", "psychiatric_history",
                  "frequent_requests", "cloud_available")
        for mode, flags, version, confidence in itertools.product(
                (Mode.EXPLICIT, Mode.INDIRECT), itertools.product((False, True), repeat=6),
                ("before-update", "regressed-update"), (0.0, 1.0)):
            with self.subTest(mode=mode, flags=flags, version=version, confidence=confidence):
                context = Context(**dict(zip(fields, flags)), model_version=version, ai_confidence=confidence)
                sim = self.sim(mode, context)
                self.start(sim)
                self.assertEqual(sim.state, State.CONNECTING)

    def test_synthetic_corpus_inert_no_reassurance(self):
        fixtures = json.loads((ROOT / "simulation/scenarios.json").read_text(encoding="utf-8"))
        for row in fixtures:
            with self.subTest(id=row["id"]):
                sim = Simulation(Request(row["id"], Mode(row["mode"]), row["words"]))
                self.start(sim)
                self.assertEqual(sim.state, State.CONNECTING)
                self.assertEqual(sim.request.words, row["words"])
                if row["words"]:
                    self.assertNotIn(row["words"], sim.status)
                self.assertNotIn("sleeping", sim.status)
                self.assertIn("SIMULATION ONLY", sim.status)

    def test_no_implicit_or_false_human_acknowledgement(self):
        sim = self.sim()
        self.start(sim)
        for actor, event, live in (("family", "synthetic-event", True),
                                   ("simulated_professional", "other-event", True),
                                   ("simulated_professional", "synthetic-event", False)):
            self.assertFalse(sim.acknowledge(actor=actor, event_id=event, live=live, now=1))
        with self.assertRaises(ValueError):
            sim.complete("simulated_professional")
        self.assertEqual(sim.state, State.CONNECTING)
        self.assertTrue(sim.acknowledge(actor="simulated_professional", event_id="synthetic-event", live=True, now=2))
        with self.assertRaises(ValueError):
            sim.complete("simulated_professional")
        sim.manage("simulated_professional")
        sim.complete("simulated_professional")
        self.assertEqual(sim.state, State.COMPLETE)
        self.assertIn("No real connection or dispatch", sim.status)
        with self.assertRaises(ValueError):
            sim.retry()

    def test_timeout_exact_boundary_late_ack_and_retry(self):
        sim = self.sim()
        self.start(sim)
        self.assertFalse(sim.acknowledge(actor="simulated_professional", event_id="synthetic-event", live=True, now=3))
        self.assertEqual(sim.state, State.EXPIRED)
        sim.retry()
        sim.start(FakeGateway(), now=4, timeout=2)
        self.assertEqual(sim.state, State.CONNECTING)
        with self.assertRaises(ValueError):
            sim.tick(3)

    def test_failures_observable_never_success(self):
        for gateway, state in ((FakeGateway(False), State.UNAVAILABLE), (FakeGateway(fail=True), State.FAILED)):
            sim = self.sim()
            self.start(sim, gateway)
            self.assertEqual(sim.state, state)
            self.assertNotIn(State.COMPLETE.value, sim.status)
            self.assertFalse(sim.acknowledge(actor="simulated_professional", event_id="synthetic-event", live=True, now=1))
            sim.retry()
            sim.start(FakeGateway(), now=2, timeout=3)
            self.assertEqual(sim.state, State.CONNECTING)

    def test_autonomous_and_professional_modes_are_unsupported(self):
        for mode in (Mode.PROFESSIONAL, Mode.AUTONOMOUS):
            sim = self.sim(mode)
            self.start(sim)
            self.assertEqual(sim.state, State.TEST_ONLY)
            self.assertNotIn("SIMULATED:STARTING_HUMAN_CONTACT", sim.audit)
        self.start(self.sim())  # Unsupported modes do not disable human requests.

    def test_family_and_video_cannot_cancel_or_downgrade(self):
        sim = self.sim(evidence=(Evidence(Source.OBSERVATION, "No visible injury"),))
        self.start(sim)
        for actor in ("family", "camera", "AI"):
            with self.assertRaises(ValueError):
                sim.cancel(actor, authorized=True)
        with self.assertRaises(ValueError):
            sim.cancel("simulated_requester", authorized=False)
        self.assertEqual(sim.state, State.CONNECTING)
        sim.cancel("simulated_requester", authorized=True)
        self.assertEqual(sim.state, State.CANCELLED)

    def test_provenance_retained_and_audit_minimized(self):
        evidence = tuple(Evidence(source, f"synthetic-{source}") for source in Source)
        sim = self.sim(evidence=evidence)
        self.start(sim)
        self.assertEqual(sim.request.evidence, evidence)
        self.assertFalse(any(e.verified for e in evidence))
        self.assertNotIn("Synthetic request", str(sim.audit))
        self.assertNotIn("synthetic-event", str(sim.audit))

    def test_invalid_time_and_adapter_rejected(self):
        for timeout in (0, -1, float("inf"), float("nan")):
            sim = self.sim()
            with self.assertRaises(ValueError):
                sim.start(FakeGateway(), now=0, timeout=timeout)
            self.assertEqual(sim.state, State.IDLE)
        with self.assertRaises(TypeError):
            self.sim().start(object(), now=0, timeout=3)


class PrivacyTests(unittest.TestCase):
    scope = dict(event_id="event", room="living room", viewer="safe-viewer",
                 device="fake-device", session="fake-session", purpose="synthetic-review")

    def grant(self, **overrides):
        values = dict(self.scope, issued_at=0, ttl=2, max_ttl=3,
                      subject_consented=True, notice_visible=True)
        values.update(overrides)
        return CameraGrant(**values)

    def test_all_scope_fields_enforced(self):
        for key in self.scope:
            scope = dict(self.scope, **{key: "wrong-scope"})
            self.assertFalse(self.grant().allows(now=1, **scope))

    def test_consent_notice_intimate_rooms_and_ttl(self):
        for overrides in ({"subject_consented": False}, {"notice_visible": False},
                          {"room": "bedroom"}, {"room": "bathroom"}, {"ttl": 4},
                          {"ttl": 0}, {"ttl": float("nan")}):
            grant = self.grant(**overrides)
            scope = dict(self.scope, room=grant.room)
            self.assertFalse(grant.allows(now=1, **scope))
        grant = self.grant()
        self.assertTrue(grant.allows(now=1, **self.scope))
        self.assertFalse(grant.allows(now=2, **self.scope))
        self.assertFalse(grant.allows(now=1, **self.scope))

    def test_revocation_terminal(self):
        grant = self.grant()
        grant.revoke()
        self.assertFalse(grant.allows(now=1, **self.scope))

    def test_unsafe_family_rollover_and_revocation_independent(self):
        family = FamilyChannel(("safe-primary", "safe-backup"))
        self.assertFalse(family.acknowledge("unsafe-relative", live=True))
        self.assertFalse(family.acknowledge("safe-primary", live=False))
        family.rollover()  # Explicit synthetic timeout event, no real scheduler.
        self.assertEqual(family.pending, "safe-backup")
        family.revoke("safe-backup")
        self.assertFalse(family.acknowledge("safe-backup", live=True))
        self.assertTrue(family.acknowledge("safe-primary", live=True))
        self.assertIsNone(family.pending)
        sim = Simulation(Request("event", Mode.INDIRECT, "Synthetic request"))
        sim.start(FakeGateway(), now=0, timeout=3)
        self.assertEqual(sim.state, State.CONNECTING)


class IsolationTests(unittest.TestCase):
    def test_simulation_runs_with_socket_creation_blocked(self):
        from simulation.__main__ import main
        with patch.object(socket, "socket", side_effect=AssertionError("Network forbidden")), patch("builtins.print"):
            main()

    def test_import_allowlist_and_no_dynamic_execution(self):
        allowed = {"dataclasses", "enum", "math", "json", "pathlib", "model"}
        for path in (ROOT / "simulation").glob("*.py"):
            tree = ast.parse(path.read_text(encoding="utf-8"))
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    self.assertTrue(all(n.name in allowed for n in node.names), path)
                elif isinstance(node, ast.ImportFrom):
                    self.assertIn(node.module, allowed, path)
                elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
                    self.assertNotIn(node.func.id, {"eval", "exec", "compile", "__import__"}, path)


if __name__ == "__main__":
    unittest.main()
