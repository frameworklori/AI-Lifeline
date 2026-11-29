"""Deterministic protocol model, not a caller, detector, or medical decision tool."""

from dataclasses import dataclass, field
from enum import StrEnum
from math import isfinite


class Mode(StrEnum):
    EXPLICIT = "A"
    INDIRECT = "A+"
    PROFESSIONAL = "B"
    AUTONOMOUS = "C"


class State(StrEnum):
    IDLE = "IDLE"
    REQUEST_DETECTED = "REQUEST_DETECTED"
    STARTING = "STARTING_HUMAN_CONTACT"
    CONNECTING = "CONNECTING"
    ACKNOWLEDGED = "HUMAN_ACKNOWLEDGED"
    MANAGED = "HUMAN_MANAGED"
    COMPLETE = "COMPLETE"
    CANCELLED = "CANCELLED_BY_AUTHORIZED_HUMAN"
    UNAVAILABLE = "COMMUNICATION_UNAVAILABLE"
    FAILED = "FAILED"
    EXPIRED = "EXPIRED"
    RETRY = "RETRY_PENDING"
    TEST_ONLY = "TEST_ONLY"


class Source(StrEnum):
    HUMAN_WORDS = "verbatim_human_words"
    AI_FLAG = "uncertain_ai_flag"
    OBSERVATION = "visible_observation"
    SENSOR = "sensor_report"
    PROFESSIONAL = "qualified_human_decision"
    DISPATCHER = "dispatcher_decision"


@dataclass(frozen=True)
class Evidence:
    source: Source
    text: str
    verified: bool = False


@dataclass(frozen=True)
class Request:
    event_id: str
    mode: Mode
    words: str
    evidence: tuple[Evidence, ...] = ()


@dataclass(frozen=True)
class Context:
    """Synthetic adverse context; deliberately never a routing precondition."""

    paid: bool = False
    camera_available: bool = False
    family_approval: bool = False
    psychiatric_history: bool = False
    frequent_requests: bool = False
    ai_confidence: float = 0.0
    cloud_available: bool = False
    model_version: str = "unvalidated"


@dataclass(frozen=True)
class FakeGateway:
    """No address, number, transport, callback, or network implementation."""

    available: bool = True
    fail: bool = False

    def connect(self) -> State:
        if not self.available:
            return State.UNAVAILABLE
        return State.FAILED if self.fail else State.CONNECTING


ALLOWED = {
    State.IDLE: {State.REQUEST_DETECTED, State.TEST_ONLY},
    State.REQUEST_DETECTED: {State.STARTING},
    State.STARTING: {State.CONNECTING, State.UNAVAILABLE, State.FAILED},
    State.CONNECTING: {State.ACKNOWLEDGED, State.EXPIRED, State.CANCELLED},
    State.ACKNOWLEDGED: {State.MANAGED, State.CANCELLED},
    State.MANAGED: {State.COMPLETE, State.CANCELLED},
    State.UNAVAILABLE: {State.RETRY},
    State.FAILED: {State.RETRY},
    State.EXPIRED: {State.RETRY},
    State.RETRY: {State.STARTING},
}


def checked_time(value: float) -> float:
    if not isfinite(value) or value < 0:
        raise ValueError("Synthetic time must be finite and nonnegative")
    return value


@dataclass
class Simulation:
    """Trusted test-driver API. Identity booleans are fixtures, not authentication."""

    request: Request
    context: Context = field(default_factory=Context)
    _state: State = field(default=State.IDLE, init=False)
    _audit: list[str] = field(default_factory=list, init=False)
    _deadline: float | None = field(default=None, init=False)
    _last_time: float = field(default=0, init=False)
    _operator: str | None = field(default=None, init=False)

    @property
    def state(self) -> State:
        return self._state

    @property
    def audit(self) -> tuple[str, ...]:
        return tuple(self._audit)

    @property
    def status(self) -> str:
        return f"SIMULATION ONLY | {self.state.value} | No real connection or dispatch."

    def _move(self, target: State) -> None:
        if target not in ALLOWED.get(self.state, set()):
            raise ValueError(f"Invalid transition: {self.state} -> {target}")
        self._state = target
        # No transcript, location, profile or evidence content in audit entries.
        self._audit.append(f"SIMULATED:{target.value}")

    def _time(self, now: float) -> None:
        checked_time(now)
        if now < self._last_time:
            raise ValueError("Synthetic clock cannot move backwards")
        self._last_time = now

    def start(self, gateway: FakeGateway, *, now: float, timeout: float) -> None:
        if self.state not in {State.IDLE, State.RETRY}:
            raise ValueError("Start requires an idle or retry event")
        if type(gateway) is not FakeGateway:
            raise TypeError("Only the in-memory fake gateway is supported")
        checked_time(timeout)
        checked_time(now + timeout)
        if timeout == 0:
            raise ValueError("Supply a positive hypothetical timeout")
        self._time(now)
        if not isinstance(self.request.mode, Mode):
            raise ValueError("Unknown mode")
        if self.state == State.IDLE:
            if self.request.mode in {Mode.PROFESSIONAL, Mode.AUTONOMOUS}:
                self._move(State.TEST_ONLY)
                return
            self._move(State.REQUEST_DETECTED)
        self._move(State.STARTING)
        self._deadline = now + timeout
        self._move(gateway.connect())

    def tick(self, now: float) -> None:
        self._time(now)
        if self.state == State.CONNECTING and self._deadline is not None and now >= self._deadline:
            self._move(State.EXPIRED)

    def conversation_interrupted(self, *, now: float) -> None:
        """Loss of dialogue is neither cancellation nor evidence of incapacity.

        Preserve the request and existing connection deadline. This method also
        works while idle: silence alone never creates an emergency request.
        """
        self.tick(now)
        self._audit.append("SIMULATED:CONVERSATION_INTERRUPTED_CAUSE_UNKNOWN")

    def acknowledge(self, *, actor: str, event_id: str, live: bool, now: float) -> bool:
        self.tick(now)
        if (self.state != State.CONNECTING or actor != "simulated_professional"
                or event_id != self.request.event_id or not live):
            return False
        self._operator = actor
        self._move(State.ACKNOWLEDGED)
        return True

    def manage(self, actor: str) -> None:
        if actor != self._operator or self._operator is None:
            raise ValueError("Simulated acknowledging professional required")
        self._move(State.MANAGED)

    def complete(self, actor: str) -> None:
        if actor != self._operator or self._operator is None:
            raise ValueError("Simulated acknowledging professional required")
        self._move(State.COMPLETE)

    def cancel(self, actor: str, *, authorized: bool) -> None:
        if not authorized or actor not in {"simulated_requester", "simulated_professional"}:
            raise ValueError("Family, AI, and camera evidence cannot cancel a request")
        self._move(State.CANCELLED)

    def retry(self) -> None:
        self._move(State.RETRY)


@dataclass
class CameraGrant:
    """Metadata eligibility only. Even True grants no actual device access.

    Duration is a caller-supplied hypothetical policy, not a clinical default.
    Instances belong to one synthetic event; revocation is terminal.
    """

    event_id: str
    room: str
    viewer: str
    device: str
    session: str
    purpose: str
    issued_at: float
    ttl: float
    max_ttl: float
    subject_consented: bool = False
    notice_visible: bool = False
    _revoked: bool = field(default=False, init=False)
    _last_time: float = field(default=0, init=False)

    def revoke(self) -> None:
        self._revoked = True

    def allows(self, *, now: float, event_id: str, room: str, viewer: str,
               device: str, session: str, purpose: str) -> bool:
        values = (now, self.issued_at, self.ttl, self.max_ttl)
        if any(not isfinite(v) or v < 0 for v in values) or now < self._last_time:
            return False
        self._last_time = now
        return (
            not self._revoked and self.subject_consented and self.notice_visible
            and 0 < self.ttl <= self.max_ttl
            and self.issued_at <= now < self.issued_at + self.ttl
            and self.room not in {"bedroom", "bathroom"}
            and all((self.event_id, self.room, self.viewer, self.device, self.session, self.purpose))
            and (event_id, room, viewer, device, session, purpose)
            == (self.event_id, self.room, self.viewer, self.device, self.session, self.purpose)
        )


@dataclass
class FamilyChannel:
    """Independent fake notifications; no authority over Simulation."""

    safe_contacts: tuple[str, ...]
    _index: int = field(default=0, init=False)
    _acknowledged: bool = field(default=False, init=False)

    @property
    def pending(self) -> str | None:
        if self._acknowledged or self._index >= len(self.safe_contacts):
            return None
        return self.safe_contacts[self._index]

    def acknowledge(self, contact: str, *, live: bool) -> bool:
        if not live or self.pending is None or contact != self.pending:
            return False
        self._acknowledged = True
        return True

    def rollover(self) -> None:
        if not self._acknowledged:
            self._index += 1

    def revoke(self, contact: str) -> None:
        # Reset pending tasks to remaining authorized synthetic contacts.
        self.safe_contacts = tuple(c for c in self.safe_contacts if c != contact)
        self._index = 0
        self._acknowledged = False
