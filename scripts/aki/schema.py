"""Common table format. Every data source (synthetic, MIMIC-IV, HiRID) must return
one row per patient per hour with exactly these columns."""
import pandas as pd

COLUMNS = ["patient_id", "hour", "map", "uo_ml_kg_h", "creatinine",
           "lactate", "vasopressor", "nephrotoxic"]
RANGES = {"map": (20, 200), "uo_ml_kg_h": (0, 20), "creatinine": (0.1, 20),
          "lactate": (0, 30), "vasopressor": (0, 1000), "nephrotoxic": (0, 1)}


def validate(df: pd.DataFrame) -> pd.DataFrame:
    missing = [c for c in COLUMNS if c not in df.columns]
    if missing:
        raise ValueError(f"missing columns: {missing}")
    for col, (lo, hi) in RANGES.items():
        bad = df[col].dropna()
        if ((bad < lo) | (bad > hi)).any():
            raise ValueError(f"{col} has values outside [{lo}, {hi}]")
    if df.duplicated(["patient_id", "hour"]).any():
        raise ValueError("duplicate (patient_id, hour) rows")
    return df[COLUMNS].sort_values(["patient_id", "hour"]).reset_index(drop=True)
