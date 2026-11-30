# ml

Self-study machine learning for chemical engineering: data analysis, regression
and surrogate models, deep learning, and chemistry/thermodynamics tooling
(RDKit, Cantera, CoolProp).

## Layout

| Folder       | Purpose                                   | In git? |
|--------------|-------------------------------------------|---------|
| `src/`       | Python scripts and modules                | yes     |
| `notebooks/` | Jupyter / marimo / jupytext notebooks     | yes     |
| `notes/`     | Study notes (`NOTES.md`)                  | yes     |
| `data/`      | Datasets                                  | no      |
| `logs/`      | Training/run logs                         | no      |
| `models/`    | Saved model weights                       | no      |

## Environment

Managed with [uv](https://docs.astral.sh/uv/). Python version is pinned in
`.python-version` (3.13); exact package versions are locked in `uv.lock`.

- Core: numpy, pandas, matplotlib, scipy, scikit-learn, jupyter, jupytext, marimo
- Optional `dl`: torch (uses the Apple Silicon GPU via `mps`)
- Optional `chem`: rdkit, cantera, CoolProp

Install / update everything (note: plain `uv sync` removes the optional groups):

```sh
cd ~/ml
uv sync --all-extras        # or: uv sync --extra dl, uv sync --extra chem
```

Activate the virtual environment in your shell (then `python`, `jupyter`, etc. use it):

```sh
source .venv/bin/activate
deactivate                  # to leave it
```

Or skip activation and prefix commands with `uv run`.

## Check the environment

```sh
uv run python src/check_env.py
```

Prints package versions, checks PyTorch `mps` availability, and fits a tiny
scikit-learn linear regression.

## Common commands

```sh
uv add <package>                     # add a core dependency
uv add --optional dl <package>       # add to an optional group
uv run jupyter lab                   # Jupyter in the browser
uv run marimo edit notebooks/x.py    # marimo notebook
```
