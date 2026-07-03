from __future__ import annotations

from collections import defaultdict

from ban_engine.firewall.base import FirewallBackend
from ban_engine.models import BanDecision, LoginAttempt


class IncidentResponseEngine:
    """Motore centrale: decide quali IP bannare usando solo FirewallBackend."""

    def __init__(
        self,
        *,
        firewall_backend: FirewallBackend,
        threshold: int,
        whitelist: set[str] | None = None,
    ) -> None:
        if threshold < 1:
            raise ValueError("threshold must be greater than zero")

        self.firewall_backend = firewall_backend
        self.threshold = threshold
        self.whitelist = whitelist or set()

    def analyze_attempts(self, attempts: list[LoginAttempt]) -> list[BanDecision]:
        attempts_by_ip: dict[str, list[LoginAttempt]] = defaultdict(list)

        for attempt in attempts:
            ip = attempt.ip_text

            if ip in self.whitelist:
                continue

            attempts_by_ip[ip].append(attempt)

        decisions: list[BanDecision] = []

        for ip, ip_attempts in attempts_by_ip.items():
            if len(ip_attempts) < self.threshold:
                continue

            if self.firewall_backend.is_blocked(ip_attempts[0].ip):
                continue

            decision = BanDecision.create(
                ip=ip,
                attempts_count=len(ip_attempts),
                threshold=self.threshold,
                first_attempt_at=ip_attempts[0].timestamp,
                last_attempt_at=ip_attempts[-1].timestamp,
            )

            self.firewall_backend.block_ip(ip_attempts[0].ip)
            decisions.append(decision)

        return decisions