"""Tests for the Markdown load schedule generator."""

from pathlib import Path

from src.generators.load_schedule import render_load_schedule_markdown
from src.importers.spreadsheet import load_schedule_csv


def test_render_load_schedule_markdown():
    data = load_schedule_csv(Path("examples/cargas-exemplo.csv"), project_name="Teste Markdown")
    md = render_load_schedule_markdown(data)

    assert "# Quadro de Cargas — Teste Markdown" in md
    assert "| C3 | Chuveiro Banheiro Social |" in md
    assert "**Potência total instalada:** 11750 VA" in md
