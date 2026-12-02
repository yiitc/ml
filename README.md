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

- Core (`[project] dependencies`): numpy, pandas, matplotlib, scipy, scikit-learn, jupyter, jupytext, marimo
- Group `dl`: torch (uses the Apple Silicon GPU via `mps`)
- Group `chem`: rdkit, cantera, CoolProp

`dl` and `chem` are dependency groups listed in `[tool.uv] default-groups`, so a
plain sync installs everything (core + dl + chem):

```sh
cd ~/code/ml
uv sync
```

The preferred way to run anything is `uv run <command>`. It uses the project's
`.venv` and syncs it first if `pyproject.toml` or `uv.lock` changed, so there is
nothing to activate:

```sh
uv run python src/check_env.py
uv run jupyter lab
```

If you prefer an activated shell, `source .venv/bin/activate` works too
(`deactivate` to leave it).

## Check the environment

```sh
uv run python src/check_env.py
```

Prints package versions, checks PyTorch `mps` availability, and fits a tiny
scikit-learn linear regression.

## Common commands

```sh
uv add <package>                     # add a core dependency
uv add --group dl <package>          # add to the dl (or chem) group
uv run jupyter lab                   # Jupyter in the browser
uv run marimo edit notebooks/x.py    # marimo notebook
```

## Daily session

```sh
tmux new -A -s ml                    # create or reattach the "ml" session
cd ~/code/ml
nvim .
```

Then open a second tmux window with `Ctrl-b c` and run `claude` there.

## How Claude is used

**Authorship:** I designed the workflow and how `CLAUDE.md` is organized. Claude
wrote the actual contents of every file in this repo to date, code and Markdown
alike.

[Claude Code](https://claude.com/claude-code) is used here as a tutor first and
a coder second. The goal is that I can understand and write the code myself. The
full instructions it follows are in [`CLAUDE.md`](CLAUDE.md); in short:

- It explains the concept before any code.
- For exercises and core pieces (data splits, training loops, evaluation,
  models) it gives hints, not full solutions, unless I explicitly ask.
- It reviews my code and asks me to justify modeling choices.
- It may automate routine work (setup, boilerplate, dependencies, running
  experiments) and says what it did.
