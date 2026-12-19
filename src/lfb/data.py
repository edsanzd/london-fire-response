"""Shared helpers to read and clean the LFB incident and mobilisation data."""

import pandas as pd


def normalise_id(ids: pd.Series) -> pd.Series:
    """Remove the '.00' suffix that the 2009-2017 incident CSV adds to numeric IDs."""
    return ids.str.replace(r"\.0+$", "", regex=True)


def is_missing(values: pd.Series) -> pd.Series:
    """Mark values that are empty or hold the text "NULL"."""
    return (values.isna() | values.eq("NULL")).fillna(False)