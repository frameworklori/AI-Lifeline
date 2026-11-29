"""Synthetic communication examples, not medical advice or clinical tests."""

import unittest

from simulation.model import Context, Evidence, FakeGateway, Mode, Request, Simulation, Source, State


class EmergencyTransitionTests(unittest.TestCase):
    def event(self, evidence=()):
        return Simulation(Request(
            "synthetic-companion-transition", Mode.EXPLICIT,
            "I'm having trouble breathing. I think I'm going into anaphylactic shock. Call emergency services.",
            evidence), Context(camera_available=False))

    def test_reported_anaphylaxis_request_survives_interruption(self):
        sim = self.event()
        request = sim.request
        sim.start(FakeGateway(), now=0, timeout=3)
        sim.conversation_interrupted(now=1)
        self.assertIs(sim.request, request)
        self.assertEqual(sim.state, State.CONNECTING)
        self.assertTrue(sim.acknowledge(actor="simulated_professional", event_id=request.event_id, live=True, now=2))
        self.assertIn("CAUSE_UNKNOWN", sim.audit[-2])
        self.assertIn("No real connection", sim.status)

    def test_silence_alone_does_not_start_a_request(self):
        sim = Simulation(Request("idle-fixture", Mode.EXPLICIT, ""))
        sim.conversation_interrupted(now=1)
        self.assertEqual(sim.state, State.IDLE)
        self.assertNotIn("SIMULATED:STARTING_HUMAN_CONTACT", sim.audit)

    def test_interruption_does_not_reset_unsuccessful_handover_deadline(self):
        sim = self.event()
        sim.start(FakeGateway(), now=0, timeout=3)
        sim.conversation_interrupted(now=2)
        sim.conversation_interrupted(now=3)
        self.assertEqual(sim.state, State.EXPIRED)
        self.assertFalse(sim.acknowledge(actor="simulated_professional", event_id=sim.request.event_id, live=True, now=4))
        self.assertNotIn("SIMULATED:COMPLETE", sim.audit)

    def test_outdated_memory_and_camera_unavailability_do_not_gate(self):
        historical = Evidence(Source.HUMAN_WORDS, "Synthetic old allergy statement; review overdue", verified=False)
        hypothesis = Evidence(Source.AI_FLAG, "Synthetic unverified hypothesis", verified=False)
        sim = self.event((historical, hypothesis))
        sim.start(FakeGateway(), now=0, timeout=3)
        self.assertEqual(sim.state, State.CONNECTING)
        self.assertEqual(sim.request.evidence, (historical, hypothesis))
        self.assertTrue(all(not item.verified for item in sim.request.evidence))
        self.assertNotIn(historical.text, str(sim.audit))

    def test_network_failure_preserves_request_for_explicit_fake_retry(self):
        sim = self.event()
        request = sim.request
        sim.start(FakeGateway(available=False), now=0, timeout=3)
        sim.conversation_interrupted(now=1)
        self.assertEqual(sim.state, State.UNAVAILABLE)
        sim.retry()
        sim.start(FakeGateway(), now=2, timeout=3)
        self.assertIs(sim.request, request)
        self.assertEqual(sim.state, State.CONNECTING)

    def test_interruption_cannot_restart_cancelled_or_completed_request(self):
        cancelled = self.event()
        cancelled.start(FakeGateway(), now=0, timeout=3)
        cancelled.cancel("simulated_requester", authorized=True)
        cancelled.conversation_interrupted(now=1)
        self.assertEqual(cancelled.state, State.CANCELLED)
        complete = self.event()
        complete.start(FakeGateway(), now=0, timeout=3)
        complete.acknowledge(actor="simulated_professional", event_id=complete.request.event_id, live=True, now=1)
        complete.manage("simulated_professional")
        complete.complete("simulated_professional")
        complete.conversation_interrupted(now=2)
        self.assertEqual(complete.state, State.COMPLETE)
