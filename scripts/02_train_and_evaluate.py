"""Features -> labels -> patient split -> baselines + boosting -> metrics.
Trains on hospital A, tests on A (internal) and on B (external rehearsal).
ALL RESULTS ARE ON SYNTHETIC DATA: they validate the pipeline, not clinical performance."""
import json
from pathlib import Path
import pandas as pd
from aki.features import FEATURES, build_features
from aki.labels import add_labels
from aki.modeling import bootstrap_ci, fit_models, metrics, rule_score
from aki.schema import validate
from aki.split import patient_split

ROOT = Path(__file__).resolve().parents[1]
data = ROOT / "data" / "processed"


def prepare(path):
    df = validate(pd.read_csv(path))
    return add_labels(build_features(df))


A, B = prepare(data / "synthetic_hospital_a.csv.gz"), prepare(data / "synthetic_hospital_b.csv.gz")
A["split"] = A["patient_id"].map(patient_split(A["patient_id"]))
train, test = A[A.split == "train"], A[A.split == "test"]
models = fit_models(train[FEATURES], train["label"])

res = {"data": "SYNTHETIC", "label_window_hours": [12, 36], "features": FEATURES}
for name, d in [("internal_test_hospital_a", test), ("external_hospital_b", B)]:
    r = {"rule_baseline": metrics(d["label"], rule_score(d), calibrated=False)}
    for mname, m in models.items():
        s = m.predict_proba(d[FEATURES])[:, 1]
        r[mname] = metrics(d["label"], s)
        r[mname]["auprc_95ci"] = bootstrap_ci(d["label"], s)
    res[name] = r
test = test.assign(risk=models["gradient_boosting"].predict_proba(test[FEATURES])[:, 1])
test[["patient_id", "hour", "label", "risk", "map", "uo_ml_kg_h"]].to_csv(ROOT / "outputs" / "predictions_synthetic.csv", index=False)
(ROOT / "outputs" / "metrics_synthetic.json").write_text(json.dumps(res, indent=2))
print(json.dumps({k: v for k, v in res.items() if k.startswith(("internal", "external"))}, indent=2))
