import json

import numpy as np
import pytest
from sklearn.datasets import load_digits

from train import experiment, prepare_digit, split_ids


@pytest.mark.parametrize("bad", [
    np.zeros((1, 64)), np.zeros((8, 7)), np.full((8, 8), -1),
    np.full((8, 8), 17), np.full((8, 8), np.nan), np.full((8, 8), np.inf)
])
def test_bad_input(bad):
    with pytest.raises(ValueError):
        prepare_digit(bad)


def test_pixel_order():
    image = np.zeros((8, 8))
    image[1, 1] = 16
    row = prepare_digit(image)
    assert row.shape == (1, 64)
    assert row[0, 9] == 16 and row.sum() == 16


def test_split_is_reproducible():
    y = load_digits().target
    a, b = split_ids(y)
    again_a, again_b = split_ids(y)
    assert not (set(a) & set(b))
    assert np.array_equal(a, again_a) and np.array_equal(b, again_b)
    assert len(a) + len(b) == len(y)
    assert set(y[a]) == set(y[b]) == set(range(10))


def test_experiment_consistency():
    report = json.loads(json.dumps(experiment(), allow_nan=False))
    cm = np.array(report["confusion_rows_true_columns_predicted"])
    assert cm.shape == (10, 10)
    assert cm.sum() == report["split"]["test"]
    assert cm.sum() - cm.trace() == len(report["errors"])
    assert np.isclose(cm.trace() / cm.sum(), report["scores"]["accuracy"])
    assert 0 <= report["scores"]["macro_f1"] <= 1
    assert len(report["candidates"]) == 2
