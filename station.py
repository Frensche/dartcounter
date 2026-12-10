"""Stationsnummer dieses Rechners: automatisch aus dem PC-Namen (z. B. 'station3') oder fest eingestellt."""

import re
import socket

_PATTERN = re.compile(r"station[\s_\-.]*0*(\d{1,2})", re.IGNORECASE)


def detect_station(hostname=None):
    """'station3', 'Station-3', 'STATION_03', 'dart-station3' -> 3; sonst None."""
    if hostname is None:
        try:
            hostname = socket.gethostname()
        except OSError:
            return None
    m = _PATTERN.search(hostname or "")
    if not m:
        return None
    number = int(m.group(1))
    return number if number >= 1 else None


def station_number(cfg, hostname=None):
    """Einstellung 'station': 'auto' (Standard) = aus dem PC-Namen, eine Zahl = fest, 'off' = keine Anzeige."""
    setting = cfg.get("station", "auto")
    if setting == "off":
        return None
    if isinstance(setting, int) and setting >= 1:
        return setting
    return detect_station(hostname)
