"""Cheap guards that catch silent data bugs before they reach a notebook."""
import pandas as pd
import pytest
from solar_study.config import PROCESSED

@pytest.mark.skipif(not (PROCESSED / "customers.parquet").exists(), reason="run `make data`")
def test_customers_contract():
    df = pd.read_parquet(PROCESSED / "customers.parquet")
    assert df["customer_id"].is_unique
    assert df["churned"].isin([0, 1]).all()
    assert 0.25 < df["churned"].mean() < 0.28

# TODO(carlos): referrals -> converted is 0/1, discount_paid_brl == 0 when not converted,
#   each referrer appears in exactly one A/B arm.
