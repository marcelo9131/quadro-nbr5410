# Quadro NBR 5410

![CI Tests](https://github.com/marcelo9131/quadro-nbr5410/actions/workflows/ci.yml/badge.svg)
![GitHub Pages](https://img.shields.io/badge/demo-GitHub%20Pages-brightgreen)
![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

Open-source electrical panel calculation engine and automation platform based on the Brazilian standard **ABNT NBR 5410**.

> **Live Demo (Web App):** [Try EletroCAD NBR 5410 v2.0 in your browser](https://marcelo9131.github.io/quadro-nbr5410/)
> **Status:** Early development (v0.1) — web MVP live on GitHub Pages; Python core engine, CSV load schedule importer, and automated `pytest` CI pipeline are up and running.

## Vision
Electrical designers often rely on manual spreadsheets or closed proprietary software to generate load schedules, bills of materials, single-line diagrams, and panel layouts. **Quadro NBR 5410** uses a single-source-of-truth model (`projeto.json`) to decouple normative electrical calculations from CAD and BIM tools.

## Roadmap
- [x] Repository setup, architecture definition, and MIT License
- [x] **Web MVP (`docs/`):** EletroCAD NBR 5410 v2.0 live via GitHub Pages (DIN / Espinha de Peixe layouts, single-line diagram, BOM, ABNT sheet export)
- [x] **Automated Testing & CI:** Unit/integration tests with `pytest` running automatically on GitHub Actions
- [ ] **v0.1 — Core Engine & Spreadsheet Input:** Import load schedule (CSV/XLSX/JSON), run deterministic NBR 5410 sizing (design current ✅, breaker rating, cable cross-section, voltage drop), and export load schedule, BOM, and basic single-line diagram.
- [ ] **v0.2 — DXF Floor Plan Reader (`ezdxf`):** Extract room polygons, areas, and perimeters from architectural DXF files to estimate minimum lighting and TUG points per NBR 5410.
- [ ] **v0.3 — Automated Outlet Placement:** Insert electrical outlet/point blocks into DXF layouts respecting walls, doors, and safety rules.
- [ ] **v0.4 — BIM Integration (Revit & OpenBIM/IFC):** Connect the core engine to Autodesk Revit (`pyRevit` / `Dynamo`) and open IFC models (`IfcOpenShell`).
- [ ] **v0.5 — Pluggable International Standards:** Decouple calculation rules to support IEC 60364, NEC (NFPA 70), and RTIEBT.
- [ ] **v0.6 — Optional AI Assistant:** Use LLMs strictly to parse unstructured spreadsheets and inconsistent room names into the standardized `projeto.json` schema (calculations remain 100% deterministic).

## Repository Structure
```text
quadro-nbr5410/
├── .github/workflows/  # CI pipeline (GitHub Actions + pytest)
├── docs/               # EletroCAD NBR 5410 v2.0 (GitHub Pages live demo)
├── examples/           # Sample project data (JSON / CSV spreadsheets)
├── src/
│   ├── core/           # Deterministic NBR 5410 calculation engine
│   ├── importers/      # Spreadsheet (CSV/XLSX) and future DXF (ezdxf) readers
│   ├── placement/      # Future outlet placement geometry rules
│   ├── generators/     # Load schedule, BOM, single-line diagram, sheet export
│   └── bim/            # Future pyRevit / Dynamo / IfcOpenShell adapters
└── tests/              # Unit and integration tests validating normative calculations
