"""Sanity check for the ~/code/ml environment.

Run with:  uv run python src/check_env.py
"""

import importlib
import platform
import sys

# (import name, display name)
PACKAGES = [
    ("numpy", "numpy"),
    ("pandas", "pandas"),
    ("matplotlib", "matplotlib"),
    ("scipy", "scipy"),
    ("sklearn", "scikit-learn"),
    ("jupyter_core", "jupyter (core)"),
    ("notebook", "notebook"),
    ("jupyterlab", "jupyterlab"),
    ("jupytext", "jupytext"),
    ("marimo", "marimo"),
    # optional: dl
    ("torch", "torch [dl]"),
    # optional: chem
    ("rdkit", "rdkit [chem]"),
    ("cantera", "cantera [chem]"),
    ("CoolProp", "CoolProp [chem]"),
]


def check_imports() -> dict:
    print(f"Python {sys.version.split()[0]} on {platform.platform()}\n")
    loaded = {}
    for mod_name, label in PACKAGES:
        try:
            mod = importlib.import_module(mod_name)
            version = getattr(mod, "__version__", "?")
            print(f"  OK       {label:<18} {version}")
            loaded[mod_name] = mod
        except ImportError:
            print(f"  MISSING  {label:<18} (not installed)")
    return loaded


def check_torch(torch) -> None:
    print("\nPyTorch / Apple GPU (mps):")
    print(f"  mps built:     {torch.backends.mps.is_built()}")
    print(f"  mps available: {torch.backends.mps.is_available()}")
    if torch.backends.mps.is_available():
        x = torch.rand(1000, 1000, device="mps")
        y = (x @ x).sum().item()
        print(f"  1000x1000 matmul on mps: OK (sum={y:.1f})")


def check_sklearn() -> None:
    import numpy as np
    from sklearn.linear_model import LinearRegression

    # y = 3x + 2 with a little noise; the fit should recover ~3 and ~2.
    rng = np.random.default_rng(0)
    X = rng.uniform(0, 10, size=(100, 1))
    y = 3 * X[:, 0] + 2 + rng.normal(0, 0.1, size=100)
    model = LinearRegression().fit(X, y)
    print("\nscikit-learn linear regression (true: slope=3, intercept=2):")
    print(f"  slope={model.coef_[0]:.3f}  intercept={model.intercept_:.3f}  R^2={model.score(X, y):.4f}")


if __name__ == "__main__":
    loaded = check_imports()
    if "torch" in loaded:
        check_torch(loaded["torch"])
    if "sklearn" in loaded:
        check_sklearn()
    print("\nDone.")
