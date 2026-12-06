"""Patient-level split: a patient never appears in two splits."""
import numpy as np


def patient_split(patient_ids, seed=42, fractions=(0.6, 0.2, 0.2)):
    ids = np.array(sorted(set(patient_ids)))
    rng = np.random.default_rng(seed)
    rng.shuffle(ids)
    a = int(len(ids) * fractions[0])
    b = a + int(len(ids) * fractions[1])
    out = {int(i): "train" for i in ids[:a]}
    out.update({int(i): "val" for i in ids[a:b]})
    out.update({int(i): "test" for i in ids[b:]})
    return out
