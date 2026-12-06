import numpy as np
from aki.features import FEATURES, build_features
from aki.synthetic import generate


def test_no_future_leakage():
    """Changing data AFTER hour t must not change the features at hour t."""
    df = generate(20, seed=1)
    base = build_features(df)
    t = 40
    changed = df.copy()
    future = changed["hour"] > t
    for col in ["map", "uo_ml_kg_h", "creatinine", "lactate", "vasopressor", "nephrotoxic"]:
        changed.loc[future, col] = changed.loc[future, col] * 3 + 1
    new = build_features(changed)
    a = base[base.hour <= t][FEATURES].to_numpy(float)
    b = new[new.hour <= t][FEATURES].to_numpy(float)
    assert np.allclose(a, b, equal_nan=True)
