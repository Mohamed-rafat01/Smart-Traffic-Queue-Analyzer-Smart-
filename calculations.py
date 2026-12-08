"""Mathematical model and calculations for the traffic queue simulation."""

from __future__ import annotations

import math

MIN_TIME = 0.0
MAX_TIME = 6.0


def validate_time(time: float) -> float:
    """Return time as a float after validating the supported 0..6 interval."""
    value = float(time)
    if not math.isfinite(value):
        raise ValueError("Time must be a finite number.")
    if not MIN_TIME <= value <= MAX_TIME:
        raise ValueError(f"Time must be between {MIN_TIME:g} and {MAX_TIME:g} minutes.")
    return value


def queue_size(time: float) -> float:
    """Estimate the queue size using y = -1.5x² + 12x + 8."""
    x = validate_time(time)
    return -1.5 * x**2 + 12 * x + 8


def queue_rate(time: float) -> float:
    """Return dy/dx = -3x + 12, measured in vehicles per minute."""
    x = validate_time(time)
    return -3 * x + 12


def peak_point() -> tuple[float, float]:
    """Return the vertex (time, queue size) of the quadratic model."""
    peak_time = -12 / (2 * -1.5)
    return peak_time, queue_size(peak_time)


def traffic_status(time: float, near_peak_rate: float = 1.5) -> str:
    """Describe whether the modeled queue is growing, near its peak, or shrinking."""
    rate = queue_rate(time)
    if abs(rate) <= near_peak_rate:
        return "Near peak"
    if rate > 0:
        return "Increasing"
    return "Decreasing"
