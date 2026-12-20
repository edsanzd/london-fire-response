"""Tests for the shared data helpers in lfb.data."""

import pandas as pd

from lfb.data import is_missing, normalise_id


def test_normalise_id_removes_only_zero_decimals():
    ids = pd.Series(["123.00", "78.0", "456", "001234-01012015", "12.50"], dtype="string")
    assert normalise_id(ids).tolist() == ["123", "78", "456", "001234-01012015", "12.50"]


def test_is_missing_marks_empty_values_and_null_text():
    values = pd.Series(["NULL", None, "London", "null"], dtype="string")
    assert is_missing(values).tolist() == [True, True, False, False]