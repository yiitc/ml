"""Generate a vapor-pressure dataset for the Antoine-fitting exercise.

"True" saturation pressures of water come from CoolProp (a reference-quality
equation of state). We add 0.5 % multiplicative Gaussian noise to mimic
measurement error, with a fixed seed so the dataset is reproducible.

Run with:  uv run python src/make_antoine_data.py
Output:    data/raw/water_vapor_pressure.csv  (columns: T_K, P_kPa)
"""

from pathlib import Path

import numpy as np
from CoolProp.CoolProp import PropsSI

SEED = 0
FLUID = "Water"
T_MIN_K, T_MAX_K, N_POINTS = 280.0, 370.0, 25
NOISE_REL = 0.005  # 0.5 % relative standard deviation

OUT = Path(__file__).resolve().parent.parent / "data" / "raw" / "water_vapor_pressure.csv"


def main() -> None:
    rng = np.random.default_rng(SEED)
    T = np.linspace(T_MIN_K, T_MAX_K, N_POINTS)
    P_true = np.array([PropsSI("P", "T", t, "Q", 0, FLUID) for t in T]) / 1000.0  # Pa -> kPa
    P_meas = P_true * (1.0 + NOISE_REL * rng.standard_normal(N_POINTS))

    OUT.parent.mkdir(parents=True, exist_ok=True)
    np.savetxt(OUT, np.column_stack([T, P_meas]), delimiter=",",
               header="T_K,P_kPa", comments="", fmt="%.6g")
    print(f"Wrote {N_POINTS} points ({T_MIN_K}-{T_MAX_K} K) to {OUT}")


if __name__ == "__main__":
    main()
