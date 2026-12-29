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

@pytest.mark.skipif(not (PROCESSED / "referrals.parquet").exists(), reason="run simulate")
def test_referrals_contract():
    df = pd.read_parquet(PROCESSED / "referrals.parquet")
    assert df["referrer_id"].is_unique
    assert df["converted"].isin([0, 1]).all()
    assert (df.loc[df["converted"] == 0, "discount_paid_brl"] == 0).all()


@pytest.mark.skipif(not (PROCESSED / "customer_months.parquet").exists(), reason="run simulate")
def test_panel_contract():
    df = pd.read_parquet(PROCESSED / "customer_months.parquet")
    assert not df.duplicated(["customer_id", "month_index"]).any()
    assert df.groupby("customer_id")["churned"].sum().max() <= 1


