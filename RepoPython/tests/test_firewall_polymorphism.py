from datetime import datetime
from ipaddress import IPv4Address

from ban_engine.engine import IncidentResponseEngine
from ban_engine.firewall.base import FirewallBackend
from ban_engine.firewall.dry_run import DryRunFirewallBackend
from ban_engine.models import LoginAttempt


class InMemoryFirewallBackend(FirewallBackend):
    """Backend alternativo per dimostrare polimorfismo reale nei test."""

    def __init__(self) -> None:
        super().__init__()
        self.blocked: set[str] = set()

    def block_ip(self, ip: IPv4Address) -> None:
        self.blocked.add(str(ip))

    def unblock_ip(self, ip: IPv4Address) -> None:
        self.blocked.discard(str(ip))

    def is_blocked(self, ip: IPv4Address) -> bool:
        return str(ip) in self.blocked


def _attempt(ip: str, username: str = "root") -> LoginAttempt:
    return LoginAttempt(
        timestamp=datetime.now(),
        ip=ip,
        username=username,
        original_line=f"Failed password for {username} from {ip}",
    )


def test_engine_bans_ip_using_dry_run_backend():
    backend = DryRunFirewallBackend()
    engine = IncidentResponseEngine(
        firewall_backend=backend,
        threshold=3,
    )

    decisions = engine.analyze_attempts(
        [
            _attempt("192.168.1.10"),
            _attempt("192.168.1.10"),
            _attempt("192.168.1.10"),
        ]
    )

    assert len(decisions) == 1
    assert backend.is_blocked(decisions[0].ip)


def test_engine_works_with_different_firewall_backend():
    backend = InMemoryFirewallBackend()
    engine = IncidentResponseEngine(
        firewall_backend=backend,
        threshold=2,
    )

    decisions = engine.analyze_attempts(
        [
            _attempt("203.0.113.10"),
            _attempt("203.0.113.10"),
        ]
    )

    assert len(decisions) == 1
    assert backend.is_blocked(decisions[0].ip)


def test_engine_respects_whitelist():
    backend = DryRunFirewallBackend()
    engine = IncidentResponseEngine(
        firewall_backend=backend,
        threshold=2,
        whitelist={"127.0.0.1"},
    )

    decisions = engine.analyze_attempts(
        [
            _attempt("127.0.0.1"),
            _attempt("127.0.0.1"),
        ]
    )

    assert decisions == []