"""Deterministic cable sizing, breaker selection, and voltage drop per ABNT NBR 5410."""

from __future__ import annotations

import math
from typing import Any

# NBR 5410 - Tabela 36 (Método B1, cobre, isolação PVC 70 °C, 2 e 3 condutores carregados)
AMPACITY_B1_PVC: dict[float, tuple[float, float]] = {
    1.5: (17.5, 15.5),
    2.5: (24.0, 21.0),
    4.0: (32.0, 28.0),
    6.0: (41.0, 36.0),
    10.0: (57.0, 50.0),
    16.0: (76.0, 68.0),
    25.0: (101.0, 89.0),
    35.0: (125.0, 110.0),
    50.0: (151.0, 134.0),
}

# Disjuntores comerciais padrão (IEC 60898 / Curva B ou C)
STANDARD_BREAKERS_A: list[int] = [10, 16, 20, 25, 32, 40, 50, 63, 70, 80, 100, 125]

# Resistividade do cobre a 70 °C em Ω·mm²/m
COPPER_RESISTIVITY_70C = 0.0216


def min_section_by_type(circuit_type: str) -> float:
    """Return the minimum conductor cross-section (mm²) per NBR 5410 item 6.2.6.1.1."""
    return 1.5 if circuit_type.strip().lower() == "iluminacao" else 2.5


def voltage_drop_percent(
    ib_a: float,
    length_m: float,
    section_mm2: float,
    voltage_v: float,
    phases: int = 1,
    power_factor: float = 1.0,
) -> float:
    """Calculate the percentage voltage drop ΔV% for a copper conductor."""
    if section_mm2 <= 0 or voltage_v <= 0:
        raise ValueError("Section and voltage must be greater than zero.")
    factor = math.sqrt(3) if phases == 3 else 2.0
    delta_v = (factor * COPPER_RESISTIVITY_70C * length_m * ib_a * power_factor) / section_mm2
    return round((delta_v / voltage_v) * 100.0, 2)


def select_breaker(ib_a: float, iz_a: float) -> int:
    """Select a standard breaker rating In satisfying Ib <= In <= Iz."""
    for rating in STANDARD_BREAKERS_A:
        if ib_a <= rating <= iz_a:
            return rating
    raise ValueError(f"No standard breaker found satisfying {ib_a} A <= In <= {iz_a} A.")


def size_circuit(
    ib_a: float,
    voltage_v: float,
    length_m: float,
    circuit_type: str = "tug",
    phases: int = 1,
    power_factor: float = 1.0,
    max_vdrop_pct: float = 4.0,
    grouping_factor: float = 1.0,
    temp_factor: float = 1.0,
) -> dict[str, Any]:
    """Size cable section, breaker rating, and voltage drop for a single circuit."""
    min_sec = min_section_by_type(circuit_type)
    loaded_idx = 1 if phases == 3 else 0
    correction = grouping_factor * temp_factor

    for section, ampacities in sorted(AMPACITY_B1_PVC.items()):
        if section < min_sec:
            continue

        iz_corrected = round(ampacities[loaded_idx] * correction, 2)
        if iz_corrected < ib_a:
            continue

        vdrop = voltage_drop_percent(
            ib_a=ib_a,
            length_m=length_m,
            section_mm2=section,
            voltage_v=voltage_v,
            phases=phases,
            power_factor=power_factor,
        )
        if vdrop > max_vdrop_pct:
            continue

        try:
            breaker_in = select_breaker(ib_a, iz_corrected)
        except ValueError:
            continue

        return {
            "secao_mm2": section,
            "ampacidade_corrigida_a": iz_corrected,
            "disjuntor_a": breaker_in,
            "queda_tensao_pct": vdrop,
        }

    raise ValueError(f"Unable to size circuit for Ib={ib_a} A within table limits.")
