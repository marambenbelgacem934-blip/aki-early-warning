# Project overview
**Goal:** a model that outputs, every hour, the risk that a patient meets KDIGO AKI criteria 12-36 hours later, plus the factors behind the score.

**KDIGO criteria:** serum creatinine rise of at least 0.3 mg/dL within 48 h or at least 1.5x baseline within 7 days; or urine output below 0.5 mL/kg/h for 6 consecutive hours.

**Data:** MIMIC-IV (Boston) and HiRID (Bern), plus a synthetic simulator for development while access is pending.

**Cohort:** adult ICU stays of at least 24 h with a baseline creatinine. Excluded: chronic dialysis (ESRD) and AKI within the first 4 hours.

**Models:** rule baseline, logistic regression, gradient boosting (LightGBM / XGBoost in the real-data phase), optional temporal convolutional network.

**Evaluation:** AUPRC (main), AUROC, calibration, lead time, alerts per patient per day, confidence intervals, external validation (train hospital A, test hospital B).

**Not in scope:** clinical deployment. This is a research prototype.
