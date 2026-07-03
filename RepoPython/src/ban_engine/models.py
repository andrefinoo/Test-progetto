from dataclasses import dataclass
from datetime import datetime
from ipaddress import ip_address


def validate_ip(ip: str) -> str:
    """Valida un indirizzo IPv4 o IPv6 e lo restituisce normalizzato."""
    try:
        return str(ip_address(ip))
    except ValueError as error:
        raise ValueError(f"Indirizzo IP non valido: {ip}") from error


@dataclass
class LoginAttempt:
    """Rappresenta un tentativo di login fallito estratto da un log SSH."""

    timestamp: datetime
    ip: str
    username: str | None
    raw_line: str

    def __post_init__(self) -> None:
        self.ip = validate_ip(self.ip)

        if self.username == "":
            self.username = None

    def to_dict(self) -> dict:
        """Converte il tentativo in dizionario serializzabile in JSON."""
        return {
            "timestamp": self.timestamp.isoformat(),
            "ip": self.ip,
            "username": self.username,
            "raw_line": self.raw_line,
        }


@dataclass
class BanDecision:
    """Rappresenta la decisione di bannare un IP sospetto."""

    ip: str
    attempts_count: int
    window_seconds: int
    reason: str
    created_at: datetime

    def __post_init__(self) -> None:
        self.ip = validate_ip(self.ip)

        if self.attempts_count <= 0:
            raise ValueError("attempts_count deve essere maggiore di zero")

        if self.window_seconds <= 0:
            raise ValueError("window_seconds deve essere maggiore di zero")

    def to_dict(self) -> dict:
        """Converte la decisione in dizionario serializzabile in JSON."""
        return {
            "ip": self.ip,
            "attempts_count": self.attempts_count,
            "window_seconds": self.window_seconds,
            "reason": self.reason,
            "created_at": self.created_at.isoformat(),
        }