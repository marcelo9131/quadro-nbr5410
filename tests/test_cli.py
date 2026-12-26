"""Tests for the CLI output generator."""

from pathlib import Path

from src.cli import generate_outputs


def test_generate_outputs(tmp_path: Path):
    json_path, md_path = generate_outputs(
        csv_path=Path("examples/cargas-exemplo.csv"),
        out_dir=tmp_path,
        project_name="Teste CLI",
    )
    assert json_path.exists()
    assert md_path.exists()
    assert "Teste CLI" in json_path.read_text(encoding="utf-8")
    assert "# Quadro de Cargas — Teste CLI" in md_path.read_text(encoding="utf-8")
