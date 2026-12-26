"""Unit tests for ABNT NBR 5410 cable sizing, breaker selection, and voltage drop."""

import pytest

from src.core.sizing import size_circuit, voltage_drop_percent


def test_size_lighting_circuit():
    res = size_circuit(ib_a=4.72, voltage_v=127, length_m=18, circuit_type="iluminacao", phases=1)
    assert res["secao_mm2"] == 1.5
    assert res["disjuntor_a"] in (10, 16)
    assert res["queda_tensao_pct"] <= 4.0


def test_size_shower_circuit():
    res = size_circuit(ib_a=25.0, voltage_v=220, length_m=12, circuit_type="tue", phases=2)
    assert res["secao_mm2"] == 4.0
    assert res["disjuntor_a"] in (25, 32)
    assert res["ampacidade_corrigida_a"] >= res["disjuntor_a"] >= 25.0


def test_voltage_drop_forces_larger_section():
    # Circuito longo força aumento de bitola para manter ΔV% <= 4%
    res = size_circuit(ib_a=15.0, voltage_v=127, length_m=60, circuit_type="tug", phases=1)
    assert res["secao_mm2"] > 2.5
    assert res["queda_tensao_pct"] <= 4.0


def test_voltage_drop_invalid_inputs():
    with pytest.raises(ValueError):
        voltage_drop_percent(ib_a=10, length_m=20, section_mm2=0, voltage_v=127)
