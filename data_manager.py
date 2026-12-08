"""Tabular data helpers for the traffic queue simulation."""

import pandas as pd

from calculations import MAX_TIME, MIN_TIME, queue_rate, queue_size, traffic_status


def build_simulation_data() -> pd.DataFrame:
    """Build one row for each whole minute from 0 through 6."""
    rows = []
    for minute in range(int(MIN_TIME), int(MAX_TIME) + 1):
        rows.append(
            {
                "Time (minutes)": minute,
                "Estimated vehicles": round(queue_size(minute), 2),
                "Rate (vehicles/minute)": round(queue_rate(minute), 2),
                "Status": traffic_status(minute),
            }
        )
    return pd.DataFrame(rows)


def dataframe_to_csv(dataframe: pd.DataFrame) -> bytes:
    """Convert a DataFrame to downloadable UTF-8 CSV bytes."""
    return dataframe.to_csv(index=False).encode("utf-8-sig")
