"""Features at hour t use ONLY data up to hour t (checked by tests/test_features.py)."""
import pandas as pd

FEATURES = ["map_mean_6h", "map_min_12h", "map_auc_lt65_6h", "uo_mean_6h", "uo_slope_6h",
            "cr_last", "cr_drawn", "cr_delta_baseline", "lactate_last", "lactate_drawn",
            "vaso_cum_24h", "nephrotoxic_24h"]


def build_features(df: pd.DataFrame) -> pd.DataFrame:
    g = df.sort_values(["patient_id", "hour"]).copy()
    grp = g.groupby("patient_id", sort=False)
    roll = lambda col, w, how: grp[col].transform(lambda s: getattr(s.rolling(w, min_periods=1), how)())
    g["map_mean_6h"] = roll("map", 6, "mean")
    g["map_min_12h"] = roll("map", 12, "min")
    g["_deficit"] = (65 - g["map"]).clip(lower=0)
    g["map_auc_lt65_6h"] = g.groupby("patient_id", sort=False)["_deficit"].transform(
        lambda s: s.rolling(6, min_periods=1).sum())
    g["uo_mean_6h"] = roll("uo_ml_kg_h", 6, "mean")
    g["uo_slope_6h"] = (g["uo_mean_6h"] - g.groupby("patient_id", sort=False)["uo_mean_6h"].shift(6)) / 6
    g["cr_drawn"] = g["creatinine"].notna().astype(int)
    g["cr_last"] = grp["creatinine"].transform(lambda s: s.ffill(limit=24))
    g["cr_delta_baseline"] = g["cr_last"] - grp["creatinine"].transform("first")
    g["lactate_drawn"] = g["lactate"].notna().astype(int)
    g["lactate_last"] = grp["lactate"].transform(lambda s: s.ffill(limit=24))
    g["vaso_cum_24h"] = roll("vasopressor", 24, "sum")
    g["nephrotoxic_24h"] = roll("nephrotoxic", 24, "max")
    return g.drop(columns="_deficit")
