"""Physiology-based simulator. Hidden event -> early signals (MAP, urine output)
-> late signal (creatinine rises after a lag). KDIGO labels are computed later from
the observed values only, never from the hidden variable.
Synthetic results validate the CODE, not clinical performance."""
import numpy as np
import pandas as pd
from .schema import validate


def generate(n_patients=2000, seed=42, injury_rate=0.25, lab_every=6, noise=1.0):
    rng = np.random.default_rng(seed)
    frames = []
    for pid in range(n_patients):
        n = int(rng.integers(48, 121))
        h = np.arange(n)
        base = float(np.clip(rng.normal(1.0, 0.25), 0.5, 2.0))
        injured = rng.random() < injury_rate
        decoy = (not injured) and rng.random() < 0.15
        mp = rng.normal(78, 5 * noise, n)
        uo = rng.normal(1.0, 0.15 * noise, n)
        lact = rng.normal(1.3, 0.3 * noise, n)
        vaso = np.zeros(n)
        neph = np.zeros(n)
        cr_true = np.full(n, base)
        if injured:
            t0 = int(rng.integers(30, n - 8))             # creatinine starts rising
            s = max(t0 - 18, 0)
            mp[s:t0 + 6] -= rng.normal(20, 4)              # hypotension 18 h before
            ramp = np.clip((h - (t0 - 14)) / 10.0, 0, 1)   # urine output falls from t0-14
            uo = uo * (1 - 0.7 * ramp)
            lact[s:] += rng.normal(1.5, 0.4)
            if rng.random() < 0.5:
                vaso[s:t0 + 12] = rng.uniform(0.05, 0.3)
            if rng.random() < 0.4:
                neph[max(t0 - 24, 0):max(t0 - 6, 1)] = 1
            cr_true = np.where(h >= t0, base * np.minimum(1 + 0.07 * (h - t0), 3.0), base)
        elif decoy:                                        # low MAP but kidneys fine
            s = int(rng.integers(5, n - 10))
            mp[s:s + int(rng.integers(4, 9))] = rng.normal(58, 3)
        if rng.random() < 0.2:                             # drugs without injury
            vaso[:] = np.where(rng.random(n) < 0.3, rng.uniform(0.02, 0.1), 0)
        drawn = (h % lab_every == int(rng.integers(0, lab_every))) & (rng.random(n) < 0.9)
        drawn[0] = True                                    # baseline sample
        cr = np.where(drawn, cr_true + rng.normal(0, 0.05 * noise, n), np.nan)
        lact = np.where(drawn, lact, np.nan)
        mp = np.where(rng.random(n) < 0.02, np.nan, mp)    # sensor dropout
        frames.append(pd.DataFrame({
            "patient_id": pid, "hour": h, "map": np.clip(mp, 25, 150),
            "uo_ml_kg_h": np.clip(uo, 0, None), "creatinine": np.clip(cr, 0.2, None),
            "lactate": np.clip(lact, 0.3, None), "vasopressor": vaso, "nephrotoxic": neph}))
    return validate(pd.concat(frames, ignore_index=True))
