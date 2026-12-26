"""Unit tests for ABNT NBR 5410 core load calculations."""

import pytest

from src.core.loads import design_current


def test_design_current_single_phase():
    assert design_current(power_va=600, voltage_v=127, phases=1) == 4.72
    assert design_current(power_va=1800, voltage_v=127, phases=1) == 14.17


def test_design_current_two_phase():
    assert design_current(power_va=5500, voltage_v=220, phases=2) == 25.0


def test_design_current_three_phase():
    assert design_current(power_va=10000, voltage_v=220, phases=3) == 26.24
    assert design_current(power_va=15000, voltage_v=380, phases=3) == 22.79


def test_design_current_invalid_voltage():
    with pytest.raises(ValueError, match="greater than zero"):
        design_current(power_va=1000, voltage_v=0, phases=1)
