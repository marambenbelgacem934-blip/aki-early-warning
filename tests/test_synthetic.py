import pytest
from aki.schema import COLUMNS, validate
from aki.synthetic import generate


def test_schema_and_reproducibility():
    a, b = generate(30, seed=3), generate(30, seed=3)
    assert list(a.columns) == COLUMNS
    assert a.equals(b)


def test_validate_rejects_bad_values():
    df = generate(5, seed=1)
    df.loc[0, "map"] = 900
    with pytest.raises(ValueError):
        validate(df)
