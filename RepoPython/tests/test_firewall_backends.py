from ipaddress import ip_address
from subprocess import DEVNULL
from unittest.mock import patch

from ban_engine.firewall.dry_run import DryRunFirewallBackend
from ban_engine.firewall.linux import LinuxIptablesBackend
from ban_engine.firewall.windows import WindowsFirewallBackend


def test_dry_run_backend_blocks_and_unblocks_ip():
    backend = DryRunFirewallBackend()
    ip = ip_address("192.168.1.10")

    backend.block_ip(ip)

    assert backend.is_blocked(ip)
    assert "DRY-RUN block 192.168.1.10" in backend.actions

    backend.unblock_ip(ip)

    assert not backend.is_blocked(ip)
    assert "DRY-RUN unblock 192.168.1.10" in backend.actions


@patch("ban_engine.firewall.linux.subprocess.run")
def test_linux_backend_builds_iptables_block_command(mock_run):
    mock_run.return_value.returncode = 1

    backend = LinuxIptablesBackend()
    ip = ip_address("192.168.1.10")

    backend.block_ip(ip)

    mock_run.assert_any_call(
        ["iptables", "-C", "INPUT", "-s", "192.168.1.10", "-j", "DROP"],
        text=True,
        capture_output=True,
    )

    mock_run.assert_any_call(
        [
            "iptables",
            "-A",
            "INPUT",
            "-s",
            "192.168.1.10",
            "-j",
            "DROP",
            "-m",
            "comment",
            "--comment",
            "BanEngine",
        ],
        check=True,
        text=True,
        capture_output=True,
    )


@patch("ban_engine.firewall.windows.subprocess.run")
def test_windows_backend_builds_netsh_block_command(mock_run):
    mock_run.return_value.returncode = 1

    backend = WindowsFirewallBackend()
    ip = ip_address("192.168.1.10")

    backend.block_ip(ip)

    mock_run.assert_any_call(
        [
            "netsh",
            "advfirewall",
            "firewall",
            "show",
            "rule",
            "name=BanEngine-192.168.1.10",
        ],
        text=True,
        capture_output=True,
    )

    mock_run.assert_any_call(
        [
            "netsh",
            "advfirewall",
            "firewall",
            "add",
            "rule",
            "name=BanEngine-192.168.1.10",
            "dir=in",
            "action=block",
            "remoteip=192.168.1.10",
        ],
        check=True,
        text=True,
        capture_output=True,
    )