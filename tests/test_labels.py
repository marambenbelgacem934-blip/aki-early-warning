import numpy as np
import pandas as pd
from aki.labels import add_labels, kdigo_onset


def patient(cr_by_hour, n=60, uo=1.0):
    cr = np.full(n, np.nan)
    for h, v in cr_by_hour.items():
        cr[h] = v
    return pd.DataFrame({"patient_id": 1, "hour": np.arange(n), "creatinine": cr,
                         "uo_ml_kg_h": uo, "map": 80.0, "lactate": np.nan,
                         "vasopressor": 0.0, "nephrotoxic": 0.0})


def test_creatinine_rise_of_0_3_triggers():
    assert kdigo_onset(patient({0: 1.0, 12: 1.1, 24: 1.4})) == 24


def test_ratio_1_5_triggers():
    assert kdigo_onset(patient({0: 1.0, 30: 1.5})) == 30


def test_no_aki_returns_inf():
    assert kdigo_onset(patient({0: 1.0, 12: 1.1, 24: 1.15})) == np.inf


def test_oliguria_needs_6_consecutive_hours():
    df = patient({0: 1.0}); df.loc[10:14, "uo_ml_kg_h"] = 0.3   # 5 hours
    assert kdigo_onset(df) == np.inf
    df.loc[10:15, "uo_ml_kg_h"] = 0.3                            # 6 hours
    assert kdigo_onset(df) == 15


def test_label_window_and_removal_after_onset():
    out = add_labels(patient({0: 1.0, 50: 1.6}))                 # onset hour 50
    assert out["hour"].max() < 50
    pos = out[out.label == 1]["hour"]
    assert pos.min() == 14 and pos.max() == 38                   # onset - 36 .. onset - 12
    assert not out["hour"].between(39, 49).any()                 # imminent rows dropped


def test_early_aki_patient_excluded():
    assert add_labels(patient({0: 1.0, 2: 1.6})).empty
