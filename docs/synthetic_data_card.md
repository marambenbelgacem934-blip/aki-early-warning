# Synthetic data card
**What:** a simulator (`scripts/aki/synthetic.py`). Hidden injury event -> hypotension and urine-output fall about 14-18 h earlier -> creatinine rises after a lag. Labels are computed from observed values with the real KDIGO code.
**Hospitals:** A (25% injury, labs every 6 h) and B (15% injury, labs every 12 h, more noise) to rehearse external validation.
**Realism features:** irregular lab sampling, missing labs, sensor dropout, decoy patients with low MAP but no injury, drugs without injury.
**Limits:** relationships are written by us, so the model partly rediscovers our assumptions. Distributions are not calibrated against published ICU statistics (TODO). Results on this data prove the code works, not that the model works on patients.
**Note:** early signals start only about 18 h before onset, so rows 13-36 h before onset are often weakly informative. Modest scores are expected and are not a bug.
