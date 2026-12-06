# Label definition (single source of truth: `scripts/aki/labels.py`)
- **AKI onset:** first hour meeting KDIGO by creatinine (rise of at least 0.3 mg/dL within 48 h, or at least 1.5x the first creatinine) or urine output (below 0.5 mL/kg/h for 6 consecutive hours).
- **Label Y(t) = 1** if onset is between t+12 h and t+36 h. Otherwise 0.
- **Removed:** patients with onset in the first 4 hours; rows at or after onset; rows where onset is under 12 h away ("imminent", ambiguous). Set `drop_imminent=False` to keep them.
- **Known caveat:** urine output is both a feature and part of the label criterion, which makes prediction partly circular. Run an ablation without urine-output features and report both.
- **Decision to confirm with the clinician:** baseline creatinine rule (first value here), handling of missing urine data (counted as not low), and the exact window.
