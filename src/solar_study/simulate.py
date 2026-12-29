"""Generate the synthetic tables the Telco snapshot cannot provide.

Outputs (data/processed):
  referrals.parquet       : one invite per existing customer (A/B experiment)
  customer_months.parquet : one row per customer x month (cohort and value analysis)
Every number here comes from assumptions in config.py. Notebooks must say so.
"""
import numpy as np
import pandas as pd

from solar_study import config as cfg


def simulate_referrals(customers: pd.DataFrame) -> pd.DataFrame:
    """One invite per referrer, so invites are independent observations."""
    rng = cfg.rng(1)
    n = len(customers)
    months = pd.date_range(cfg.SIM_START, periods=cfg.SIM_MONTHS, freq="MS")

    arm = rng.choice(["A", "B"], size=n)
    fraud = rng.random(n) < cfg.FRAUD_SELF_REFERRAL_RATE
    true_rate = pd.Series(arm).map(cfg.AB_TRUE_CONVERSION).to_numpy()
    # self-referrals always "convert": that is the point of the fraud
    converted = fraud | (rng.random(n) < true_rate)
    reward = pd.Series(arm).map(cfg.AB_REWARD_BRL).to_numpy()

    def flag(probs: dict) -> np.ndarray:
        return rng.random(n) < np.where(fraud, probs["fraud"], probs["legit"])

    return pd.DataFrame({
        "referrer_id": customers["customer_id"].to_numpy(),
        "referee_id": [f"REF-{i:05d}" for i in range(n)],
        # invites stop 6 months before the end so every referee has follow-up
        "invite_date": months[rng.integers(0, cfg.SIM_MONTHS - 6, size=n)],
        "ab_arm": arm,
        "converted": converted.astype(int),
        # both sides get the discount
        "discount_paid_brl": np.where(converted, 2 * reward, 0),
        "same_device": flag(cfg.P_SAME_DEVICE),
        "same_address": flag(cfg.P_SAME_ADDRESS),
        "is_self_referral": fraud,  # ground truth, never used by the rules
    })


def simulate_customer_months(customers: pd.DataFrame, referrals: pd.DataFrame) -> pd.DataFrame:
    """Draw a start month and a churn month (geometric) for every customer."""
    rng = cfg.rng(2)
    months = pd.date_range(cfg.SIM_START, periods=cfg.SIM_MONTHS, freq="MS")
    columns = ["customer_id", "contract_term", "monthly_fee_brl"]

    organic = customers[columns].assign(
        referred=0, start=rng.integers(0, cfg.SIM_MONTHS, size=len(customers))
    )
    # referred customers: legitimate conversions only, plan drawn from the base
    new = referrals[(referrals["converted"] == 1) & ~referrals["is_self_referral"]]
    plans = customers[columns[1:]].sample(len(new), replace=True, random_state=cfg.SEED)
    referred = plans.reset_index(drop=True).assign(
        customer_id=new["referee_id"].to_numpy(),
        referred=1,
        start=months.get_indexer(new["invite_date"]),
    )
    people = pd.concat([organic, referred], ignore_index=True)

    hazard = people["contract_term"].map(cfg.MONTHLY_CHURN_HAZARD).to_numpy()
    hazard = hazard * np.where(people["referred"] == 1, cfg.REFERRED_HAZARD_MULTIPLIER, 1.0)
    lifetime = rng.geometric(hazard)                 # months until churn, >= 1
    observable = cfg.SIM_MONTHS - people["start"].to_numpy()
    rows = np.minimum(lifetime, observable)

    panel = people.loc[people.index.repeat(rows)].copy()
    panel["month_index"] = panel.groupby("customer_id").cumcount()
    panel["cohort"] = months[panel["start"].to_numpy()]
    panel["calendar_month"] = months[(panel["start"] + panel["month_index"]).to_numpy()]
    churn_at = pd.Series(
        np.where(lifetime <= observable, lifetime - 1, -1), index=people["customer_id"]
    )
    panel["churned"] = (panel["month_index"] == panel["customer_id"].map(churn_at)).astype(int)
    return panel.drop(columns="start").reset_index(drop=True)


def main() -> None:
    customers = pd.read_parquet(cfg.PROCESSED / "customers.parquet")
    referrals = simulate_referrals(customers)
    panel = simulate_customer_months(customers, referrals)
    referrals.to_parquet(cfg.PROCESSED / "referrals.parquet", index=False)
    panel.to_parquet(cfg.PROCESSED / "customer_months.parquet", index=False)
    print(f"referrals: {len(referrals):,} rows | customer_months: {len(panel):,} rows")


if __name__ == "__main__":
    main()
