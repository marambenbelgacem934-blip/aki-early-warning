# Team and roles
| Role | Name / GitHub | Backup | Owns | Reviewed by |
|---|---|---|---|---|
| Lead | | | repo, integration, `main`, report, data-access custody | all merges touching contracts |
| Data & simulation | | | `scripts/aki/schema.py`, `synthetic.py`, `labels.py`, SQL | Feature lead |
| Features | | | `scripts/aki/features.py`, `docs/feature_dictionary.md` | Data lead |
| Modeling | | | `scripts/aki/modeling.py` | Evaluation lead |
| Evaluation | | | metrics, calibration, `tests/test_features.py`, `tests/test_split.py` | Modeling lead |
| Explainability & clinical liaison | | | SHAP, `dashboard/`, `docs/model_card.md` | Evaluation lead |

Rules: nobody merges their own pull request; the reviewer comes from a different role. With a small team, merge roles but keep the review rule.

**Meetings:** weekly 30-45 min (done / blocked / next, one working demo). The lead runs the full pipeline once a week.

**Interface contracts (change only with a decision recorded in `docs/decisions.md` and lead approval):**
1. Data source output = the schema in `scripts/aki/schema.py`.
2. Feature table key = `(patient_id, hour)` plus `label`.
3. Predictions file = `patient_id, hour, label, risk`.
