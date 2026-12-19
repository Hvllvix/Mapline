# Report

This folder contains the written report and the assets used to build it.

## Main Files

- `MaplineReport.tex`: LaTeX source for the report.
- `MaplineReport.pdf`: compiled report output.
- `EvaluationResults.json`: consolidated evaluation values used by report generation.
- `build_assets.py`: generates report numbers/tables/figures from evaluation outputs.
- `references.bib`: bibliography.
- `numbers.tex`, `tables/`, `figures/`, `sections/`: generated or report-supporting assets.

## Build (from this folder)

```powershell
python build_assets.py
latexmk -pdf -interaction=nonstopmode MaplineReport.tex
```

## Notes

- `build_assets.py` reads `EvaluationResults.json` and refreshes generated report assets.
- The report expects a standard TeX Live distribution for compilation.
- The `README` in this folder focuses on build steps; see the root [README.md](../README.md) for the full project overview.
