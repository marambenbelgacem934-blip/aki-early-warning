from aki.split import patient_split


def test_patient_never_in_two_splits():
    m = patient_split(list(range(500)) * 3)
    assert len(m) == 500
    assert set(m.values()) == {"train", "val", "test"}


def test_split_is_reproducible():
    assert patient_split(range(100), seed=7) == patient_split(range(100), seed=7)
