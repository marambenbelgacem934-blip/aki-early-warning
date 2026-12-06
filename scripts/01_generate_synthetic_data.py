"""Generate synthetic hospitals A and B. Output: data/processed/ (git-ignored except the sample)."""
import argparse
from pathlib import Path
from aki.synthetic import generate

ROOT = Path(__file__).resolve().parents[1]
ap = argparse.ArgumentParser()
ap.add_argument("--n-patients", type=int, default=2000)
ap.add_argument("--seed", type=int, default=42)
a = ap.parse_args()
out = ROOT / "data" / "processed"
A = generate(a.n_patients, a.seed)
B = generate(a.n_patients, a.seed + 1, injury_rate=0.15, lab_every=12, noise=1.5)  # shifted hospital
A.to_csv(out / "synthetic_hospital_a.csv.gz", index=False)
B.to_csv(out / "synthetic_hospital_b.csv.gz", index=False)
A[A["patient_id"] < 50].to_csv(out / "synthetic_sample.csv", index=False)
print(f"hospital A: {A.patient_id.nunique()} patients, {len(A)} rows | hospital B: {B.patient_id.nunique()} patients")
