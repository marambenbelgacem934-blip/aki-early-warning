"""KDIGO AKI onset and prediction labels. One definition, used everywhere."""
import numpy as np
import pandas as pd


def kdigo_onset(g: pd.DataFrame) -> float:
    """First hour a patient meets KDIGO (creatinine or urine output). inf if never."""
    onset = np.inf
    obs = g.loc[g["creatinine"].notna(), ["hour", "creatinine"]]
    if len(obs):
        baseline = obs["creatinine"].iloc[0]
        for h, v in zip(obs["hour"], obs["creatinine"]):
            prior = obs.loc[(obs["hour"] < h) & (obs["hour"] >= h - 48), "creatinine"]
            if v >= 1.5 * baseline or (len(prior) and v - prior.min() >= 0.3):
                onset = float(h)
                break
    run = 0
    for h, uo in zip(g["hour"], g["uo_ml_kg_h"]):          # 6 consecutive hours < 0.5
        run = run + 1 if (uo == uo and uo < 0.5) else 0     # NaN counts as not low
        if run >= 6:
            onset = min(onset, float(h))
            break
    return onset


def add_labels(df, lead_min=12, lead_max=36, exclude_first=4, drop_imminent=True):
    """Y(t)=1 if KDIGO onset is in [t+lead_min, t+lead_max]. Rows at/after onset are
    removed (already injured). Patients with onset in the first hours are excluded.
    drop_imminent removes rows where onset is closer than lead_min (ambiguous)."""
    df = df.sort_values(["patient_id", "hour"]).copy()
    onsets = {pid: kdigo_onset(g) for pid, g in df.groupby("patient_id", sort=False)}
    df["aki_onset"] = df["patient_id"].map(onsets)
    df = df[df["aki_onset"] >= exclude_first]
    df = df[df["hour"] < df["aki_onset"]]
    gap = df["aki_onset"] - df["hour"]
    if drop_imminent:
        df = df[~(gap < lead_min)]
        gap = df["aki_onset"] - df["hour"]
    df["label"] = ((gap >= lead_min) & (gap <= lead_max)).astype(int)
    return df.reset_index(drop=True)
