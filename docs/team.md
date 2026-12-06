# Team and roles
Status: roles proposed on [date], to be confirmed at the first meeting.

| Role | Name | GitHub | Backup | Owns | Reviewed by |
|---|---|---|---|---|---|
| Lead & clinical liaison | [name] | @[handle] | Evaluation & explainability | repo, integration, `main`, roadmap, final report, data-access records, contact with the clinical adviser | Evaluation & explainability |
| Data & labels | [name] | @[handle] | Features & modeling | `scripts/aki/schema.py`, `synthetic.py`, `labels.py`, data adapters, `docs/label_definition.md`, `docs/data_access.md` | Features & modeling |
| Features & modeling | [name] | @[handle] | Data & labels | `scripts/aki/features.py`, `modeling.py`, `docs/feature_dictionary.md`, `docs/experiment_log.md` | Evaluation & explainability |
| Evaluation & explainability | [name] | @[handle] | Lead | metrics, calibration, `tests/test_features.py` (leakage), `tests/test_split.py`, SHAP, `dashboard/`, `docs/model_card.md` | Data & labels |

## Rules
- Nobody merges their own pull request. The reviewer is the person named in the last column.
- Changes to the schema, the label definition, the prediction format or any metric need an entry in `docs/decisions.md` and the lead's approval.
- Everyone writes tests for their own code. Everyone updates the docs in the same pull request.
- Everyone keeps up with the foundation training (Python, pandas, SQL, ML basics), and each person presents one topic to the team per month.

## Meetings
Weekly, [day, time, place or link], 30-45 minutes: what's done, what's blocked, what's next, plus one working demo. maram runs the full pipeline once a week and posts the result in `docs/experiment_log.md`.



## Clinical adviser
 Not yet confirmed.

## Interface contracts
1. Every data source returns the schema in `scripts/aki/schema.py`.
2. The feature table is keyed by `(patient_id, hour)` plus `label`.
3. The predictions file has the columns `patient_id, hour, label, risk`.