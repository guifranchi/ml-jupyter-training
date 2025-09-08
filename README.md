# ML Jupyter Training

A small, clean repo for my ML/Jupyter study notebooks.

## Layout
- `notebooks/` – Jupyter notebooks (each one is a self-contained lesson or experiment)
- `src/mlplay/` – Reusable Python helpers (data download, loading, etc.)
- `data/` – Local data (gitignored)

## Quickstart

```bash
# 1) Create & activate a venv (Linux/macOS)
python3 -m venv .venv
source .venv/bin/activate

# (Windows PowerShell)
# python -m venv .venv
# .venv\Scripts\Activate.ps1

# 2) Install deps
pip install -r requirements.txt

# 3) Launch Jupyter
jupyter lab
# or: jupyter notebook

