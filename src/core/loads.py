"""Core electrical load calculations according to ABNT NBR 5410."""

from __future__ import annotations

import math


def design_current(power_va: float, voltage_v: float, phases: int = 1) -> float:
    """Calculate the design current Ib (A) from apparent power (VA), voltage (V), and phase count."""
    if voltage_v <= 0:
        raise ValueError("Voltage must be greater than zero.")
    if phases == 3:
        return round(power_va / (math.sqrt(3) * voltage_v), 2)
    return round(power_va / voltage_v, 2)
