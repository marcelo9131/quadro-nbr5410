"""Command-line interface (CLI) to generate projeto.json and Quadro de Cargas from a CSV file."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from src.generators.load_schedule import render_load_schedule_markdown
from src.importers.spreadsheet import load_schedule_csv


def generate_outputs(
    csv_path: str | Path,
    out_dir: str | Path = "output",
    project_name: str = "Projeto Importado",
) -> tuple[Path, Path]:
    """Load CSV, run NBR 5410 sizing, and export projeto.json and quadro_de_cargas.md."""
    data = load_schedule_csv(csv_path, project_name=project_name)

    target = Path(out_dir)
    target.mkdir(parents=True, exist_ok=True)

    json_path = target / "projeto.json"
    json_path.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")

    md_path = target / "quadro_de_cargas.md"
    md_path.write_text(render_load_schedule_markdown(data), encoding="utf-8")

    return json_path, md_path


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Gera projeto.json e Quadro de Cargas (Markdown) a partir de uma planilha CSV."
    )
    parser.add_argument(
        "csv_path",
        nargs="?",
        default="examples/cargas-exemplo.csv",
        help="Caminho da planilha CSV (padrão: examples/cargas-exemplo.csv)",
    )
    parser.add_argument(
        "-o",
        "--out-dir",
        default="output",
        help="Pasta de saída para os arquivos gerados (padrão: output/)",
    )
    parser.add_argument(
        "-n",
        "--name",
        default="Residência Exemplo - QDC-01",
        help="Nome do projeto",
    )
    args = parser.parse_args()

    json_path, md_path = generate_outputs(
        csv_path=args.csv_path,
        out_dir=args.out_dir,
        project_name=args.name,
    )
    print(f"Arquivos gerados com sucesso:\n- {json_path}\n- {md_path}")


if __name__ == "__main__":
    main()
