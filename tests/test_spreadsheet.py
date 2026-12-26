"""Integration tests for the CSV load schedule importer."""

from pathlib import Path

import pytest

from src.importers.spreadsheet import load_schedule_csv


def test_load_schedule_csv_example():
    csv_path = Path("examples/cargas-exemplo.csv")
    data = load_schedule_csv(csv_path, project_name="Teste QDC-01")

    assert data["projeto"] == "Teste QDC-01"
    assert data["norma"] == "ABNT NBR 5410"
    assert len(data["circuitos"]) == 5

    chuveiro = next(c for c in data["circuitos"] if c["id"] == "C3")
    assert chuveiro["corrente_projeto_a"] == 25.0
    assert chuveiro["fases"] == 2


def test_load_schedule_csv_not_found():
    with pytest.raises(FileNotFoundError):
        load_schedule_csv("examples/arquivo-inexistente.csv")
