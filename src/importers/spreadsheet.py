"""Import electrical load schedules from CSV into the standardized projeto.json schema."""

from __future__ import annotations

import csv
import json
from pathlib import Path
from typing import Any

from src.core.loads import design_current
from src.core.sizing import size_circuit


def _detect_delimiter(sample: str) -> str:
    """Detect whether the CSV uses semicolon (PT-BR Excel default) or comma."""
    return ";" if sample.count(";") >= sample.count(",") else ","


def load_schedule_csv(csv_path: str | Path, project_name: str = "Projeto Importado") -> dict[str, Any]:
    """Read a CSV load schedule, run NBR 5410 sizing, and return a projeto.json dictionary."""
    path = Path(csv_path)
    if not path.exists():
        raise FileNotFoundError(f"Load schedule not found: {path}")

    raw_text = path.read_text(encoding="utf-8-sig")
    delimiter = _detect_delimiter(raw_text.splitlines()[0] if raw_text else ";")

    circuitos: list[dict[str, Any]] = []
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f, delimiter=delimiter)
        for row in reader:
            if not row.get("id"):
                continue
            potencia_va = float(str(row["potencia_va"]).replace(",", "."))
            fator_potencia = float(str(row.get("fator_potencia", "1.0")).replace(",", "."))
            tensao_v = float(str(row["tensao_v"]).replace(",", "."))
            fases = int(row.get("fases", 1))
            comprimento_m = float(str(row.get("comprimento_m", "10")).replace(",", "."))
            tipo = row.get("tipo", "tug").strip().lower()

            ib = design_current(power_va=potencia_va, voltage_v=tensao_v, phases=fases)
            sizing = size_circuit(
                ib_a=ib,
                voltage_v=tensao_v,
                length_m=comprimento_m,
                circuit_type=tipo,
                phases=fases,
                power_factor=fator_potencia,
            )

            circuitos.append(
                {
                    "id": row["id"].strip(),
                    "descricao": row["descricao"].strip(),
                    "tipo": tipo,
                    "potencia_va": potencia_va,
                    "fator_potencia": fator_potencia,
                    "tensao_v": tensao_v,
                    "fases": fases,
                    "comprimento_m": comprimento_m,
                    "metodo_instalacao": row.get("metodo_instalacao", "B1").strip().upper(),
                    "corrente_projeto_a": ib,
                    **sizing,
                }
            )

    return {
        "projeto": project_name,
        "norma": "ABNT NBR 5410",
        "circuitos": circuitos,
    }


def export_projeto_json(csv_path: str | Path, output_path: str | Path) -> Path:
    """Convert a CSV load schedule directly into a projeto.json file."""
    data = load_schedule_csv(csv_path)
    out = Path(output_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    return out


if __name__ == "__main__":
    default_csv = Path("examples/cargas-exemplo.csv")
    if default_csv.exists():
        result = load_schedule_csv(default_csv, project_name="Residência Exemplo - QDC-01")
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        print("Arquivo examples/cargas-exemplo.csv não encontrado.")
