"""Generate a formatted Markdown load schedule (Quadro de Cargas) from projeto.json data."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from src.importers.spreadsheet import load_schedule_csv


def render_load_schedule_markdown(project: dict[str, Any]) -> str:
    """Render a Markdown table summarizing all circuits in the project."""
    lines = [
        f"# Quadro de Cargas — {project['projeto']}",
        "",
        f"**Norma:** {project['norma']}",
        "",
        "| ID | Descrição | Tipo | Potência (VA) | Tensão (V) | Fases | Ib (A) | Seção (mm²) | Iz corr. (A) | Disjuntor (A) | ΔV (%) |",
        "| :--- | :--- | :--- | ---: | ---: | :---: | ---: | ---: | ---: | ---: | ---: |",
    ]

    total_va = 0.0
    for c in project["circuitos"]:
        total_va += float(c["potencia_va"])
        lines.append(
            f"| {c['id']} | {c['descricao']} | {c['tipo']} | "
            f"{c['potencia_va']:.0f} | {c['tensao_v']:.0f} | {c['fases']} | "
            f"{c['corrente_projeto_a']:.2f} | {c['secao_mm2']:.1f} | "
            f"{c['ampacidade_corrigida_a']:.1f} | {c['disjuntor_a']} | "
            f"{c['queda_tensao_pct']:.2f}% |"
        )

    lines.extend(
        [
            "",
            f"**Potência total instalada:** {total_va:.0f} VA",
        ]
    )
    return "\n".join(lines)


if __name__ == "__main__":
    csv_path = Path("examples/cargas-exemplo.csv")
    if csv_path.exists():
        data = load_schedule_csv(csv_path, project_name="Residência Exemplo - QDC-01")
        print(render_load_schedule_markdown(data))
    else:
        print("Arquivo examples/cargas-exemplo.csv não encontrado.")
