"""Simulation-only Intelligent Speed Assist warning logic."""

OVERSPEED_WARNING = "Speed limit exceeded"


def _validate_kmh(name: str, value: int) -> None:
    if isinstance(value, bool) or not isinstance(value, int) or value < 0:
        raise ValueError(f"{name} must be a non-negative integer in km/h")


def evaluate_speed(speed_kmh: int, limit_kmh: int | None) -> str | None:
    """Return a warning message or None for one simulated sample."""
    _validate_kmh("speed_kmh", speed_kmh)
    if limit_kmh is None:
        return None

    _validate_kmh("limit_kmh", limit_kmh)
    if speed_kmh > limit_kmh:
        return f"{OVERSPEED_WARNING}: {speed_kmh} km/h (limit: {limit_kmh} km/h)"
    return None
