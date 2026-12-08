"""Matplotlib chart for the modeled traffic queue."""

import matplotlib.pyplot as plt
import numpy as np

from calculations import MAX_TIME, MIN_TIME, peak_point, queue_size, validate_time


def build_queue_chart(selected_time: float):
    """Create the queue curve, selected-time marker, and maximum marker."""
    selected_time = validate_time(selected_time)
    times = np.linspace(MIN_TIME, MAX_TIME, 200)
    queues = [queue_size(t) for t in times]
    peak_time, peak_queue = peak_point()
    selected_queue = queue_size(selected_time)

    fig, ax = plt.subplots(figsize=(9, 4.8))
    ax.plot(times, queues, linewidth=2.5, label="Queue model")
    ax.scatter([selected_time], [selected_queue], s=85, zorder=3, label="Selected time")
    ax.scatter([peak_time], [peak_queue], s=100, marker="*", zorder=4, label="Maximum")
    ax.annotate(
        f"Maximum: ({peak_time:g}, {peak_queue:.0f})",
        (peak_time, peak_queue),
        xytext=(12, 12),
        textcoords="offset points",
    )
    ax.set_title("Estimated Waiting Vehicles Over Time")
    ax.set_xlabel("Time (minutes)")
    ax.set_ylabel("Estimated number of vehicles")
    ax.set_xlim(MIN_TIME, MAX_TIME)
    ax.grid(True, alpha=0.3)
    ax.legend()
    fig.tight_layout()
    return fig
